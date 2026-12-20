"""Musteriye gosterilen sade dilli sistem ozeti icin cevrimdisi birim testleri (sahte Ollama ile)."""
from __future__ import annotations

import json
import sqlite3
import tempfile
import unittest
from pathlib import Path
from typing import Any

from app.core.customer_summary import (
    build_summary_prompt,
    check_sentence,
    checklist_items,
    represents_source,
    stream_customer_summary,
)
from app.core.models import Checklist, InterviewSession, Turn
from app.web.storage import SessionStore


class FakeStreamClient:
    """chat_stream cagrisinda verilen metni parca parca (satir ortasindan bolerek) akitir."""

    def __init__(self, text: str, fail_after: int | None = None) -> None:
        self.text = text
        self.fail_after = fail_after
        self.calls: list[dict[str, Any]] = []

    def chat_stream(self, messages, **kwargs):
        self.calls.append({"messages": messages, **kwargs})
        for n, i in enumerate(range(0, len(self.text), 7)):
            if self.fail_after is not None and n >= self.fail_after:
                raise RuntimeError("baglanti koptu")
            yield self.text[i:i + 7]


BAKERY = Checklist(
    aktorler=["Pastane Sahibi", "Pastacı", "Müşteri"],
    is_akislari=["Telefonla sipariş alma", "Yemeksepeti siparişlerinin sisteme otomatik düşmesi"],
    veriler=["Müşteri adı", "Müşteri telefonu", "Teslim saati"],
    is_kurallari=["Yaş pasta siparişi en az 2 gün önceden alınmalıdır.", "Kapora oranı %30'dur."],
    entegrasyonlar=["Sipariş hazır olunca müşteriye mesaj"],
    fonksiyonel_olmayan=["Özel günlerde 150 sipariş olabilir"],
)


def _run(client, checklist=BAKERY, ungrounded=None):
    events = list(stream_customer_summary(
        client, model="m", sektor="pastane", checklist=checklist, ungrounded_ids=ungrounded or set()
    ))
    maddeler = [e["madde"] for e in events if e["type"] == "madde"]
    done = [e["summary"] for e in events if e["type"] == "done"]
    return maddeler, done


