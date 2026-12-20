"""2. bagimsiz insan puanlayici icin temiz kor formlar ve referans transkript paketi uretir:

1. heldout_human_blind_rater2_36.csv:
   Ayni 36 gizli gereksinim satirini (R01-R06; H01, H03, H05) yalnizca karsilandi_0_1 + notlar ile uretir
   (gizli gereksinimlerin aktoru olmadigindan aktor sutunu burada yer almaz).
2. heldout_blind_transcripts.md:
   H01-H06 sektorlerinin gorusme transkriptlerini icerir; boylece aktor dogrulugunu puanlayacak kisi
   hangi rolun ne yaptigini dogrudan musteri sozlerinden gorebilir.
3. heldout_human_blind_actors_sheet.csv:
   R01-R06 maskeli raporlarindaki (eb74/a82e/ff7c) 59 User Story icin kor aktor dogrulugu formu.
4. heldout_ae36_fast_actors_80_sheet.csv:
   Teslim edilen ae36e95 verified_fast ciktilarindaki 80 User Story (H01-H06) icin dogrudan
   rol kaymasi dogrulama formu (tezde raporlanan 8/80 orani bu form ile insan tarafindan dogrulanabilir).
"""
from __future__ import annotations

import csv
import json
import re
from pathlib import Path

from score_human_blind import _load_csv

MODEL_TEST = Path(__file__).resolve().parent
RESULTS_DIR = MODEL_TEST / "results"
HELDOUT_DIR = MODEL_TEST / "testset_heldout"
FINAL_RAW = MODEL_TEST / "raw" / "heldout_final_validation.jsonl"


def build_hidden_rater2_sheet() -> None:
    src = RESULTS_DIR / "heldout_human_blind_sheet.csv"
    dst = RESULTS_DIR / "heldout_human_blind_rater2_36.csv"
    rows = _load_csv(src)
    hidden_rows = [r for r in rows if (r.get("madde_tipi") or "").strip() == "gizli"]
    fieldnames = [
        "eval_id",
        "report_code",
        "sektor",
        "madde_tipi",
        "madde_id",
        "altin_gereksinim",
        "karsilandi_0_1",
        "notlar",
    ]
    with dst.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        for r in hidden_rows:
            w.writerow({
                "eval_id": r["eval_id"],
                "report_code": r["report_code"],
                "sektor": r["sektor"],
                "madde_tipi": r["madde_tipi"],
                "madde_id": r["madde_id"],
                "altin_gereksinim": r["altin_gereksinim"],
                "karsilandi_0_1": "",
                "notlar": "",
            })
    print(f"Olusturuldu: {dst} ({len(hidden_rows)} gizli satir)")


def build_blind_transcripts_reference() -> None:
    dst = RESULTS_DIR / "heldout_blind_transcripts.md"
    lines = [
        "# Mühürlü Held-Out (H01–H06) Görüşme Transkriptleri — İnsan Puanlama Referansı",
        "",
        "Bu dosya, `heldout_human_blind_actors_sheet.csv` (59 story) ve "
        "`heldout_ae36_fast_actors_80_sheet.csv` (80 story) formlarındaki aktör doğruluğunu puanlarken "
        "hangi rolün hangi işi yaptığını doğrudan müşteri sözlerinden doğrulamak için hazırlanmıştır.",
        "",
    ]
    for fp in sorted(HELDOUT_DIR.glob("heldout_*.json")):
        doc = json.loads(fp.read_text(encoding="utf-8"))
        lines.append(f"## {doc['id']} — {doc['sektor']}")
        lines.append(f"**Müşterinin saydığı roller:** {', '.join(doc['kontrol_listesi']['aktorler'])}")
        lines.append("")
        for t in doc["turlar"]:
            who = "Analist" if t["rol"] == "bot" else "Müşteri"
            lines.append(f"- **Tur {t['no']} ({who}):** {t['metin']}")
        lines.append("")
    dst.write_text("\n".join(lines), encoding="utf-8")
    print(f"Olusturuldu: {dst} (6 sektor transkripti)")


def build_story_actors_blind_sheet() -> None:
    rep_md = RESULTS_DIR / "heldout_human_blind_reports.md"
    dst = RESULTS_DIR / "heldout_human_blind_actors_sheet.csv"
    if not rep_md.exists():
        return
    text = rep_md.read_text(encoding="utf-8")
    cur_code = ""
    cur_sektor = ""
    rows = []
    idx = 0
    for line in text.splitlines():
        m_hdr = re.match(r"^##\s+Rapor\s+(R\d+)\s+—\s+(.+)$", line.strip())
        if m_hdr:
            cur_code = m_hdr.group(1).strip()
            cur_sektor = m_hdr.group(2).strip()
            continue
        m_st = re.match(r"^\*\*(US-\d+):\*\*\s+(.+)$", line.strip())
        if m_st and cur_code:
            idx += 1
            sid = m_st.group(1).strip()
            sentence = m_st.group(2).strip()
            m_act = re.match(r"^Bir\s+(.+?)\s+olarak\b", sentence, flags=re.I)
            actor = m_act.group(1).strip() if m_act else ""
            rows.append({
                "story_eval_id": f"S{idx:03d}",
                "report_code": cur_code,
                "sektor": cur_sektor,
                "story_id": sid,
                "aktor": actor,
                "story_cumlesi": sentence,
                "aktor_dogru_0_1": "",
                "hata_tipi_sistem_veya_rol_kaymasi": "",
                "notlar": "",
            })
    fieldnames = [
        "story_eval_id",
        "report_code",
        "sektor",
        "story_id",
        "aktor",
        "story_cumlesi",
        "aktor_dogru_0_1",
        "hata_tipi_sistem_veya_rol_kaymasi",
        "notlar",
    ]
    with dst.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        w.writerows(rows)
    print(f"Olusturuldu: {dst} ({len(rows)} story satiri)")


def build_ae36_fast_actors_80_sheet() -> None:
    dst = RESULTS_DIR / "heldout_ae36_fast_actors_80_sheet.csv"
    if not FINAL_RAW.exists():
        return
    rows = []
    idx = 0
    for line in FINAL_RAW.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        rec = json.loads(line)
        if rec.get("arm") != "verified_fast":
            continue
        for st in rec["report"]["user_stories"]:
            idx += 1
            rows.append({
                "story_eval_id": f"F{idx:03d}",
                "sektor_id": rec["id"],
                "sektor": rec["sektor"],
                "story_id": st["id"],
                "aktor": st["aktor"],
                "story_cumlesi": st["cumle"],
                "kabul_kriterleri": " | ".join(st.get("kabul_kriterleri") or []),
                "aktor_dogru_0_1": "",
                "notlar": "",
            })
    fieldnames = [
        "story_eval_id",
        "sektor_id",
        "sektor",
        "story_id",
        "aktor",
        "story_cumlesi",
        "kabul_kriterleri",
        "aktor_dogru_0_1",
        "notlar",
    ]
    with dst.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        w.writerows(rows)
    print(f"Olusturuldu: {dst} ({len(rows)} ae36 verified_fast story satiri)")


def main() -> None:
    build_hidden_rater2_sheet()
    build_blind_transcripts_reference()
    build_story_actors_blind_sheet()
    build_ae36_fast_actors_80_sheet()


if __name__ == "__main__":
    main()
