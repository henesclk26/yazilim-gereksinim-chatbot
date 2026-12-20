"""SQLite SessionStore ve web yardimcilari icin birim testleri."""
from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from app.core.models import Checklist, InterviewSession, Turn
from app.web.storage import SessionStore


class TestSessionStore(unittest.TestCase):
    def test_crud_and_report_lifecycle(self):
        with tempfile.TemporaryDirectory() as td:
            store = SessionStore(Path(td) / "test.db")
            sess = InterviewSession(
                session_id="s-101",
                sektor="oto servis",
                turlar=[Turn(no=1, rol="bot", metin="Merhaba")],
                kontrol_listesi=Checklist(aktorler=["usta", "patron"]),
            )
            store.save_session(sess, proje_adi="Test Oto")

            rec = store.get_record("s-101")
            self.assertIsNotNone(rec)
            self.assertEqual(rec["proje_adi"], "Test Oto")
            self.assertEqual(rec["session"].kontrol_listesi.aktorler, ["usta", "patron"])
            self.assertEqual(rec["report_status"], "idle")
            self.assertEqual(rec["report_mode"], "verified_fast")

            # Kontrol listesi degisince report_stale bayragi True olmali
            from app.web.server import _checklist_sig, _is_report_stale

            sig_before = _checklist_sig(sess.kontrol_listesi)
            store.update_report_state(
                "s-101",
                status="done",
                stage="Tamamlandı",
                mode="verified_fast",
                report_dict={"user_stories": [], "gizli_gereksinimler": [], "markdown": "# OK", "telemetry": {}, "_checklist_sig": sig_before},
            )
            self.assertFalse(_is_report_stale(store.get_record("s-101")))

            sess.kontrol_listesi.aktorler.append("klinik sahibi")
            store.save_session(sess)
            self.assertTrue(_is_report_stale(store.get_record("s-101")))

            store.update_report_state("s-101", status="running", stage="2/4 Kanıt doğrulama", mode="verified_fast")
            rec2 = store.get_record("s-101")
            self.assertEqual(rec2["report_status"], "running")
            self.assertEqual(rec2["report_stage"], "2/4 Kanıt doğrulama")

            store.save_session(sess, confirmation={"musteri_adi": "Ahmet", "oncelik": "Acil", "onaylandi": True})
            store.update_report_state(
                "s-101",
                status="done",
                stage="Tamamlandı",
                report_dict={"user_stories": [], "gizli_gereksinimler": [], "markdown": "# OK", "telemetry": {}},
            )
            rec3 = store.get_record("s-101")
            self.assertEqual(rec3["confirmation"]["musteri_adi"], "Ahmet")
            self.assertEqual(rec3["report_status"], "done")
            self.assertEqual(rec3["report"]["markdown"], "# OK")

            listed = store.list_sessions()
            self.assertEqual(len(listed), 1)
            self.assertEqual(listed[0]["report_status"], "done")

            self.assertTrue(store.delete_session("s-101"))
            self.assertIsNone(store.get_record("s-101"))

    def test_checklist_grounding_audit(self):
        from app.web.server import _audit_checklist_grounding

        sess = InterviewSession(
            session_id="s-audit",
            sektor="veteriner kliniği",
            turlar=[
                Turn(no=1, rol="bot", metin="Hangi sistemlerle bağlanılacak?"),
                Turn(
                    no=2,
                    rol="musteri",
                    metin="Faturaları Mikro muhasebeye aktaralım, kasa görevlisi fiş kessin, Ingenico POS var. "
                          "Millet WhatsApp'tan yazıyor. Randevu ve aşı hatırlatması sms i 3 gün önce gitsin. "
                          "Hayvan sahip telefonu ve şube bazlı ciro takip edilsin. Sahada tablet kullanır, "
                          "internet bazen gidiyo, kayıt girebilmemiz lazım.",
                ),
                Turn(no=3, rol="bot", metin="Hatırlatma süresinde değişiklik var mı?"),
                Turn(no=4, rol="musteri", metin="Pardon 3 gün değil 1 hafta önce gitsin."),
            ],
            kontrol_listesi=Checklist(
                aktorler=["kasa görevlisi", "işletme sahibi", "Tablet Kullanıcısı"],
                veriler=["Hayvan sahibinin telefon numarası"],
                is_akislari=["Şube bazlı ciro takibi"],
                is_kurallari=["Aşı SMS'i 1 hafta önce"],
                entegrasyonlar=["Mikro muhasebe", "SMS servisi", "Fiş Yazıcı", "Randevu hatırlatma e-postası"],
                fonksiyonel_olmayan=["İnternet kesintisi durumunda kayıt girişi"],
            ),
        )
        audit = _audit_checklist_grounding(sess)
        integ = {r["text"]: r for r in audit["entegrasyonlar"]}
        self.assertTrue(integ["Mikro muhasebe"]["grounded"])
        self.assertTrue(integ["SMS servisi"]["grounded"])
        self.assertFalse(integ["Fiş Yazıcı"]["grounded"])
        # 'pos' (3 harf) 'postasi' ile eslesmemeli -> uydurma e-posta yakalanmali!
        self.assertFalse(integ["Randevu hatırlatma e-postası"]["grounded"])
        actors = {r["text"]: r for r in audit["aktorler"]}
        self.assertTrue(actors["kasa görevlisi"]["grounded"])
        self.assertFalse(actors["işletme sahibi"]["grounded"])
        self.assertFalse(actors["Tablet Kullanıcısı"]["grounded"])
        # Turkce ek/yumusama, cok-turlu kural ve 'gidiyo -> kesinti' gunluk Turkce koprusu yanlis alarm vermemeli
        self.assertTrue(audit["veriler"][0]["grounded"])
        self.assertTrue(audit["is_akislari"][0]["grounded"])
        self.assertTrue(audit["is_kurallari"][0]["grounded"])
        self.assertTrue(audit["fonksiyonel_olmayan"][0]["grounded"])

    def test_audit_counts_yes_confirmed_question_and_report_repair_keeps_quotes(self):
        from app.web.server import _audit_checklist_grounding, _repair_report_dict

        base_turns = [
            Turn(no=1, rol="bot", metin="Randevu alındıktan sonra müşteriye otomatik bir onay mesajı gönderilsin mi?"),
            Turn(no=2, rol="musteri", metin="evet"),
            Turn(no=3, rol="bot", metin="E-fatura entegrasyonu ister misiniz?"),
            Turn(no=4, rol="musteri", metin="yok, gerek yok"),
        ]
        sess = InterviewSession(
            session_id="s-affirm",
            sektor="berber",
            turlar=base_turns,
            kontrol_listesi=Checklist(
                is_akislari=["Randevu alındıktan sonra müşteriye otomatik onay mesajı gönderilmesi"],
                entegrasyonlar=["E-fatura"],
            ),
        )
        audit = _audit_checklist_grounding(sess)
        # 'evet' ile onaylanan soru musteri sozu sayilir; 'gerek yok' denen oneri sayilmaz
        self.assertTrue(audit["is_akislari"][0]["grounded"])
        self.assertFalse(audit["entegrasyonlar"][0]["grounded"])

        rep = {
            "user_stories": [{
                "id": "US-1",
                "cumle": "Bir Müşteri olarak, randevu talebindesinde bulunmak istiyorum.",
                "kabul_kriterleri": ["Geçmiş randevileri listelenir."],
                "kanit": {"kanit": "randevlarımı unutuyorum", "not_bilgisi": "Alıntı: randevlarımı unutuyorum"},
            }],
            "gizli_gereksinimler": [],
            "markdown": "Bir Müşteri olarak, randevu talebindesinde bulunmak istiyorum.\n> randevlarımı unutuyorum",
            "telemetry": {"initial_missing_items": ["randevileri"]},
        }
        fixed = _repair_report_dict(rep)
        st = fixed["user_stories"][0]
        self.assertEqual(st["cumle"], "Bir Müşteri olarak, randevu talebinde bulunmak istiyorum.")
        self.assertEqual(st["kabul_kriterleri"], ["Geçmiş randevuları listelenir."])
        # Musteri alintisi transkriptle birebir kalir (yazim hatasi olsa bile)
        self.assertEqual(st["kanit"]["kanit"], "randevlarımı unutuyorum")
        self.assertEqual(st["kanit"]["not_bilgisi"], "Alıntı: randevlarımı unutuyorum")
        self.assertEqual(
            fixed["markdown"], "Bir Müşteri olarak, randevu talebinde bulunmak istiyorum.\n> randevlarımı unutuyorum"
        )
        self.assertEqual(fixed["telemetry"], rep["telemetry"])


if __name__ == "__main__":
    unittest.main()
