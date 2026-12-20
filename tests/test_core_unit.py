"""app/core cekirdek modulleri icin cevrimdisi birim testleri (mock Ollama ile)."""
from __future__ import annotations

import json
import unittest
from typing import Any

from app.core.interviewer import (
    InterviewEngine,
    apply_checklist_delta,
    choose_next_target,
    choose_next_target_streaming,
    find_unowned_workflow_or_report,
    last_bot_question_before_customer,
    repair_turkish_morphology,
    sanitize_checklist,
)
from app.core.models import Checklist, EvidenceMatch, InterviewSession, Turn, UserStory
from app.core.report_pipeline import (
    HIDDEN_TRIGGER_RULES,
    ReportPipeline,
    _is_duplicate_story,
    build_actor_responsibility_hints,
    build_dynamic_report_schema,
    deduplicate_stories,
    detect_hidden_triggers,
    extract_allowed_actors,
    find_uncovered_checklist_items,
    verify_story_evidence,
)
from app.core.text_utils import (
    clean_story_fields,
    extract_numbers,
    fix_recipient_notification_direction,
    is_tautology,
    normalize_turkish_numbers,
    render_story_sentence,
    tr_lower,
    tr_lower_leading,
    verify_quote_in_turns,
)


class FakeOllamaClient:
    """Testler icin deterministik sahte Ollama istemcisi."""

    def __init__(self, responses: list[dict[str, Any]]) -> None:
        self._responses = list(responses)
        self.calls: list[dict[str, Any]] = []

    def chat(self, messages, **kwargs):
        self.calls.append({"messages": messages, **kwargs})
        if not self._responses:
            raise AssertionError("Beklenenden fazla Ollama cagrisi yapildi")
        return self._responses.pop(0)


class TestTextUtils(unittest.TestCase):
    def test_tr_lower_and_numbers(self):
        self.assertEqual(tr_lower("İSTANBUL IŞIK"), "istanbul ışık")
        nums = extract_numbers("Onay sınırı 5.000 TL olsun, aylık yüzde 5 gecikme ve 15 gün")
        self.assertIn("5000", nums)
        self.assertIn("%5", nums)
        self.assertIn("15", nums)

    def test_tautology_detection(self):
        dup, score = is_tautology("fiyat onayı vermek", "fiyat onayı vermek")
        self.assertTrue(dup, f"Beklenen totoloji, skor={score}")
        dup2, _ = is_tautology("siparişleri sisteme girmek", "siparişleri sisteme kaydetmek")
        self.assertTrue(dup2)
        dup3, _ = is_tautology("randevuyu unutmamak", "bir gün önce SMS hatırlatması almak")
        self.assertFalse(dup3)

    def test_clean_story_fields_and_render(self):
        a, m, o = clean_story_fields("Bir Doktor olarak,", "Hastayı takip etmek için", "Dosyaları görebilmeli istiyorum.")
        self.assertEqual(a, "Doktor")
        self.assertEqual(m, "hastayı takip etmek")
        self.assertEqual(o, "dosyaları görebilmek")
        self.assertEqual(
            render_story_sentence("Bir Sekreter olarak", "SMS göndermek için", "Mikro entegrasyonu yapmak istiyorum"),
            "Bir Sekreter olarak, SMS göndermek için Mikro entegrasyonu yapmak istiyorum.",
        )

    def test_verify_quote_customer_vs_bot(self):
        turns = [
            {"no": 1, "rol": "bot", "metin": "Duyuruları e-posta ile mi göndermek istersiniz?"},
            {"no": 2, "rol": "musteri", "metin": "Faturaları Mikro'dan kesiyoz, araç hazır olunca SMS gitsin."},
        ]
        ok = verify_quote_in_turns("araç hazır olunca SMS gitsin", turns, role_filter="musteri")
        self.assertTrue(ok["verified"])
        self.assertEqual(ok["source_turns"], [2])

        bot_only = verify_quote_in_turns("Duyuruları e-posta ile mi göndermek istersiniz?", turns, role_filter="musteri")
        self.assertFalse(bot_only["verified"])


