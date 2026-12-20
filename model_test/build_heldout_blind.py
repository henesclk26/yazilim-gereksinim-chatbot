"""Mühürlü Held-Out (H01, H03, H05) icin gercek kor insan puanlama paketi olusturur.

Tasarim:
  - 3 cesitli sektor (H01 Kres, H03 Surucu Kursu, H05 2-Subeli Optik) x 2 ana kol
    (baseline_nothink vs verified_deep) = 6 maskeli rapor (R01..R06, karistirilmis sira).
  - Raporlardan kol adi, sure, Kanit satirlari ve Tetikleyici etiketleri tamamen
    temizlenir; 6 rapor gorsel olarak birebir ayni notr formatta sunulur (gercek korluk).
  - Uretilen dosyalar:
      1. results/heldout_human_blind_reports.md  (insan degerlendiricinin okuyacagi maskeli raporlar)
      2. results/heldout_human_blind_sheet.csv   (160 satirlik 0/1 puanlama cizelgesi)
      3. results/heldout_human_blind_key.csv     (gizli anahtar + madde bazli LLM 0/1 kararlari; Cohen kappa icin)
"""
from __future__ import annotations

import csv
import json
import random
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MODEL_TEST = ROOT / "model_test"
HELDOUT = MODEL_TEST / "testset_heldout"
RESULTS = MODEL_TEST / "results"
ORIG_RAW = MODEL_TEST / "raw" / "heldout_ablation.jsonl"
VAL_RAW = MODEL_TEST / "raw" / "heldout_2x2_validation.jsonl"

TARGET_SECTORS = ["H01", "H03", "H05"]
TARGET_ARMS = ["baseline_nothink", "verified_deep"]


def load_jsonl(p: Path) -> list[dict]:
    if not p.exists():
        return []
    return [json.loads(ln) for ln in p.read_text(encoding="utf-8").splitlines() if ln.strip()]


def load_merged_reports() -> dict[tuple[str, str], dict]:
    merged: dict[tuple[str, str], dict] = {}
    for r in load_jsonl(ORIG_RAW):
        arm = "baseline_nothink" if r["arm"] == "baseline" else "verified_deep"
        merged[(r["id"], arm)] = r
    for r in load_jsonl(VAL_RAW):
        arm = "verified_deep" if r["arm"] == "verified_deep_uniform" else r["arm"]
        if arm in TARGET_ARMS:
            merged[(r["id"], arm)] = r
    return merged


def render_blind_neutral_report(code: str, sektor: str, report_dict: dict) -> str:
    """Kol kimligini ele veren tum kanit/tetikleyici/telemetri etiketlerini temizleyip notr metin uretir."""
    lines = [
        f"## Rapor {code} — {sektor}",
        "",
        "### User Story Listesi",
        "",
    ]
    for st in report_dict.get("user_stories", []):
        lines.append(f"**{st['id']}:** {st['cumle']}")
        for idx, ac in enumerate(st.get("kabul_kriterleri", []), 1):
            lines.append(f"  - KK{idx}: {ac}")
        lines.append("")

    lines.append("### Gizli (Örtük) Gereksinimler")
    lines.append("")
    for gr in report_dict.get("gizli_gereksinimler", []):
        lines.append(f"- **{gr['id']} — {gr['baslik']}:** {gr['aciklama']}")
    lines.append("")
    lines.append("---")
    lines.append("")
    return "\n".join(lines)


