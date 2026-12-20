"""Faz 1 Dev-Set Dogrulama: InterviewEngine canli smoke test + 4 katmanli ReportPipeline (T01-T03, M01-M02).
Yalnizca mevcut gelistirme setini kullanir; testset_heldout/ klasorune ASLA dokunmaz.
"""
from __future__ import annotations

import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from app.core.interviewer import InterviewEngine
from app.core.models import CATEGORIES, Checklist
from app.core.ollama_client import OllamaClient
from app.core.report_pipeline import ReportPipeline

MODEL_TEST = ROOT / "model_test"
TESTSET = MODEL_TEST / "testset"
RESULTS = MODEL_TEST / "results"
OUTDIR = RESULTS / "dev_pipeline_outputs"
OUTDIR.mkdir(parents=True, exist_ok=True)


def checklist_from_t_json(d: dict) -> Checklist:
    by_cat = {c: [] for c in CATEGORIES}
    for item in d["acik_gereksinimler"]:
        by_cat[item["kategori"]].append(item["metin"])
    return Checklist.from_dict(by_cat)


def load_m_turns(sid: str) -> list[dict]:
    tp = RESULTS / "test5_noisy3d_outputs" / f"run1_{sid}_transkript.md"
    turns = []
    no = 0
    for ln in tp.read_text(encoding="utf-8").splitlines():
        ln = ln.strip()
        if ln.startswith("Müşteri:"):
            no += 1
            turns.append({"no": no, "rol": "musteri", "metin": ln[len("Müşteri:"):].strip()})
        elif ln.startswith("Analist:"):
            no += 1
            turns.append({"no": no, "rol": "bot", "metin": ln[len("Analist:"):].strip()})
    return turns


M_DEV_CHECKLISTS = {
    "M01": Checklist(
        aktorler=["danışman", "usta", "yedek parçacı", "muhasebeci", "patron", "müşteri"],
        is_akislari=[
            "danışmanın araç kabulde iş emri açması ve giriş anında 4-5 fotoğraf çekmesi",
            "ustanın arıza tespiti yapıp müşteri fiyat onayı sonrası tamire geçmesi",
            "parça depoda yoksa parçacının dışarıdan sipariş etmesi ve takılan araca bağlanması",
            "araç hazır olunca müşteriye otomatik SMS ve girişsiz durum takip linki gitmesi",
            "faturaların Mikro muhasebe yazılımına aktarılması",
        ],
        veriler=[
            "plaka, şasi no (zorunlu), kilometre, marka/model, müşteri adı/telefonu",
            "yapılan işlemler, değişen parçalar ve 4-5 adet araç giriş fotoğrafı",
        ],
        is_kurallari=[
            "müşteri onayı olmadan 5.000 TL üzerinde parça takılamaz",
            "yapılan işçiliğe 6 ay garanti verilir; aynı arızayla gelirse sistem uyarır",
            "şasi numarası zorunlu alandır",
            "ustalar fiyat ve fatura tutarlarını göremez, yalnızca kendi iş emrini görür",
            "indirim yetkisi yalnızca patrona aittir",
        ],
        entegrasyonlar=["Mikro muhasebe", "SMS servisi"],
        fonksiyonel_olmayan=[
            "ustaların atölyede büyük ekranlı tabletten kolayca işaretleme yapabilmesi",
            "atölyede internet kesintilerinde işlerin durmaması",
            "geçen yıllardaki müşteri kayıtlarının silinmemesi",
        ],
    ),
    "M02": Checklist(
        aktorler=["yönetim kurulu", "muhasebe görevlisi", "teknik bakım ekibi", "güvenlik", "ev sahibi", "kiracı"],
        is_akislari=[
            "sakinin arıza bildirimi yapması ve teknik bakım ekibinin arızayı giderip kapatması",
            "aylık aidat tahakkuku, banka hesap hareketlerinin otomatik eşleştirilmesi ve online kart ödemesi",
            "güvenliğin kapıda misafir plakası ve daire no girmesi, daire sakinine onay bildirimi gitmesi",
            "yıl sonu genel kurul için kalem kalem gelir-gider bilançosu raporu çıkarılması",
            "ortak alan (tenis kortu, toplantı odası) rezervasyonu",
        ],
        veriler=[
            "blok, daire no, metrekare, ev sahibi ve kiracı bilgileri, araç plakaları",
            "aylık aidat, ekstra demirbaş ödemeleri ve gelir-gider kayıtları",
        ],
        is_kurallari=[
            "aidat son ödeme günü her ayın 15'idir; gecikirse aylık yüzde 5 gecikme tazminatı işler",
            "kiracı çıkınca eski borç ev sahibine geçer",
            "misafir aracı 24 saatten fazla kalırsa güvenliğe uyarı düşer",
            "komşu komşunun borcunu göremez; herkes kendi dairesini ve genel gelir-gideri görür",
            "güvenlik mali verileri hiç göremez",
            "bir daire ortak alan için haftada en fazla 2 saat rezervasyon yapabilir",
        ],
        entegrasyonlar=["banka hesap hareketleri entegrasyonu", "iyzico veya Param online ödeme", "SMS servisi"],
        fonksiyonel_olmayan=[
            "yaşlı sakinler için büyük yazılı sade telefon ekranı",
            "aidat son gününde 200 eşzamanlı kullanıcıda kilitlenmeden 7/24 çalışma",
        ],
    ),
}