class TestInterviewer(unittest.TestCase):
    def test_sanitize_checklist(self):
        kl = Checklist(
            aktorler=["sistem", "usta", "danışman", "yazılım"],
            entegrasyonlar=["kâğıt defter", "WhatsApp grubu", "Mikro muhasebe", "SMS"],
        )
        cleaned = sanitize_checklist(kl, "Her şey kâğıt defterde ve WhatsApp grubunda karışıyor, Mikro ve SMS olsun.")
        self.assertEqual(cleaned.aktorler, ["usta", "danışman"])
        self.assertEqual(cleaned.entegrasyonlar, ["Mikro muhasebe", "SMS"])

    def test_choose_next_target_progression_and_closing(self):
        s = InterviewSession(session_id="s1", sektor="oto servis")
        self.assertEqual(choose_next_target(s), "aktorler")

        s.kontrol_listesi = Checklist(
            aktorler=["usta", "patron"],
            is_akislari=["araç kabul", "tamir", "teslimat"],
            veriler=["plaka", "şasi no"],
            is_kurallari=["5000 TL onay", "6 ay garanti", "sadece patron indirim"],
            entegrasyonlar=["Mikro"],
            fonksiyonel_olmayan=[],
        )
        self.assertEqual(choose_next_target(s), "fonksiyonel_olmayan")

        s.kontrol_listesi.fonksiyonel_olmayan = ["internet kesintisinde çalışma", "tablet uyumlu"]
        # 4 yogun cevapta hemen kapanmamali (min_customer_turns=6 korumasi)
        for i in range(1, 5):
            s.turlar.append(Turn(no=i, rol="musteri", metin=f"Detay {i}"))
        self.assertNotEqual(choose_next_target(s), "kapanis")

        # 6 musteri turuna ulasinca tum hedefler doluysa kapanir
        for i in range(5, 7):
            s.turlar.append(Turn(no=i, rol="musteri", metin=f"Detay {i}"))
        self.assertEqual(choose_next_target(s), "kapanis")

        # Acik musteri kapanis ifadesi erken turda da kapatir
        s2 = InterviewSession(session_id="s2", sektor="oto servis", kontrol_listesi=s.kontrol_listesi)
        s2.turlar.append(Turn(no=1, rol="musteri", metin="Başka ekleyeceğim bir şey yok, teşekkürler."))
        self.assertEqual(choose_next_target(s2), "kapanis")

    def test_whatsapp_complaint_across_categories_and_streaming_no_reask(self):
        # 1. Acik talep: WhatsApp korunmali
        kl_req = Checklist(entegrasyonlar=["WhatsApp", "SMS"])
        self.assertEqual(
            sanitize_checklist(kl_req, "Aşı hatırlatması WhatsApp üzerinden de gitsin isterim.").entegrasyonlar,
            ["WhatsApp", "SMS"],
        )
        self.assertEqual(
            sanitize_checklist(kl_req, "Sistemden otomatik WhatsApp mesajı atılsın.").entegrasyonlar,
            ["WhatsApp", "SMS"],
        )
        # 2. Notr bahis: WhatsApp silinmemeli
        self.assertEqual(
            sanitize_checklist(kl_req, "Randevuları WhatsApp ve telefonla alıyoruz.").entegrasyonlar,
            ["WhatsApp", "SMS"],
        )
        # 3. Sikayet: yalnizca entegrasyonlar'dan silinmeli; is_akislari (Randevu alma) ASLA silinmemeli
        kl_comp = Checklist(
            aktorler=["veteriner", "asistan"],
            is_akislari=["WhatsApp ve telefonla gelen randevuları alma"],
            entegrasyonlar=["WhatsApp", "Ingenico POS"],
        )
        cleaned = sanitize_checklist(kl_comp, "Millet WhatsApp'tan yazıyor, her şey birbirine karışıyor.")
        self.assertEqual(cleaned.entegrasyonlar, ["Ingenico POS"])
        self.assertEqual(cleaned.is_akislari, ["WhatsApp ve telefonla gelen randevuları alma"])

        # 4. Tur 1'de roller zaten sayildiysa streaming hedefi tekrar 'aktorler' olmamali
        s = InterviewSession(session_id="vet1", sektor="veteriner kliniği")
        nxt = choose_next_target_streaming(
            s, "Tek şubeli veteriner kliniğimiz var; iki veteriner, bir tekniker ve müşteriler kullanacak."
        )
        self.assertNotEqual(nxt, "aktorler")

        # 5. Ayni kategori ust uste iki kez secilmemeli
        s2 = InterviewSession(
            session_id="vet2",
            sektor="veteriner kliniği",
            turlar=[Turn(no=1, rol="bot", metin="Hangi cihazlar kullanılacak?", hedef_alan="fonksiyonel_olmayan")],
            kontrol_listesi=Checklist(aktorler=["veteriner"], is_akislari=["randevu"], veriler=["aşı"], is_kurallari=["onay"], entegrasyonlar=["POS"], fonksiyonel_olmayan=["tablet"]),
            sorulma_sayisi={"fonksiyonel_olmayan": 1},
        )
        self.assertNotEqual(choose_next_target(s2), "fonksiyonel_olmayan")

        # 6. Bos hedef kategoride ZORUNLU yonerge verilmeli ve 4+ tur onceki bot sorusu da tekrar yasagina girmeli
        eng = InterviewEngine(FakeOllamaClient([]))
        s3 = InterviewSession(
            session_id="vet3",
            sektor="veteriner kliniği",
            turlar=[
                Turn(no=1, rol="bot", metin="Hizmetleri nasıl takip ediyorsunuz?", hedef_alan="is_akislari"),
                Turn(no=2, rol="musteri", metin="Muayene ve aşı var."),
                Turn(no=3, rol="bot", metin="Soru 2?", hedef_alan="veriler"),
                Turn(no=4, rol="musteri", metin="Cevap 2."),
                Turn(no=5, rol="bot", metin="Soru 3?", hedef_alan="is_kurallari"),
                Turn(no=6, rol="musteri", metin="Cevap 3."),
                Turn(no=7, rol="bot", metin="Soru 4?", hedef_alan="entegrasyonlar"),
                Turn(no=8, rol="musteri", metin="Cevap 4."),
            ],
            kontrol_listesi=Checklist(aktorler=["veteriner"], is_akislari=["muayene"], veriler=["hayvan"], is_kurallari=["onay"], entegrasyonlar=["POS"], fonksiyonel_olmayan=[]),
        )
        msgs = eng._build_dialog_messages(s3, "fonksiyonel_olmayan")
        last_user = msgs[-1]["content"]
        self.assertIn("ZORUNLU HEDEF ALAN", last_user)
        self.assertIn("Hizmetleri nasıl takip ediyorsunuz?", last_user)

    def test_process_turn_and_serialization(self):
        fake = FakeOllamaClient([
            {
                "message": {
                    "content": json.dumps({
                        "aktorler": ["usta", "danışman", "sistem"],
                        "is_akislari": ["iş emri açma"],
                        "veriler": ["plaka"],
                        "is_kurallari": [],
                        "entegrasyonlar": ["kâğıt defter"],
                        "fonksiyonel_olmayan": [],
                    }, ensure_ascii=False)
                },
                "_wall_s": 1.2,
            },
            {
                "message": {"content": "Anladım, iş emirlerinin düzenli takibi önemli. Hangi kurallara dikkat edilmeli?"},
                "_wall_s": 0.9,
            },
        ])
        eng = InterviewEngine(fake)
        sess = eng.start_session("sess-1", "oto servis")
        res = eng.process_turn(sess, "Kabulde danışman ve usta var, plakayı kâğıt deftere yazıyoruz.")
        self.assertNotIn("sistem", res["checklist"]["aktorler"])
        self.assertEqual(res["checklist"]["entegrasyonlar"], [])
        self.assertEqual(len(sess.turlar), 3)

        restored = InterviewSession.from_dict(sess.to_dict())
        self.assertEqual(restored.session_id, "sess-1")
        self.assertEqual(restored.kontrol_listesi.aktorler, ["usta", "danışman"])