class TestCustomerSummary(unittest.TestCase):
    def test_prompt_numbers_items_and_keeps_actors_out(self):
        ids = [it["id"] for it in checklist_items(BAKERY)]
        self.assertEqual(ids, ["A1", "A2", "A3", "I1", "I2", "V1", "V2", "V3", "K1", "K2", "E1", "N1"])
        prompt = build_summary_prompt("pastane", BAKERY)
        self.assertIn("I2 (yapılacak iş): Yemeksepeti siparişlerinin sisteme otomatik düşmesi", prompt)
        self.assertIn("Pastane Sahibi, Pastacı, Müşteri", prompt)
        self.assertNotIn("A1", prompt)
        self.assertNotIn("teyit ettirilecek", prompt)
        split = build_summary_prompt("pastane", BAKERY, {"K2", "N1"})
        said, unsure = split.split("teyit ettirilecek")
        self.assertIn("K1 (kural)", said)
        self.assertNotIn("K2", said)
        self.assertIn("K2 (kural): Kapora oranı %30'dur.", unsure)
        self.assertIn("N1 (hız / cihaz / kullanım şartı)", unsure)

    def test_sentence_guards(self):
        self.assertIsNone(check_sentence("Pasta siparişleri en az iki gün önceden alınacak.", ["en az 2 gün önceden"]))
        self.assertIn("sayı", check_sentence("Siparişler 3 gün önceden alınacak.", ["en az 2 gün önceden"]))
        self.assertIn("kanal", check_sentence("Müşterinize SMS gidecek.", ["Sipariş hazır olunca müşteriye mesaj"]))
        self.assertIsNone(check_sentence("Müşterinize SMS gidecek.", ["SMS bildirimi"]))
        # 'pos' kelimesi 'posta' icinde eslesmemeli
        self.assertIsNone(check_sentence("Faturalar e-posta ile gidecek.", ["fatura e-posta ile gönderilir"]))

    def test_information_loss_checks(self):
        # Sayilar yaziyla da olsa korunmali
        self.assertTrue(represents_source("Aşı hatırlatması bir hafta önce gidecek.", "1 hafta önce", "is_kurallari"))
        self.assertTrue(represents_source("Üçten fazla getirene %10 indirim olacak.", "3 parçadan fazla %10 indirim", "is_kurallari"))
        self.assertTrue(represents_source("Aynı anda dört ila beş kişi kullanacak.", "Eşzamanlı kullanım: 4-5 kişi", "fonksiyonel_olmayan"))
        self.assertFalse(represents_source("Sistem çok sipariş gelse de yavaşlamayacak.", "Özel günlerde 150 sipariş", "fonksiyonel_olmayan"))
        # Bilgi adlari 'tum bilgiler' gibi genel bir soze indirgenmemeli
        vague = "Müşteri elbiseyi bırakınca fiş kesilecek ve tüm bilgileri kaydedilecek."
        self.assertFalse(represents_source(vague, "Leke Notu", "veriler"))
        self.assertFalse(represents_source(vague, "Müşteri Adı", "veriler"))
        self.assertTrue(represents_source(vague, "Fiş", "veriler"))
        self.assertTrue(represents_source("Hayvan sahibinin adı, TC'si ve telefonu tutulacak.", "Sahip TC", "veriler"))

        kl = Checklist(
            veriler=["Fiş", "Leke Notu"],
            is_kurallari=["Yaş pasta en az 2 gün önceden", "1 günden az kala sipariş kabul edilmez"],
        )
        client = FakeStreamClient(
            "[V1, V2] Elbise bırakılınca fiş kesilecek ve tüm bilgiler kaydedilecek.\n"
            "[K1, K2] Yaş pastalar en az iki gün önceden sipariş edilecek.\n"
        )
        maddeler, done = _run(client, checklist=kl)
        by_text = {m["metin"]: m["kaynaklar"] for m in maddeler}
        # Cumle yalnizca yansittigi maddelere baglanir; dusurulen maddeler kendi metniyle eklenir
        self.assertEqual(by_text["Elbise bırakılınca fiş kesilecek ve tüm bilgiler kaydedilecek."], ["V1"])
        self.assertEqual(by_text["Yaş pastalar en az iki gün önceden sipariş edilecek."], ["K1"])
        self.assertEqual(by_text["Leke Notu"], ["V2"])
        self.assertEqual(by_text["1 günden az kala sipariş kabul edilmez"], ["K2"])
        self.assertEqual(done[0]["telemetry"]["eksik_yansitilan"], 2)

    def test_stream_validates_every_line_and_fills_gaps(self):
        model_text = (
            "[I1] Siparişleri telefonla alıp sisteme gireceksiniz.\n"
            "[I2] Yemeksepeti siparişleri sisteme kendiliğinden düşecek.\n"
            "[V1, V2, V3] Her siparişte müşterinin adı, telefonu ve teslim saati kaydedilecek.\n"
            "[K1] Yaş pasta siparişleri en az 3 gün önceden alınacak.\n"   # sayi uydurma -> kaynak metin
            "[E1] Sipariş hazır olunca müşterinize SMS gidecek.\n"          # kanal uydurma -> kaynak metin
            "[X9] Sistem bulutta çalışacak.\n"                             # bilinmeyen madde -> atilir
            "[A1] Siz her şeyi yöneteceksiniz.\n"                          # aktor numarasi -> atilir
            "Bu sistem çok kullanışlı olacak.\n"                           # numarasiz -> atilir
            "[I2] Yemeksepeti siparişleri sisteme kendiliğinden düşecek.\n"  # tekrar -> atilir
            "[I1, N1] Telefon siparişleri özel günlerde de hızlı girilecek.\n"  # anlatilmis I1'e donuyor -> atilir
        )
        client = FakeStreamClient(model_text)
        maddeler, done = _run(client, ungrounded={"N1"})
        self.assertEqual(len(done), 1)
        summary = done[0]
        self.assertEqual(client.calls[0]["think"], False)

        texts = [m["metin"] for m in maddeler]
        # Kisiler modele yazdirilmaz, listeden aynen gelir
        self.assertEqual(texts[:3], ["Pastane Sahibi", "Pastacı", "Müşteri"])
        self.assertIn("Her siparişte müşterinin adı, telefonu ve teslim saati kaydedilecek.", texts)
        self.assertIn("Yaş pasta siparişi en az 2 gün önceden alınmalıdır.", texts)
        self.assertIn("Sipariş hazır olunca müşteriye mesaj", texts)
        self.assertFalse(any("bulut" in t or "çok kullanışlı" in t or "yöneteceksiniz" in t for t in texts))
        self.assertFalse(any("3 gün" in t or "SMS" in t for t in texts))
        self.assertEqual(texts.count("Yemeksepeti siparişleri sisteme kendiliğinden düşecek."), 1)
        # Model K2 ve N1'i atladi -> kendi metniyle eklenir; N1 musteri sozunde yok -> teyit bayragi tasir
        # ama ayri kutuya degil, kendi bolumune ("Nasil calisacak") konur: ozet tek bir butundur.
        self.assertIn("Kapora oranı %30'dur.", texts)
        self.assertEqual([m["metin"] for m in maddeler if m["teyit"]], ["Özel günlerde 150 sipariş olabilir"])
        self.assertEqual(summary["teyit_sayisi"], 1)
        self.assertEqual(
            [b["baslik"] for b in summary["bolumler"]],
            ["Sistemde yer alacak kişiler", "Neler yapılabilecek", "Sistemde tutulacak bilgiler",
             "Sistemin uyacağı kurallar", "Bağlantılar ve bildirimler", "Nasıl çalışacak"],
        )
        self.assertEqual([m["metin"] for m in summary["bolumler"][-1]["maddeler"]], ["Özel günlerde 150 sipariş olabilir"])
        # Bolumlerdeki maddeler akistaki maddelerin aynisi ve ayni sirada
        self.assertEqual([m for b in summary["bolumler"] for m in b["maddeler"]],
                         sorted(maddeler, key=lambda m: [b["kategori"] for b in summary["bolumler"]].index(m["kategori"])))
        tel = summary["telemetry"]
        self.assertEqual(tel["kaynakla_degisen"], 2)
        self.assertEqual(tel["kapsanmayan_madde"], 2)
        self.assertGreaterEqual(tel["gecersiz_satir"], 3)
        self.assertEqual(tel["tekrar_satir"], 2)
        self.assertFalse(any("hızlı girilecek" in t for t in texts))
        self.assertIsNone(tel["hata"])
        # Her madde gercek kontrol listesi numaralarina baglidir
        valid = {it["id"] for it in checklist_items(BAKERY)}
        for m in maddeler:
            self.assertTrue(m["kaynaklar"] and set(m["kaynaklar"]) <= valid)

    def test_model_error_and_morphology_repair(self):
        kl = Checklist(is_akislari=["Geçmiş randevuları görme"], veriler=["Randevu saati"])
        client = FakeStreamClient("[I1] Müşteriniz geçmiş randevilerini görebilecek.\n[V1] Randevu saati", fail_after=9)
        maddeler, done = _run(client, checklist=kl)
        texts = [m["metin"] for m in maddeler]
        self.assertIn("Müşteriniz geçmiş randevularını görebilecek.", texts)
        self.assertIn("Randevu saati", texts)  # model koptu -> kaynak metinle tamamlandi
        self.assertIn("baglanti koptu", done[0]["telemetry"]["hata"])

    def test_empty_checklist_makes_no_model_call(self):
        client = FakeStreamClient("")
        maddeler, done = _run(client, checklist=Checklist())
        self.assertEqual(maddeler, [])
        self.assertEqual(done[0]["bolumler"], [])
        self.assertEqual(client.calls, [])