def run_interviewer_smoke(client: OllamaClient) -> dict:
    print("=== SMOKE TEST: InterviewEngine (4 tur canli gorusme + kural duzeltme) ===", flush=True)
    eng = InterviewEngine(client)
    sess = eng.start_session("smoke-oto", "oto servis")
    inputs = [
        "Bizim 20 liftli oto servisimiz var, kâğıt iş emriyle dönüyo her şey karışıyor. Kabulde 2 danışman, 8 usta, muhasebeci ve patron var.",
        "Araç gelince danışman plaka ve şasi no ile iş emri açıyor. Müşteri onayı olmadan 2 bin lira üstü parça takılmasın.",
        "Pardon ya 2 bin lira demiştim, parça fiyatları uçtu artık 5 bin lira olsun. Faturaları da Mikro'dan kesiyoz, hazır olunca SMS gitsin. Bu arada kaç paraya yaparsınız?",
        "Atölyede internet arada gidip geliyor o zaman işler durmasın. Başka ekleyeceğim bir şey yok, teşekkürler.",
    ]
    turn_logs = []
    for text in inputs:
        r = eng.process_turn(sess, text)
        turn_logs.append(r)
        print(
            f"  Tur {r['bot_turn']['no']} hedef={r['target_category']} doluluk={r['completion_ratio']} "
            f"sure={r['timings']} bot={r['bot_turn']['metin'][:110]}",
            flush=True,
        )

    kl_str = json.dumps(sess.kontrol_listesi.to_dict(), ensure_ascii=False)
    kl_l = kl_str.lower()
    checks = {
        "has_5000": any(k in kl_l for k in ("5 bin", "5.000", "5000")),
        "stale_2000_removed": not any(k in kl_l for k in ("2 bin", "2.000", "2000")),
        "has_mikro": "mikro" in kl_l,
        "has_sms": "sms" in kl_l,
        "no_sistem_actor": "sistem" not in [a.lower() for a in sess.kontrol_listesi.aktorler],
        "no_kagit_integration": "kâğıt" not in " ".join(sess.kontrol_listesi.entegrasyonlar).lower()
        and "kagit" not in " ".join(sess.kontrol_listesi.entegrasyonlar).lower(),
        "closed_gracefully": sess.tamamlandi,
    }
    print(f"  Smoke kontrolleri: {checks}", flush=True)
    (OUTDIR / "interviewer_smoke.json").write_text(
        json.dumps({"session": sess.to_dict(), "checks": checks, "turns": turn_logs}, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    return checks


def run_dev_reports(client: OllamaClient, only: list[str] | None = None) -> list[dict]:
    pipe = ReportPipeline(client, max_coverage_calls=2)
    cases = []
    for p in sorted(TESTSET.glob("transkript_*.json")):
        d = json.loads(p.read_text(encoding="utf-8"))
        cases.append((d["id"], d["sektor"], d["turlar"], checklist_from_t_json(d)))
    for sid, sektor in [
        ("M01", "oto servis (özel bakım ve onarım atölyesi)"),
        ("M02", "site ve apartman yönetimi (240 daireli site)"),
    ]:
        cases.append((sid, sektor, load_m_turns(sid), M_DEV_CHECKLISTS[sid]))
    if only:
        cases = [c for c in cases if c[0] in set(only)]

    rows = []
    for cid, sektor, turns, kl in cases:
        print(f"\n=== DEV PIPELINE: {cid} ({sektor}) ===", flush=True)
        res = pipe.generate_verified_report(sektor, turns, kl, think=True)
        t = res.telemetry
        bir_sistem = len(re.findall(r"bir\s+sistem\s+olarak", res.markdown, flags=re.I))
        row = {
            "id": cid,
            "total_wall_s": t.total_wall_s,
            "initial_wall_s": t.initial_wall_s,
            "load_s": t.load_s,
            "n_stories": len(res.user_stories),
            "n_hidden": len(res.gizli_gereksinimler),
            "bir_sistem_olarak": bir_sistem,
            "tautology_fixes": t.tautology_fixes,
            "coverage_calls": t.coverage_calls,
            "coverage_added": t.coverage_added_stories,
            "initial_missing_n": len(t.initial_missing_items),
            "remaining_missing_n": len(t.remaining_missing_items),
            "verified_stories": t.verified_story_count,
            "unverified_stories": t.unverified_story_count,
            "fired_triggers_n": len(t.fired_hidden_triggers),
            "eval_tokens_total": t.eval_tokens_total,
        }
        rows.append(row)
        print(json.dumps(row, ensure_ascii=False), flush=True)
        if t.remaining_missing_items:
            print(f"  Kalan eksik liste maddeleri: {t.remaining_missing_items}", flush=True)

        (OUTDIR / f"{cid}_verified.md").write_text(
            f"# {cid} — 4 Katmanlı Doğrulamalı Rapor ({t.total_wall_s}s)\n\n"
            f"- Tetiklenen kurallar: {', '.join(t.fired_hidden_triggers)}\n"
            f"- İlk eksik: {len(t.initial_missing_items)} → Kapsama döngüsü sonrası: {len(t.remaining_missing_items)}\n"
            f"- Doğrulanan story: {t.verified_story_count}/{len(res.user_stories)} | Totoloji onarımı: {t.tautology_fixes}\n\n"
            + res.markdown,
            encoding="utf-8",
        )
        (OUTDIR / f"{cid}_verified.json").write_text(
            json.dumps(res.to_dict(), ensure_ascii=False, indent=2),
            encoding="utf-8",
        )

    with open(RESULTS / "dev_pipeline_summary.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    return rows


def main():
    client = OllamaClient()
    if not client.is_alive():
        sys.exit("Ollama sunucusu (localhost:11434) calismiyor.")
    only = sys.argv[1:]
    if not only:
        run_interviewer_smoke(client)
    run_dev_reports(client, only=only or None)
    client.unload()
    print("\nDev-set dogrulama tamamlandi: results/dev_pipeline_summary.csv")


if __name__ == "__main__":
    main()