def load_llm_item_decisions() -> dict[tuple[str, str, str], int]:
    """heldout_ablation_eval_details.csv dosyasindan madde bazli LLM 0/1 kararlarini cikarir."""
    details_p = RESULTS / "heldout_ablation_eval_details.csv"
    decisions: dict[tuple[str, str, str], int] = {}
    if not details_p.exists():
        return decisions

    docs = {
        json.loads(fp.read_text(encoding="utf-8"))["id"]: json.loads(fp.read_text(encoding="utf-8"))
        for fp in sorted(HELDOUT.glob("heldout_*.json"))
    }
    with details_p.open("r", encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            hid = row["id"]
            arm = "baseline_nothink" if row["arm"] == "baseline" else "verified_deep"
            doc = docs[hid]

            # Kacirilan acik madde ID'lerini parse et (or: "A01(müdür), A03(bakıcı)")
            missed_codes = set(re.findall(r"A\d{2}", row.get("kacirilan_acik_ozet", "")))
            for item in doc["acik_gereksinimler"]:
                short = item["id"].split("-")[-1]  # A01
                decisions[(hid, arm, item["id"])] = 0 if short in missed_codes else 1

            # Yakalanan gizli ID'lerini parse et (or: "H01-G01; H01-G03")
            hit_hidden = {x.strip() for x in row.get("yakalanan_gizli_idler", "").split(";") if x.strip()}
            for item in doc["gizli_gereksinimler"]:
                decisions[(hid, arm, item["id"])] = 1 if item["id"] in hit_hidden else 0

    return decisions


def main() -> None:
    merged = load_merged_reports()
    llm_dec = load_llm_item_decisions()

    docs = {
        json.loads(fp.read_text(encoding="utf-8"))["id"]: json.loads(fp.read_text(encoding="utf-8"))
        for fp in sorted(HELDOUT.glob("heldout_*.json"))
    }

    pairs: list[tuple[str, str]] = []
    for hid in TARGET_SECTORS:
        for arm in TARGET_ARMS:
            if (hid, arm) not in merged:
                raise SystemExit(f"Eksik rapor: {(hid, arm)}")
            pairs.append((hid, arm))

    rng = random.Random(20261219)
    rng.shuffle(pairs)

    md_parts = [
        "# Mühürlü Held-Out — Gerçek Kör İnsan Değerlendirme Raporları (R01–R06)",
        "",
        "Bu dosyada 3 farklı sektörden (`H01`, `H03`, `H05`) iki farklı sistem çıktısı kol isimleri, "
        "kanıt etiketleri ve kural adları tamamen gizlenerek karışık sırada verilmiştir.",
        "",
        "**Puanlama Talimatı:**",
        "1. `heldout_human_blind_sheet.csv` dosyasını Excel veya metin editöründe açın.",
        "2. Her satırda ilgili `report_code` (`R01`–`R06`) raporuna bakıp `altin_gereksinim` maddesinin "
        "rapordaki User Story'lerde, kabul kriterlerinde veya gizli gereksinimlerde **doğru ve çarpıtılmadan** "
        "karşılanıp karşılanmadığını değerlendirin.",
        "3. `karsilandi_0_1` sütununa **1** (karşılandı) veya **0** (eksik / çarpıtılmış) yazın.",
        "4. Bitince şu komutu çalıştırın: `python model_test/score_human_blind.py`",
        "",
        "---",
        "",
    ]

    sheet_rows = []
    key_rows = []
    eval_counter = 0

    for idx, (hid, arm) in enumerate(pairs, 1):
        code = f"R{idx:02d}"
        doc = docs[hid]
        rec = merged[(hid, arm)]
        md_parts.append(render_blind_neutral_report(code, doc["sektor"], rec["report"]))

        for item in doc["acik_gereksinimler"]:
            eval_counter += 1
            eid = f"E{eval_counter:03d}"
            sheet_rows.append({
                "eval_id": eid,
                "report_code": code,
                "sektor": doc["sektor"],
                "madde_tipi": "acik",
                "madde_id": item["id"],
                "altin_gereksinim": item["metin"],
                "karsilandi_0_1": "",
                "notlar": "",
            })
            key_rows.append({
                "eval_id": eid,
                "report_code": code,
                "sektor_id": hid,
                "true_arm": arm,
                "madde_tipi": "acik",
                "madde_id": item["id"],
                "llm_0_1": llm_dec.get((hid, arm, item["id"]), ""),
            })

        for item in doc["gizli_gereksinimler"]:
            eval_counter += 1
            eid = f"E{eval_counter:03d}"
            sheet_rows.append({
                "eval_id": eid,
                "report_code": code,
                "sektor": doc["sektor"],
                "madde_tipi": "gizli",
                "madde_id": item["id"],
                "altin_gereksinim": item["metin"],
                "karsilandi_0_1": "",
                "notlar": "",
            })
            key_rows.append({
                "eval_id": eid,
                "report_code": code,
                "sektor_id": hid,
                "true_arm": arm,
                "madde_tipi": "gizli",
                "madde_id": item["id"],
                "llm_0_1": llm_dec.get((hid, arm, item["id"]), ""),
            })

    (RESULTS / "heldout_human_blind_reports.md").write_text("\n".join(md_parts), encoding="utf-8")

    with (RESULTS / "heldout_human_blind_sheet.csv").open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(
            f,
            fieldnames=["eval_id", "report_code", "sektor", "madde_tipi", "madde_id", "altin_gereksinim", "karsilandi_0_1", "notlar"],
        )
        w.writeheader()
        w.writerows(sheet_rows)

    with (RESULTS / "heldout_human_blind_key.csv").open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(
            f,
            fieldnames=["eval_id", "report_code", "sektor_id", "true_arm", "madde_tipi", "madde_id", "llm_0_1"],
        )
        w.writeheader()
        w.writerows(key_rows)

    print(
        f"Kor insan degerlendirme paketi hazir: 6 maskeli rapor (R01..R06), {len(sheet_rows)} satir "
        f"(H01, H03, H05 x baseline_nothink/verified_deep)."
    )


if __name__ == "__main__":
    main()