class TestSummaryEndpointAndStorage(unittest.TestCase):
    def test_old_database_gets_summary_column(self):
        with tempfile.TemporaryDirectory() as td:
            db = Path(td) / "old.db"
            conn = sqlite3.connect(db)
            conn.execute(
                "CREATE TABLE sessions (session_id TEXT PRIMARY KEY, proje_adi TEXT NOT NULL, sektor TEXT NOT NULL, "
                "created_at TEXT NOT NULL, updated_at TEXT NOT NULL, session_json TEXT NOT NULL, "
                "confirmation_json TEXT, report_status TEXT NOT NULL DEFAULT 'idle', report_stage TEXT NOT NULL "
                "DEFAULT '', report_mode TEXT NOT NULL DEFAULT 'verified_fast', report_json TEXT, report_error TEXT)"
            )
            conn.commit()
            conn.close()
            store = SessionStore(db)
            store.save_session(InterviewSession(session_id="o-1", sektor="berber"))
            self.assertIsNone(store.get_record("o-1")["summary"])
            store.update_summary("o-1", {"giris": "x"})
            self.assertEqual(store.get_record("o-1")["summary"], {"giris": "x"})

    def test_stream_saves_summary_then_serves_cache_and_marks_stale(self):
        import app.web.server as srv

        with tempfile.TemporaryDirectory() as td:
            store = SessionStore(Path(td) / "t.db")
            sess = InterviewSession(
                session_id="sum-1",
                sektor="berber",
                turlar=[
                    Turn(no=1, rol="bot", metin="Merhaba"),
                    Turn(no=2, rol="musteri", metin="Randevuları telefonla alıyorum, müşteriye onay mesajı gitsin."),
                ],
                kontrol_listesi=Checklist(
                    is_akislari=["Randevu alınınca müşteriye onay mesajı gönderilmesi"],
                    entegrasyonlar=["E-fatura"],
                ),
            )
            store.save_session(sess)
            fake = FakeStreamClient("[I1] Randevu alınınca müşterinize onay mesajı gidecek.\n[E1] E-fatura kesilecek.\n")
            old_store, old_client = srv.store, srv.ollama_client
            srv.store, srv.ollama_client = store, fake
            try:
                def run(force=False):
                    raw = "".join(srv._summary_event_stream(store.get_record("sum-1"), force))
                    evs = []
                    for block in raw.strip().split("\n\n"):
                        name = block.split("\n")[0][len("event: "):]
                        evs.append((name, json.loads(block.split("\n")[1][len("data: "):])))
                    return evs

                evs = run()
                names = [n for n, _ in evs]
                self.assertEqual(names[0], "started")
                self.assertEqual(names[-1], "done")
                summary = evs[-1][1]["summary"]
                self.assertFalse(evs[-1][1]["cached"])
                self.assertEqual(summary["bolumler"][0]["maddeler"][0]["metin"],
                                 "Randevu alınınca müşterinize onay mesajı gidecek.")
                # Musteri 'e-fatura' demedi -> rozet ⚠ -> madde teyit bayragi tasir, kendi bolumunde durur
                entegr = summary["bolumler"][1]
                self.assertEqual(entegr["kategori"], "entegrasyonlar")
                self.assertEqual([(m["metin"], m["teyit"]) for m in entegr["maddeler"]], [("E-fatura kesilecek.", True)])
                self.assertEqual(summary["teyit_sayisi"], 1)
                self.assertFalse(srv._ollama_lock.locked())

                rec = store.get_record("sum-1")
                self.assertEqual(rec["summary"]["_checklist_sig"], srv._checklist_sig(sess.kontrol_listesi))
                self.assertFalse(srv._serialize_record(rec)["summary_stale"])

                # Liste degismediyse model tekrar cagrilmaz
                evs2 = run()
                self.assertEqual([n for n, _ in evs2], ["done"])
                self.assertTrue(evs2[0][1]["cached"])
                self.assertEqual(len(fake.calls), 1)

                # Liste duzenlenince ozet eski sayilir
                sess.kontrol_listesi.veriler.append("Müşteri telefonu")
                store.save_session(sess)
                self.assertTrue(srv._serialize_record(store.get_record("sum-1"))["summary_stale"])
            finally:
                srv.store, srv.ollama_client = old_store, old_client


if __name__ == "__main__":
    unittest.main()