class TestReportPipeline(unittest.TestCase):
    def test_dynamic_enum_and_no_sistem(self):
        kl = Checklist(aktorler=["Bir Doktor olarak", "sistem", "Sekreter", "Hasta"])
        actors = extract_allowed_actors(kl)
        self.assertEqual(actors, ["Doktor", "Sekreter", "Hasta"])
        schema = build_dynamic_report_schema(actors, ["kvkk_hassas_veri"])
        enum_vals = schema["properties"]["user_stories"]["items"]["properties"]["aktor"]["enum"]
        self.assertEqual(enum_vals, ["Doktor", "Sekreter", "Hasta"])
        self.assertNotIn("sistem", enum_vals)

    def test_hidden_triggers_specificity(self):
        kl = Checklist(
            aktorler=["doktor", "sekreter", "hasta"],
            veriler=["TC kimlik no", "alerji"],
            is_kurallari=["doktor sadece kendi hastasını görsün"],
            entegrasyonlar=["e-Arşiv", "Paraşüt"],
        )
        turns = [
            {"no": 1, "rol": "musteri", "metin": "Hasta web sitesinden randevu alsın, TC no ve alerji tutulacak, fatura e-Arşiv olsun."},
        ]
        trigs = [t["id"] for t in detect_hidden_triggers(kl, turns)]
        self.assertIn("kvkk_hassas_veri", trigs)
        self.assertIn("rbac_yetkilendirme", trigs)
        self.assertIn("yasal_saklama_arsiv", trigs)
        self.assertIn("hesap_ve_link_guvenligi", trigs)
        self.assertNotIn("cevrimdisi_senkronizasyon", trigs)

        # Bare 'internet' veya 'fatura kesilir' kelimesi kesinti/cekmeme olmadan cevrimdisi tetiklememeli
        turns_web = [{"no": 1, "rol": "musteri", "metin": "Hastalar internetten web sitesine girip randevu alsın, fatura kesilir."}]
        trigs_web = [t["id"] for t in detect_hidden_triggers(kl, turns_web)]
        self.assertNotIn("cevrimdisi_senkronizasyon", trigs_web)

    def test_integration_proper_noun_coverage_and_short_quote(self):
        from app.core.models import EvidenceMatch, UserStory

        kl = Checklist(
            aktorler=["müşteri"],
            entegrasyonlar=["Mobiliz araç konumu"],
        )
        # 'arac' ve 'konum' gecse bile 'Mobiliz' gecmedigi icin eksik yakalanmali!
        story = UserStory(
            id="US-1",
            aktor="müşteri",
            amac="sevkiyatı izlemek",
            ozellik="aracın anlık konumunu görmek",
            cumle="Bir müşteri olarak, sevkiyatı izlemek için aracın anlık konumunu görmek istiyorum.",
            kabul_kriterleri=["Araç konumu canlı görünür."],
            kanit=EvidenceMatch(kanit="takip linki", dogrulandi=True, skor=1.0),
        )
        missing = find_uncovered_checklist_items(kl, [story])
        self.assertEqual(len(missing), 1)
        self.assertIn("Mobiliz", missing[0]["madde"])

        # 3 harfli 'SMS' birebir kelime siniriyla dogrulanabilmeli
        turns = [{"no": 2, "rol": "musteri", "metin": "Bildirim için de SMS olsun."}]
        self.assertTrue(verify_quote_in_turns("SMS", turns, role_filter="musteri")["verified"])

        # 'sistem ... -melidir' temizligi
        _, _, o = clean_story_fields("Veli", "bildirim almak", "sistem, velilere SMS göndermelidir istiyorum.")
        self.assertEqual(o, "velilere SMS göndermek")

    def test_full_pipeline_coverage_tautology_and_evidence(self):
        kl = Checklist(
            aktorler=["danışman", "usta", "muhasebeci"],
            is_akislari=["iş emri açma", "fatura aktarımı"],
            veriler=["plaka", "şasi no"],
            is_kurallari=["5000 TL üzeri parça için müşteri onayı gerekir"],
            entegrasyonlar=["Mikro muhasebe", "SMS servisi"],
            fonksiyonel_olmayan=["internet kesintisinde çalışma"],
        )
        turns = [
            {"no": 1, "rol": "bot", "metin": "E-posta ile bülten göndermek ister misiniz?"},
            {"no": 2, "rol": "musteri", "metin": "Danışman plaka ve şasi no ile iş emri açsın. Müşteri onayı olmadan 5000 TL üstü parça takılmasın."},
            {"no": 3, "rol": "musteri", "metin": "Faturalar Mikro muhasebeye aktarılsın, araç hazır olunca SMS gitsin. Atölyede internet kesilince işler durmasın."},
        ]
        # 1) Ana cagri: totolojik bir story + analist-sizintisi bir story + Mikro & SMS atlanmis!
        # 2) Totoloji onarim cagrisi
        # 3) Kapsama dongusu mini cagrisi (Mikro + SMS + internet ekler)
        # 4) Eksik gizli tetikleyici tamamlayici cagri
        fake = FakeOllamaClient([
            {
                "message": {
                    "content": json.dumps({
                        "user_stories": [
                            {
                                "aktor": "danışman",
                                "amac": "iş emri açmak",
                                "ozellik": "iş emri açmak",  # totoloji!
                                "kanit": "Danışman plaka ve şasi no ile iş emri açsın.",
                                "kabul_kriterleri": ["Plaka ve şasi no zorunludur."],
                            },
                            {
                                "aktor": "usta",
                                "amac": "müşteri izni olmadan yüksek maliyetli işlem yapmamak",
                                "ozellik": "5000 TL üzeri parça için müşteri onayı almak",
                                "kanit": "Müşteri onayı olmadan 5000 TL üstü parça takılmasın.",
                                "kabul_kriterleri": ["5000 TL üzeri parça onay olmadan takılamaz."],
                            },
                            {
                                "aktor": "danışman",
                                "amac": "kampanya bildirmek",
                                "ozellik": "e-posta ile bülten göndermek",  # bot sorusundan sizinti!
                                "kanit": "E-posta ile bülten göndermek ister misiniz?",
                                "kabul_kriterleri": ["Haftalık bülten e-postayla gider."],
                            },
                        ],
                        "gizli_gereksinimler": [
                            {
                                "tetikleyici": "kvkk_hassas_veri",
                                "baslik": "KVKK",
                                "aciklama": "Müşteri verileri şifrelenmelidir.",
                                "kanit_alintisi": "Danışman plaka ve şasi no ile iş emri açsın.",
                            }
                        ],
                    }, ensure_ascii=False)
                },
                "_wall_s": 10.0,
                "load_duration": 0,
                "eval_count": 400,
            },
            # Totoloji onarimi
            {
                "message": {
                    "content": json.dumps({
                        "amac": "araç kabul sürecini düzenli başlatmak",
                        "ozellik": "plaka ve şasi numarasıyla yeni iş emri oluşturmak",
                    }, ensure_ascii=False)
                },
                "_wall_s": 1.0,
                "eval_count": 40,
            },
            # Kapsama yamasi (Mikro + SMS + internet)
            {
                "message": {
                    "content": json.dumps({
                        "user_stories": [
                            {
                                "aktor": "muhasebeci",
                                "amac": "fatura verilerini çift girmemek",
                                "ozellik": "kesilen faturaları Mikro muhasebe yazılımına aktarmak",
                                "kanit": "Faturalar Mikro muhasebeye aktarılsın",
                                "kabul_kriterleri": ["Faturalar Mikro muhasebeye aktarılır."],
                            },
                            {
                                "aktor": "danışman",
                                "amac": "müşteriyi zamanında bilgilendirmek",
                                "ozellik": "araç hazır olunca otomatik SMS göndermek",
                                "kanit": "araç hazır olunca SMS gitsin",
                                "kabul_kriterleri": ["Araç hazır durumunda SMS gönderilir."],
                            },
                            {
                                "aktor": "usta",
                                "amac": "atölyede iş akışının durmaması",
                                "ozellik": "internet kesintisinde kayıt girmeye devam etmek",
                                "kanit": "Atölyede internet kesilince işler durmasın.",
                                "kabul_kriterleri": ["İnternet kesintisinde çevrimdışı çalışır."],
                            },
                        ]
                    }, ensure_ascii=False)
                },
                "_wall_s": 2.5,
                "eval_count": 150,
            },
            # B5+B7: Aktor ve anlamsal sadakat denetimi cagrisi
            {
                "message": {
                    "content": json.dumps({
                        "denetim": [
                            {"id": "US-1", "dogru_aktor": "danışman", "anlamsal_sadakat": "destekleniyor", "gerekce": "Uygun."},
                            {"id": "US-2", "dogru_aktor": "usta", "anlamsal_sadakat": "destekleniyor", "gerekce": "Uygun."},
                            {"id": "US-3", "dogru_aktor": "danışman", "anlamsal_sadakat": "supheli", "gerekce": "Müşteri onaylamadı."},
                            {"id": "US-4", "dogru_aktor": "muhasebeci", "anlamsal_sadakat": "destekleniyor", "gerekce": "Uygun."},
                            {"id": "US-5", "dogru_aktor": "danışman", "anlamsal_sadakat": "destekleniyor", "gerekce": "Uygun."},
                            {"id": "US-6", "dogru_aktor": "usta", "anlamsal_sadakat": "destekleniyor", "gerekce": "Uygun."},
                        ]
                    }, ensure_ascii=False)
                },
                "_wall_s": 2.0,
                "eval_count": 90,
            },
            # Eksik gizli tetikleyici tamamlayici
            {
                "message": {
                    "content": json.dumps({
                        "gizli_gereksinimler": [
                            {
                                "tetikleyici": "cevrimdisi_senkronizasyon",
                                "baslik": "Çevrimdışı Senkronizasyon",
                                "aciklama": "Kesinti sonrası yerel kayıtlar senkronize edilmelidir.",
                                "kanit_alintisi": "Atölyede internet kesilince işler durmasın.",
                            }
                        ]
                    }, ensure_ascii=False)
                },
                "_wall_s": 1.5,
                "eval_count": 80,
            },
        ])

        pipe = ReportPipeline(fake, max_coverage_calls=2)
        res = pipe.generate_verified_report("oto servis", turns, kl, think=True)

        self.assertEqual(res.telemetry.tautology_fixes, 1)
        self.assertGreaterEqual(res.telemetry.coverage_calls, 1)
        self.assertEqual(res.telemetry.coverage_added_stories, 3)
        # Bot sorusundan sizdirilan US-3 teyit_gerekli=True isaretlenmeli!
        us3 = res.user_stories[2]
        self.assertTrue(us3.teyit_gerekli)
        self.assertEqual(us3.kanit.eslesen_rol, "bot")
        # Mikro ve SMS kapsama yamasiyla rapora eklendi
        self.assertIn("Mikro", res.markdown)
        self.assertIn("SMS", res.markdown)
        self.assertEqual(find_uncovered_checklist_items(kl, res.user_stories), [])

    def test_post_audit_regressions_ingenico_triggers_dedup_and_evidence(self):
        # 1. Ingenico / yabanci I-marka korunmali; yerli Isı -> ısı; noktasi unutulmus Imza -> imza; İşlem -> işlem
        self.assertEqual(tr_lower_leading("Ingenico POS ile ödeme almak"), "Ingenico POS ile ödeme almak")
        self.assertEqual(tr_lower_leading("Ininal cüzdan kullanmak"), "Ininal cüzdan kullanmak")
        self.assertEqual(tr_lower_leading("Imza almak"), "imza almak")
        self.assertEqual(tr_lower_leading("Iptal etmek"), "iptal etmek")
        self.assertEqual(tr_lower_leading("Isı ölçümü yapmak"), "ısı ölçümü yapmak")
        self.assertEqual(tr_lower_leading("İşlem kaydı tutmak"), "işlem kaydı tutmak")

        # 2. Tetikleyici yonergeleri baska sektor orneklerini (sekreter/sube/stok/bodrum) sizdirmamali
        for rule in HIDDEN_TRIGGER_RULES:
            y = tr_lower(rule["aciklama_yonerge"])
            for leaked in ("sekreter", "şube", "stok", "bodrum", "kardeş"):
                self.assertNotIn(leaked, y, f"{rule['id']} yonergesinde sizinti: {leaked}")

        # 3. Iki kategoride ayni madde olunca find_uncovered tekillestirmeli ve _is_duplicate_story yakalamali
        kl_dup = Checklist(
            is_akislari=["internet kesintisinde çevrimdışı kayıt tutmak"],
            fonksiyonel_olmayan=["internet kesintisinde çevrimdışı kayıt tutmak"],
        )
        missing = find_uncovered_checklist_items(kl_dup, [])
        self.assertEqual(len(missing), 1)

        ev_dummy = EvidenceMatch(kanit="Aşı karnesi dijital olsun", dogrulandi=True, skor=1.0)
        s_ex = UserStory(
            id="US-1", aktor="veteriner", amac="aşı takibi yapmak",
            ozellik="evcil hayvan aşı karnesini dijital tutmak",
            cumle="Bir veteriner olarak, aşı takibi yapmak için evcil hayvan aşı karnesini dijital tutmak istiyorum.",
            kabul_kriterleri=["Her hayvan için dijital aşı karnesi kaydedilir."],
            kanit=ev_dummy,
        )
        s_dup = UserStory(
            id="US-2", aktor="veteriner", amac="kayıtları korumak",
            ozellik="evcil hayvan aşı karnesini dijital tutmak",
            cumle="Bir veteriner olarak, kayıtları korumak için evcil hayvan aşı karnesini dijital tutmak istiyorum.",
            kabul_kriterleri=["Dijital aşı karnesi sistemde saklanır."],
            kanit=ev_dummy,
        )
        self.assertTrue(_is_duplicate_story(s_dup, [s_ex]))

        # 4. Gunluk Turkce alintidan teknik terimle yazilan gecerli story yanlis alarm vermemeli
        turns = [
            {"no": 4, "rol": "musteri", "metin": "İnternet bazen gidiyo, kayıt girebilmemiz lazım."},
        ]
        ev, needs_confirm = verify_story_evidence(
            {
                "ozellik": "çevrimdışı veri kaydı yapıp bağlantı gelince senkronize etmek",
                "kabul_kriterleri": ["Bağlantı yokken yerel kuyrukta saklanır, gelince senkronize edilir."],
                "kanit": "İnternet bazen gidiyo, kayıt girebilmemiz lazım.",
            },
            turns,
        )
        self.assertTrue(ev.dogrulandi)
        self.assertFalse(needs_confirm)

    def test_tam_paket_group_a_delta_ownership_and_static_kv_system_prompt(self):
        # A2: Delta cikarim ekleme, guncelleme/cikarma ve tekillestirme
        cur = Checklist(
            aktorler=["veteriner"],
            is_kurallari=["randevular 10 dakika arayla alınır", "nakit ödeme kabul edilir"],
            entegrasyonlar=["Ingenico POS"],
        )
        delta = {
            "ekle": {
                "aktorler": ["veteriner", "tekniker"],
                "is_kurallari": ["randevular 15 dakika arayla alınır"],
                "entegrasyonlar": ["SMS servisi"],
            },
            "cikar": {
                "is_kurallari": ["randevular 10 dakika arayla alınır"],
            },
        }
        merged = apply_checklist_delta(cur, delta, "pardon 10 değil 15 dakika arayla alınsın, bi de SMS gitsin")
        self.assertEqual(merged.aktorler, ["veteriner", "tekniker"])
        self.assertNotIn("randevular 10 dakika arayla alınır", merged.is_kurallari)
        self.assertIn("randevular 15 dakika arayla alınır", merged.is_kurallari)
        self.assertEqual(merged.entegrasyonlar, ["Ingenico POS", "SMS servisi"])

        # A3: Sahibi belirsiz kritik rapor/is akisi tespiti + diyalog prompt enjeksiyonu
        kl_unowned = Checklist(
            aktorler=["veteriner", "kuaför"],
            is_akislari=["veteriner muayene yapar", "aylık ciro raporu görüntüleme"],
        )
        unowned = find_unowned_workflow_or_report(kl_unowned)
        self.assertEqual(unowned, "aylık ciro raporu görüntüleme")

        # A4: Sistem prompt'u kontrol listesi degisse bile byte-birebir SABIT kalmali (Ollama KV cache)
        eng = InterviewEngine(FakeOllamaClient([]))
        s = InterviewSession(
            session_id="kv-1",
            sektor="veteriner kliniği",
            turlar=[
                Turn(no=1, rol="bot", metin="Merhaba", hedef_alan="aktorler"),
                Turn(no=2, rol="musteri", metin="Veteriner ve kuaför var, aylık ciro raporu da lazım."),
            ],
            kontrol_listesi=Checklist(aktorler=["veteriner"]),
        )
        msgs1 = eng._build_dialog_messages(s, "is_kurallari")
        s.kontrol_listesi = kl_unowned
        msgs2 = eng._build_dialog_messages(s, "is_kurallari")
        self.assertEqual(msgs1[0]["content"], msgs2[0]["content"])
        self.assertIn("aylık ciro raporu görüntüleme", msgs2[-1]["content"])
        self.assertIn("Mevcut özet:", msgs2[-1]["content"])

    def test_delta_cikar_requires_customer_correction(self):
        # Canli vet testinde modelin urettigi ham delta: hicbir sey iptal edilmedigi halde 'cikar' dolu
        cur = Checklist(
            aktorler=["Veteriner", "Teknisyen", "Kuaför"],
            is_akislari=["Randevu alma (WhatsApp üzerinden gelen taleplerin sisteme girişi)"],
        )
        delta = {
            "ekle": {
                "aktorler": ["Hayvan Sahibi"],
                "is_akislari": ["Veteriner muayene kaydı oluşturma", "Veteriner reçete yazma"],
                "entegrasyonlar": ["SMS (Aşı hatırlatma)", "POS (Ingenico)"],
            },
            "cikar": {
                "aktorler": ["Veteriner", "Teknisyen", "Kuaför"],
                "is_akislari": ["Randevu alma (WhatsApp üzerinden gelen taleplerin sisteme girişi)"],
            },
        }
        msg = (
            "dedim ya veterinerler muayene yazıyo reçete yazıyo, tekniker aşı yapıyo, kuaför sadece kendi "
            "randevularını görsün fiyatları görmesin. hayvan sahibi de telefondan aşı hatırlatma sms i alabilse "
            "süper olur. aşıdan 3 gün önce gitsin sms. ödeme nakit ya da pos, pos ingenico"
        )
        merged = apply_checklist_delta(cur, delta, msg)
        self.assertEqual(merged.aktorler, ["Veteriner", "Teknisyen", "Kuaför", "Hayvan Sahibi"])
        self.assertIn("Randevu alma (WhatsApp üzerinden gelen taleplerin sisteme girişi)", merged.is_akislari)
        self.assertIn("Veteriner reçete yazma", merged.is_akislari)
        self.assertEqual(merged.entegrasyonlar, ["SMS (Aşı hatırlatma)", "POS (Ingenico)"])

        # Gercek duzeltme: yalnizca duzeltilen kural silinir; ayni mesajda yanlislikla 'cikar'a yazilan aktor kalir
        cur2 = Checklist(
            aktorler=["Veteriner"],
            is_kurallari=["Aşı hatırlatma SMS'i aşıdan 3 gün önce gönderilir"],
        )
        delta2 = {
            "ekle": {"is_kurallari": [
                "Aşı hatırlatma SMS'i aşıdan 1 hafta önce gönderilir",
                "Aşı hatırlatma SMS'i aşıdan 1 gün önce tekrar gönderilir",
            ]},
            "cikar": {"aktorler": ["Veteriner"], "is_kurallari": ["Aşı hatırlatma SMS'i aşıdan 3 gün önce gönderilir"]},
        }
        msg2 = "ha bi de sms konusunda düzeltme yapayım 3 gün az kalıyo, 1 hafta önce gitsin bi de aşıdan 1 gün önce tekrar gitsin"
        merged2 = apply_checklist_delta(cur2, delta2, msg2)
        self.assertEqual(merged2.aktorler, ["Veteriner"])
        self.assertEqual(merged2.is_kurallari, [
            "Aşı hatırlatma SMS'i aşıdan 1 hafta önce gönderilir",
            "Aşı hatırlatma SMS'i aşıdan 1 gün önce tekrar gönderilir",
        ])

        # 'artık nakit olmasın' yalnizca nakit maddesini siler; 'kasiyer yok' aktoru siler
        cur3 = Checklist(aktorler=["Kasiyer", "Garson"], is_kurallari=["Nakit ödeme kabul edilir", "Kartla ödeme alınır"])
        delta3 = {"cikar": {"aktorler": ["Kasiyer", "Garson"], "is_kurallari": ["Nakit ödeme kabul edilir", "Kartla ödeme alınır"]}}
        merged3 = apply_checklist_delta(cur3, delta3, "artık nakit olmasın. kasiyer yok, kasaya ben bakıyorum. garsonlar servis yapar")
        self.assertEqual(merged3.aktorler, ["Garson"])
        self.assertEqual(merged3.is_kurallari, ["Kartla ödeme alınır"])

        # Musteri metni yoksa hicbir 'cikar' uygulanmaz (bilgi kaybi yerine fazla madde)
        self.assertEqual(apply_checklist_delta(cur3, delta3).aktorler, ["Kasiyer", "Garson"])

    def test_repair_turkish_morphology(self):
        cases = {
            "Müşteri, telefonla randevu talebindesinde bulunuyor.": "Müşteri, telefonla randevu talebinde bulunuyor.",
            "talebindesindeki not": "talebindeki not",
            "Bu randevileri kim görecek?": "Bu randevuları kim görecek?",
            "Bu randevilerde hangi bilgiler var?": "Bu randevularda hangi bilgiler var?",
            "geçmiş randevilerini görmek": "geçmiş randevularını görmek",
            "daha önce aldığı randeviyi sorgulamak": "daha önce aldığı randevuyu sorgulamak",
            "randevları görebilmelidir": "randevuları görebilmelidir",
            "randevılarımı unutuyorum": "randevularımı unutuyorum",
            "Randevinin saati": "Randevunun saati",
            "randevide": "randevuda",
        }
        for bad, good in cases.items():
            self.assertEqual(repair_turkish_morphology(bad), good)
        # Gercek kelimelere ve dogru yazilmis 'randevu' bicimlerine dokunulmaz
        for ok in ("ajandasında", "çantasında", "tentesinde", "kumandasında", "listesinde", "içinde", "kendisinde",
                   "randevu", "randevuları", "Randevularda", "randevunun", "siparişinde"):
            self.assertEqual(repair_turkish_morphology(ok), ok)
        # Kontrol listesine her turda uygulanir -> bozuk kelime sonraki turlara kopyalanmaz
        kl = Checklist(is_akislari=["Müşteri, telefonla randevu talebindesinde bulunuyor."], veriler=["Geçmiş randevileri"])
        cleaned = sanitize_checklist(kl, "")
        self.assertEqual(cleaned.is_akislari, ["Müşteri, telefonla randevu talebinde bulunuyor."])
        self.assertEqual(cleaned.veriler, ["Geçmiş randevuları"])

    def test_extraction_prompt_includes_answered_bot_question(self):
        q = "Randevu alındıktan sonra müşteriye otomatik bir onay mesajı gönderilmesi sizin için önemli mi?"
        new_reply = "Peki ekibinizle aynı anda kullanacak mısınız?"
        # Streaming akisi: musteri cevabindan SONRA yeni bot yaniti zaten eklenmis olur -> o degil, cevaplanan soru secilmeli
        s = InterviewSession(
            session_id="q-1",
            sektor="berber",
            turlar=[
                Turn(no=1, rol="bot", metin="Merhaba", hedef_alan="aktorler"),
                Turn(no=2, rol="musteri", metin="telefonla randevu alıyorum"),
                Turn(no=3, rol="bot", metin=q, hedef_alan="fonksiyonel_olmayan"),
                Turn(no=4, rol="musteri", metin="evet"),
                Turn(no=5, rol="bot", metin=new_reply, hedef_alan="fonksiyonel_olmayan"),
            ],
        )
        self.assertEqual(last_bot_question_before_customer(s), q)
        fake = FakeOllamaClient([{
            "message": {"content": json.dumps({
                "ekle": {"is_akislari": ["Randevu alındıktan sonra müşteriye otomatik onay mesajı gönderilmesi"]},
                "cikar": {},
            }, ensure_ascii=False)},
            "_wall_s": 0.1,
        }])
        eng = InterviewEngine(fake)
        kl, _ = eng.update_checklist(s, "evet")
        user_prompt = fake.calls[0]["messages"][1]["content"]
        self.assertIn(q, user_prompt)
        self.assertNotIn(new_reply, user_prompt)
        self.assertLess(user_prompt.index(q), user_prompt.index('"evet"'))
        self.assertEqual(kl.is_akislari, ["Randevu alındıktan sonra müşteriye otomatik onay mesajı gönderilmesi"])
        # Uzun cevapta soru verilmez (model sorudaki oneriyi uzun ve baska konudaki cevaba eklemesin)
        long_answer = "pastacılar sadece üretim listesini görsün fiyatları görmesin, kurye de adres ile telefonu görsün"
        s.turlar[3] = Turn(no=4, rol="musteri", metin=long_answer)
        fake2 = FakeOllamaClient([{"message": {"content": '{"ekle": {}, "cikar": {}}'}, "_wall_s": 0.1}])
        InterviewEngine(fake2).update_checklist(s, long_answer)
        self.assertNotIn(q, fake2.calls[0]["messages"][1]["content"])
        # Ilk musteri mesajinda onceki soru acilis mesajidir; bot turu yoksa blok eklenmez
        self.assertEqual(last_bot_question_before_customer(InterviewSession(session_id="q-2", sektor="x")), "")

    def test_musteri_kept_for_business_owner_roles(self):
        bakery_text = (
            "pastanenin sahibiyim, 2 tane pastacı ustamız var. müşteri sipariş verince yaş pasta en az 2 gün önceden alınsın"
        )
        kl = Checklist(aktorler=["Pastane Sahibi", "Pastacı", "Müşteri"])
        self.assertEqual(sanitize_checklist(kl, bakery_text).aktorler, ["Pastane Sahibi", "Pastacı", "Müşteri"])
        # Musteri 'müşteri' demese bile konusan kisinin isletmesi ('X sahibiyim') gercek musteriyi silmez
        kl_cafe = Checklist(aktorler=["Kahveci Sahibi", "Müşteri"])
        self.assertEqual(
            sanitize_checklist(kl_cafe, "kahvecinin sahibiyim, siparişler masadan veriliyor").aktorler,
            ["Kahveci Sahibi", "Müşteri"],
        )
        for owner in ("Restoran Sahibi", "Kafe Sahibi", "Otel Sahibi", "Eczane Sahibi", "İş Yeri Sahibi"):
            self.assertIn("Müşteri", sanitize_checklist(Checklist(aktorler=[owner, "Müşteri"]), "").aktorler)
        # Vet: musteri 'müşteri' demiyor ve 'Hayvan Sahibi' ayni kisi -> uydurma 'Müşteri' tekillesir
        vet_text = "hayvan sahibi de telefondan aşı hatırlatma sms i alabilse süper olur"
        self.assertEqual(
            sanitize_checklist(Checklist(aktorler=["Veteriner", "Müşteri", "Hayvan Sahibi"]), vet_text).aktorler,
            ["Veteriner", "Hayvan Sahibi"],
        )
        # Musteri kelimesini kullaniyorsa iki rol de korunur (silme yerine fazla aktor tercih edilir)
        self.assertEqual(
            sanitize_checklist(
                Checklist(aktorler=["Müşteri", "Hayvan Sahibi"]), "müşterilerimiz randevuyu telefondan alıyor"
            ).aktorler,
            ["Müşteri", "Hayvan Sahibi"],
        )

    def test_actor_normalization_and_a3_fonksiyonel_olmayan(self):
        # 1. Parantez ('Tezgahtar (Sube Bazli)' -> 'Tezgahtar'), Veteriner 1/2 -> tek Veteriner,
        #    Kuafor Kiz -> Kuafor, Tablet Kullanicisi silinir, Musteri+Hayvan Sahibi -> Hayvan Sahibi
        kl_vet = Checklist(
            aktorler=[
                "Tezgahtar (Şube Bazlı)", "Veteriner 1", "Veteriner 2", "Kuaför Kız",
                "Tablet Kullanıcısı", "Müşteri", "Hayvan Sahibi", "Mobil Kullanıcı",
            ],
            fonksiyonel_olmayan=["aylık ciro raporu alınabilmesi"],
        )
        cleaned = sanitize_checklist(kl_vet, "")
        self.assertEqual(cleaned.aktorler, ["Tezgahtar", "Veteriner", "Kuaför", "Hayvan Sahibi"])

        # 2. 'Servis Abi' ve 'Engelli Çocuk' anlam kaybi olmadan korunmali; 'Musteri' + 'Firma Sahibi' korunmali;
        #    alan-genel 'Mülk Sahibi' + 'Müşteri' -> 'Mülk Sahibi' tekillesmeli
        kl_preserve = Checklist(aktorler=["Servis Abi", "Engelli Çocuk", "Müşteri", "Firma Sahibi"])
        self.assertEqual(
            sanitize_checklist(kl_preserve, "").aktorler,
            ["Servis Abi", "Engelli Çocuk", "Müşteri", "Firma Sahibi"],
        )
        kl_owner = Checklist(aktorler=["Müşteri", "Mülk Sahibi", "Danışman"])
        self.assertEqual(sanitize_checklist(kl_owner, "").aktorler, ["Mülk Sahibi", "Danışman"])

        # 3. A3 sahipsiz is dedektoru fonksiyonel_olmayan kategorisini de taramali
        self.assertEqual(find_unowned_workflow_or_report(cleaned), "aylık ciro raporu alınabilmesi")

        # 4. Daha once sorulup musteri tarafindan cevapsiz/bos birakilan kategori tekrar sorulmamali (kod garantisi)
        s_skip = InterviewSession(
            session_id="skip-1",
            sektor="kuru temizleme",
            turlar=[
                Turn(no=1, rol="bot", metin="Hız veya yoğun saat beklentiniz var mı?", hedef_alan="fonksiyonel_olmayan"),
                Turn(no=2, rol="musteri", metin="Şimdilik o konuda bir fikrim yok."),
                Turn(no=3, rol="bot", metin="Başka yazılım var mı?", hedef_alan="entegrasyonlar"),
                Turn(no=4, rol="musteri", metin="Yok, kendi başına çalışsın."),
            ],
            kontrol_listesi=Checklist(
                aktorler=["tezgahtar", "patron"],
                is_akislari=["teslim alma", "yıkama"],
                veriler=["müşteri telefonu"],
                is_kurallari=[],
                entegrasyonlar=[],
                fonksiyonel_olmayan=[],
            ),
            sorulma_sayisi={"fonksiyonel_olmayan": 1, "entegrasyonlar": 1},
        )
        nxt = choose_next_target(s_skip)
        self.assertNotEqual(nxt, "fonksiyonel_olmayan")
        self.assertNotEqual(nxt, "entegrasyonlar")
        self.assertEqual(nxt, "is_kurallari")

    def test_tam_paket_group_b_actor_direction_numbers_dedup_and_audit(self):
        # B5: Dis alici rolunde bildirim yonu duzeltmesi + temsilcide korunmasi
        self.assertEqual(
            fix_recipient_notification_direction("Müşteri", "WhatsApp üzerinden bildirim göndermek"),
            "WhatsApp üzerinden bildirim almak",
        )
        self.assertEqual(
            fix_recipient_notification_direction("Veli", "otomatik SMS göndermek"),
            "otomatik SMS almak",
        )
        self.assertEqual(
            fix_recipient_notification_direction("Müşteri temsilcisi", "SMS göndermek"),
            "SMS göndermek",
        )

        # B5: Aktor -> gorev ipuclari
        kl = Checklist(aktorler=["veteriner", "kuaför", "işletme sahibi"])
        turns = [
            {"no": 2, "rol": "musteri", "metin": "Veteriner muayene ve reçete yazar. Kuaför fiyat bilgilerini göremez. İşletme sahibi aylık ciroyu görür."}
        ]
        hints = build_actor_responsibility_hints(kl, turns)
        self.assertIn("`veteriner`", hints)
        self.assertIn("`kuaför`", hints)
        self.assertIn("`işletme sahibi`", hints)

        # B6: Yazili Turkce sayilarin normalizasyonu ve '%10 + 3/üç parça' mukerrer yakalama
        self.assertIn("3", normalize_turkish_numbers("uc parca uzerine yuzde 10 indirim"))
        self.assertEqual(
            extract_numbers("Üç parça ve üzeri siparişte yüzde 10 indirim uygulanır."),
            extract_numbers("3 parça üzeri siparişlerde %10 indirim yapılır."),
        )
        ev = EvidenceMatch(kanit="3 parça üzeri %10 indirim var", dogrulandi=True, skor=1.0)
        s1 = UserStory(
            id="US-1", aktor="kasiyer", amac="müşteri memnuniyeti sağlamak",
            ozellik="üç parça ve üzeri siparişlerde yüzde 10 indirim uygulamak",
            cumle="Bir kasiyer olarak, müşteri memnuniyeti sağlamak için üç parça ve üzeri siparişlerde yüzde 10 indirim uygulamak istiyorum.",
            kabul_kriterleri=["Üç parça üzeri siparişte yüzde 10 indirim düşülür."],
            kanit=ev,
        )
        s2 = UserStory(
            id="US-2", aktor="kasiyer", amac="kampanyayı otomatikleştirmek",
            ozellik="3 parça üzeri siparişlere %10 indirim tanımlamak",
            cumle="Bir kasiyer olarak, kampanyayı otomatikleştirmek için 3 parça üzeri siparişlere %10 indirim tanımlamak istiyorum.",
            kabul_kriterleri=["3 parça üzeri siparişlerde %10 indirim uygulanır."],
            kanit=ev,
        )
        self.assertTrue(_is_duplicate_story(s2, [s1]))
        deduped = deduplicate_stories([s1, s2])
        self.assertEqual(len(deduped), 1)
        self.assertEqual(deduped[0].id, "US-1")

        # B5+B7: _audit_actors_and_semantics yanlis aktoru duzeltir ve supheli story'yi isaretler
        fake_audit = FakeOllamaClient([
            {
                "message": {
                    "content": json.dumps({
                        "denetim": [
                            {"id": "US-1", "dogru_aktor": "işletme sahibi", "anlamsal_sadakat": "destekleniyor", "gerekce": "Ciro raporu işletme sahibine aittir."},
                            {"id": "US-2", "dogru_aktor": "veteriner", "anlamsal_sadakat": "supheli", "gerekce": "POS ile ciro entegrasyonu uydurulmuş."},
                        ]
                    }, ensure_ascii=False)
                },
                "eval_count": 65,
            }
        ])
        pipe = ReportPipeline(fake_audit)
        st_wrong_actor = UserStory(
            id="US-1", aktor="kuaför", amac="geliri izlemek", ozellik="aylık ciro raporunu görüntülemek",
            cumle="Bir kuaför olarak, geliri izlemek için aylık ciro raporunu görüntülemek istiyorum.",
            kabul_kriterleri=["Aylık ciro görünür."],
            kanit=EvidenceMatch(kanit="İşletme sahibi aylık ciroyu görür.", dogrulandi=True, skor=1.0),
        )
        st_halluc = UserStory(
            id="US-2", aktor="veteriner", amac="ciro çekmek", ozellik="ciro verilerini Ingenico POS üzerinden almak",
            cumle="Bir veteriner olarak, ciro çekmek için ciro verilerini Ingenico POS üzerinden almak istiyorum.",
            kabul_kriterleri=["Ciro Ingenico POS entegrasyonu ile gelir."],
            kanit=EvidenceMatch(kanit="Ingenico POS kullanıyoruz.", dogrulandi=True, skor=1.0),
        )
        af, sf, _ = pipe._audit_actors_and_semantics(
            [st_wrong_actor, st_halluc],
            ["veteriner", "kuaför", "işletme sahibi"],
            hints,
            "Tur 2 (Müşteri): İşletme sahibi aylık ciroyu görür. Ingenico POS kullanıyoruz.",
        )
        self.assertEqual(af, 1)
        self.assertEqual(sf, 1)
        self.assertEqual(st_wrong_actor.aktor, "işletme sahibi")
        self.assertIn("Bir işletme sahibi olarak", st_wrong_actor.cumle)
        self.assertTrue(st_halluc.teyit_gerekli)
        self.assertIn("Anlamsal denetim uyarısı:", st_halluc.kanit.not_bilgisi)


if __name__ == "__main__":
    unittest.main()
