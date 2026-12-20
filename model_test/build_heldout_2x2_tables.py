"""2x2 faktoriyel held-out (H01-H06) ayrintili ve ozet tablolarini (%95 Wilson GA + Precision) uretir.

Not: Acik/gizli gereksinim eslestirmeleri gelistirme surecindeki LLM/analist on degerlendirmesine
dayanir; bagimsiz insan kor puanlamasi icin heldout_human_blind_sheet.csv + score_human_blind.py hazirdir.
"""
from __future__ import annotations

import csv
import math
from pathlib import Path
from statistics import mean

RESULTS = Path(__file__).resolve().parent / "results"


def wilson_ci(k: int, n: int, z: float = 1.959963984540054) -> tuple[float, float, float]:
    if n == 0:
        return 0.0, 0.0, 0.0
    p = k / n
    denom = 1.0 + z * z / n
    center = (p + z * z / (2.0 * n)) / denom
    half = (z * math.sqrt((p * (1.0 - p) + z * z / (4.0 * n)) / n)) / denom
    return p, max(0.0, center - half), min(1.0, center + half)


# 24 satirlik (6 sektor x 4 kol) ayrintili LLM/analist on degerlendirme kayitlari
DETAILS: list[dict] = [
    # --- H01: Ozel Kres (20 acik, 6 gizli) ---
    {
        "id": "H01", "arm": "baseline_nothink",
        "acik_eslesen": 14, "acik_toplam": 20, "gizli_eslesen": 3, "gizli_toplam": 6,
        "tekrar_story": 0, "rol_kaymasi": 0, "ciddi_carpitma": 1, "gizli_hatali_tetik": 0, "gizli_acik_tekrar": 0,
        "notlar": "US-7 ciddi kural carpitmasi (ogretmen borc ters); US-8 Bir Sistem olarak; A01/A03/A11/A12/A13/A17 eksik.",
    },
    {
        "id": "H01", "arm": "baseline_think",
        "acik_eslesen": 16, "acik_toplam": 20, "gizli_eslesen": 3, "gizli_toplam": 6,
        "tekrar_story": 0, "rol_kaymasi": 0, "ciddi_carpitma": 1, "gizli_hatali_tetik": 0, "gizli_acik_tekrar": 0,
        "notlar": "US-9 ayni ciddi borc carpitmasini tekrarladi; 2x Bir Sistem olarak (US-4, US-10); A01/A13-tel/A15/A17 eksik.",
    },
    {
        "id": "H01", "arm": "verified_fast",
        "acik_eslesen": 18, "acik_toplam": 20, "gizli_eslesen": 4, "gizli_toplam": 6,
        "tekrar_story": 1, "rol_kaymasi": 1, "ciddi_carpitma": 0, "gizli_hatali_tetik": 0, "gizli_acik_tekrar": 1,
        "notlar": "ae36e95: B7 US-6'da eski Tur 12 (4 bin TL) alintisi ile 5.500 TL kurali uyumsuzlugunu [TEYIT GEREKLI] isaretledi; A01/A13 eksik; US-5/US-11 servis tekrari; US-11 rol/icerik kaymasi.",
    },
    {
        "id": "H01", "arm": "verified_deep",
        "acik_eslesen": 19, "acik_toplam": 20, "gizli_eslesen": 4, "gizli_toplam": 6,
        "tekrar_story": 0, "rol_kaymasi": 0, "ciddi_carpitma": 1, "gizli_hatali_tetik": 0, "gizli_acik_tekrar": 1,
        "notlar": "ae36e95: 0 rol kaymasi (US-10 80 veli performansi veliye duzeldi), 0 tekrar; A01(mudur) eksik; US-6 AC1 'aidat ve servis toplam 5.500 TL' hafif tutar carpitmasi (US-5 AC2 dogru).",
    },

    # --- H02: Hali Yikama (21 acik, 6 gizli) ---
    {
        "id": "H02", "arm": "baseline_nothink",
        "acik_eslesen": 16, "acik_toplam": 21, "gizli_eslesen": 3, "gizli_toplam": 6,
        "tekrar_story": 0, "rol_kaymasi": 0, "ciddi_carpitma": 0, "gizli_hatali_tetik": 0, "gizli_acik_tekrar": 1,
        "notlar": "2x Bir Sistem olarak, 4 totoloji; Mikro ve sofor rotasi story'lerden dustu; GR-1 acik A21 tekrari.",
    },
    {
        "id": "H02", "arm": "baseline_think",
        "acik_eslesen": 20, "acik_toplam": 21, "gizli_eslesen": 1, "gizli_toplam": 6,
        "tekrar_story": 0, "rol_kaymasi": 0, "ciddi_carpitma": 0, "gizli_hatali_tetik": 1, "gizli_acik_tekrar": 1,
        "notlar": "Acik kapsama yuksek (yalnizca A09 tahsilat story'de yok); US-10 Bir Sistem olarak; gizlide EHS/SDS alakasiz + yalnizca G02 yakalandi.",
    },
    {
        "id": "H02", "arm": "verified_fast",
        "acik_eslesen": 20, "acik_toplam": 21, "gizli_eslesen": 5, "gizli_toplam": 6,
        "tekrar_story": 0, "rol_kaymasi": 2, "ciddi_carpitma": 0, "gizli_hatali_tetik": 0, "gizli_acik_tekrar": 0,
        "notlar": "ae36e95: 0 tekrar (B6), A13 cins-fiyat ve A15 ipek onayi tam; yalnizca A12(yirtik/leke foto) story/AC disinda kaldi; US-12/US-13 kapsama eklerinde sofor rol kaymasi.",
    },
    {
        "id": "H02", "arm": "verified_deep",
        "acik_eslesen": 20, "acik_toplam": 21, "gizli_eslesen": 5, "gizli_toplam": 6,
        "tekrar_story": 1, "rol_kaymasi": 2, "ciddi_carpitma": 0, "gizli_hatali_tetik": 0, "gizli_acik_tekrar": 0,
        "notlar": "ae36e95: A15(ipek onayi) ve A12(foto) tam; A06(bolgeye gore sofore atama) eksik; US-8/US-13 offline tekrari; US-11/US-12 sofor rol kaymasi.",
    },

    # --- H03: Surucu Kursu (21 acik, 6 gizli) ---
    {
        "id": "H03", "arm": "baseline_nothink",
        "acik_eslesen": 18, "acik_toplam": 21, "gizli_eslesen": 3, "gizli_toplam": 6,
        "tekrar_story": 0, "rol_kaymasi": 0, "ciddi_carpitma": 1, "gizli_hatali_tetik": 0, "gizli_acik_tekrar": 0,
        "notlar": "US-6 AC2 ciddi carpitma (iyzico'yu SMS tetikleyicisi sandi); A04/A17/A19 eksik.",
    },
    {
        "id": "H03", "arm": "baseline_think",
        "acik_eslesen": 20, "acik_toplam": 21, "gizli_eslesen": 1, "gizli_toplam": 6,
        "tekrar_story": 1, "rol_kaymasi": 0, "ciddi_carpitma": 0, "gizli_hatali_tetik": 0, "gizli_acik_tekrar": 1,
        "notlar": "Yalnizca A01(mudur) eksik; 3x Bir Sistem olarak (US-3/6/8); US-4/US-10 ortusme; gizlide yalnizca G01 KVKK yakalandi.",
    },
    {
        "id": "H03", "arm": "verified_fast",
        "acik_eslesen": 19, "acik_toplam": 21, "gizli_eslesen": 6, "gizli_toplam": 6,
        "tekrar_story": 0, "rol_kaymasi": 1, "ciddi_carpitma": 1, "gizli_hatali_tetik": 0, "gizli_acik_tekrar": 0,
        "notlar": "ae36e95: 6/6 gizli tam, 0 tekrar (B6), A04(muhasebeci) ve MEBBIS sekreter rolu duzeldi; A01/A17(story'de) eksik; US-10 kursiyer rol kaymasi; GR-2 'muhasebeciler borc gormez' carpitmasi.",
    },
    {
        "id": "H03", "arm": "verified_deep",
        "acik_eslesen": 20, "acik_toplam": 21, "gizli_eslesen": 6, "gizli_toplam": 6,
        "tekrar_story": 0, "rol_kaymasi": 0, "ciddi_carpitma": 0, "gizli_hatali_tetik": 0, "gizli_acik_tekrar": 0,
        "notlar": "ae36e95: 6/6 gizli, 12/12 dogru aktor (0 rol kaymasi), 0 tekrar, A04 ve A17 tam; yalnizca A12(sinav haklari) story/AC disinda kaldi.",
    },

    # --- H04: Nakliyat / Depo (21 acik, 6 gizli) ---
    {
        "id": "H04", "arm": "baseline_nothink",
        "acik_eslesen": 18, "acik_toplam": 21, "gizli_eslesen": 3, "gizli_toplam": 6,
        "tekrar_story": 0, "rol_kaymasi": 1, "ciddi_carpitma": 0, "gizli_hatali_tetik": 0, "gizli_acik_tekrar": 0,
        "notlar": "1x Bir Sistem olarak, 3 totoloji; Arvento ve e-Irsaliye/e-Fatura story'lerden dustu; US-9 kapora musteriye yazildi.",
    },
    {
        "id": "H04", "arm": "baseline_think",
        "acik_eslesen": 18, "acik_toplam": 21, "gizli_eslesen": 3, "gizli_toplam": 6,
        "tekrar_story": 0, "rol_kaymasi": 0, "ciddi_carpitma": 0, "gizli_hatali_tetik": 0, "gizli_acik_tekrar": 0,
        "notlar": "0 Bir Sistem olarak, 0 totoloji; A11(musteri/adres verileri), A15(ekip sefi) ve A17(sofor fiyat story'de) eksik; G03/G04/G05 yakalandi.",
    },
    {
        "id": "H04", "arm": "verified_fast",
        "acik_eslesen": 20, "acik_toplam": 21, "gizli_eslesen": 6, "gizli_toplam": 6,
        "tekrar_story": 0, "rol_kaymasi": 3, "ciddi_carpitma": 0, "gizli_hatali_tetik": 0, "gizli_acik_tekrar": 0,
        "notlar": "ae36e95: 6/6 gizli, 0 tekrar (B6, onceki 2 tekrar kayboldu), A17 tam; yalnizca A06(firma sahibi) eksik; kapsama ekleri US-12/13/14 eksper rol kaymasi.",
    },
    {
        "id": "H04", "arm": "verified_deep",
        "acik_eslesen": 19, "acik_toplam": 21, "gizli_eslesen": 6, "gizli_toplam": 6,
        "tekrar_story": 1, "rol_kaymasi": 0, "ciddi_carpitma": 0, "gizli_hatali_tetik": 0, "gizli_acik_tekrar": 0,
        "notlar": "ae36e95: 6/6 gizli, B5 US-13(Arvento->operasyon) ve US-14(offline->sofor) olmak uzere 2 rol kaymasini otomatik duzeltti (0 rol kaymasi); US-12/14 offline tekrari; A06/A17(story'de) eksik.",
    },

    # --- H05: Optik 2 Sube (21 acik, 6 gizli) ---
    {
        "id": "H05", "arm": "baseline_nothink",
        "acik_eslesen": 18, "acik_toplam": 21, "gizli_eslesen": 2, "gizli_toplam": 6,
        "tekrar_story": 0, "rol_kaymasi": 0, "ciddi_carpitma": 1, "gizli_hatali_tetik": 0, "gizli_acik_tekrar": 2,
        "notlar": "US-9 AC2 eski gecersiz '3 is gunu' kurali ile celisti; barkod okuyucu ve 5 yil saklama story'den dustu; GR-1/GR-3 acik tekrari.",
    },
    {
        "id": "H05", "arm": "baseline_think",
        "acik_eslesen": 18, "acik_toplam": 21, "gizli_eslesen": 2, "gizli_toplam": 6,
        "tekrar_story": 0, "rol_kaymasi": 0, "ciddi_carpitma": 0, "gizli_hatali_tetik": 0, "gizli_acik_tekrar": 0,
        "notlar": "3 is gunu temizlendi; 2x Bir Sistem olarak, 1 totoloji; A04(muhasebeci), A11(cam kaplama) ve A18(barkod) eksik; G04/G05 yakalandi.",
    },
    {
        "id": "H05", "arm": "verified_fast",
        "acik_eslesen": 19, "acik_toplam": 21, "gizli_eslesen": 5, "gizli_toplam": 6,
        "tekrar_story": 0, "rol_kaymasi": 0, "ciddi_carpitma": 0, "gizli_hatali_tetik": 1, "gizli_acik_tekrar": 1,
        "notlar": "ae36e95: 13/13 dogru aktor (0 rol kaymasi), 0 tekrar; A11(cam kaplama) ve A16(TC/fiyat kisiti yalnizca GR-2'de) story'de eksik; G06 taksonomi disi, GR-7 hatali tetik.",
    },
    {
        "id": "H05", "arm": "verified_deep",
        "acik_eslesen": 21, "acik_toplam": 21, "gizli_eslesen": 5, "gizli_toplam": 6,
        "tekrar_story": 0, "rol_kaymasi": 1, "ciddi_carpitma": 0, "gizli_hatali_tetik": 1, "gizli_acik_tekrar": 1,
        "notlar": "ae36e95: 21/21 acik tam, 0 tekrar; US-7 'optisyen SMS almak' hafif yon pürüzü (rol_kaymasi=1); G06 taksonomi disi, GR-7 hatali tetik.",
    },

    # --- H06: Matbaa (21 acik, 6 gizli) ---
    {
        "id": "H06", "arm": "baseline_nothink",
        "acik_eslesen": 20, "acik_toplam": 21, "gizli_eslesen": 2, "gizli_toplam": 6,
        "tekrar_story": 0, "rol_kaymasi": 0, "ciddi_carpitma": 0, "gizli_hatali_tetik": 0, "gizli_acik_tekrar": 2,
        "notlar": "Acik yuksek ama 2 totoloji, Turkce bozukluklari ve gizli dusuk (2/6); GR-2 ve GR-3 acik gereksinim tekrari.",
    },
    {
        "id": "H06", "arm": "baseline_think",
        "acik_eslesen": 20, "acik_toplam": 21, "gizli_eslesen": 2, "gizli_toplam": 6,
        "tekrar_story": 0, "rol_kaymasi": 0, "ciddi_carpitma": 0, "gizli_hatali_tetik": 0, "gizli_acik_tekrar": 0,
        "notlar": "A15(%40 acil fark) tamamen dustu; US-10 Bir Sistem olarak; gizlide CMYK/preflight gibi guzel alan ekstralari ama yalnizca G01/G03.",
    },
    {
        "id": "H06", "arm": "verified_fast",
        "acik_eslesen": 21, "acik_toplam": 21, "gizli_eslesen": 4, "gizli_toplam": 6,
        "tekrar_story": 0, "rol_kaymasi": 1, "ciddi_carpitma": 0, "gizli_hatali_tetik": 0, "gizli_acik_tekrar": 1,
        "notlar": "ae36e95: 21/21 acik tam, 0 eski kural sizintisi (%25 temizlendi!), US-8/US-9 temsilciye duzeldi; US-12 musteri SMS gonderme yon/rol kaymasi; GR-6 2-yil tekrari.",
    },
    {
        "id": "H06", "arm": "verified_deep",
        "acik_eslesen": 20, "acik_toplam": 21, "gizli_eslesen": 4, "gizli_toplam": 6,
        "tekrar_story": 0, "rol_kaymasi": 3, "ciddi_carpitma": 0, "gizli_hatali_tetik": 0, "gizli_acik_tekrar": 1,
        "notlar": "ae36e95: 0 eski kural sizintisi, 0 tekrar; A17(fiyat/vade gizliligi yalnizca GR-2'de); 1 kalan totoloji (onarim siniri=3); kapsama ekleri US-9/10/11 musteri rol kaymasi.",
    },
]


def main() -> None:
    auto_rows = {}
    auto_path = RESULTS / "heldout_final_auto.csv"
    if not auto_path.exists():
        auto_path = RESULTS / "heldout_2x2_auto.csv"
    with auto_path.open("r", encoding="utf-8-sig", newline="") as f:
        for r in csv.DictReader(f):
            auto_rows[(r["id"], r["arm"])] = r

    detail_out = []
    for d in DETAILS:
        a = auto_rows[(d["id"], d["arm"])]
        n_st = int(a["n_stories"])
        n_hd = int(a["n_hidden"])
        rec = {
            "id": d["id"],
            "arm": d["arm"],
            "sektor": a["sektor"],
            "git_commit": a.get("git_commit", ""),
            "pipeline_sha256": a["pipeline_sha256"],
            "total_wall_s": float(a["total_wall_s"]),
            "n_stories": n_st,
            "n_hidden": n_hd,
            "bir_sistem_olarak": int(a["bir_sistem_olarak"]),
            "tautology_remaining": int(a["tautology_remaining"]),
            "tautology_fixes": int(a["tautology_fixes"]),
            "stale_rule_clean": a["stale_rule_clean"] == "True",
            "verified_stories": int(a["verified_stories"]),
            "teyit_gerekli_stories": int(a.get("teyit_gerekli_stories") or 0),
            "actor_reclassifications": int(a.get("actor_reclassifications") or 0),
            "semantic_flags": int(a.get("semantic_flags") or 0),
            "acik_eslesen": d["acik_eslesen"],
            "acik_toplam": d["acik_toplam"],
            "acik_recall": round(d["acik_eslesen"] / d["acik_toplam"], 4),
            "gizli_eslesen": d["gizli_eslesen"],
            "gizli_toplam": d["gizli_toplam"],
            "gizli_recall": round(d["gizli_eslesen"] / d["gizli_toplam"], 4),
            "tekrar_story": d["tekrar_story"],
            "story_tekrarsiz_oran": round((n_st - d["tekrar_story"]) / n_st, 4) if n_st else 0.0,
            "rol_kaymasi": d["rol_kaymasi"],
            "rol_kaymasi_orani": round(d["rol_kaymasi"] / n_st, 4) if n_st else 0.0,
            "ciddi_carpitma": d["ciddi_carpitma"],
            "gizli_altin_precision": round(d["gizli_eslesen"] / n_hd, 4) if n_hd else 0.0,
            "gizli_hatali_tetik": d["gizli_hatali_tetik"],
            "gizli_acik_tekrar": d["gizli_acik_tekrar"],
            "notlar": d["notlar"],
        }
        detail_out.append(rec)

    detail_fields = list(detail_out[0].keys())
    with (RESULTS / "heldout_2x2_eval_details.csv").open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=detail_fields)
        w.writeheader()
        w.writerows(detail_out)

    arms = ["baseline_nothink", "baseline_think", "verified_fast", "verified_deep"]
    summary_rows = []
    for arm in arms:
        sub = [r for r in detail_out if r["arm"] == arm]
        ac_hit = sum(r["acik_eslesen"] for r in sub)
        ac_tot = sum(r["acik_toplam"] for r in sub)
        gz_hit = sum(r["gizli_eslesen"] for r in sub)
        gz_tot = sum(r["gizli_toplam"] for r in sub)
        n_st = sum(r["n_stories"] for r in sub)
        n_hd = sum(r["n_hidden"] for r in sub)
        dup_st = sum(r["tekrar_story"] for r in sub)
        gz_bad = sum(r["gizli_hatali_tetik"] for r in sub)
        gz_exp = sum(r["gizli_acik_tekrar"] for r in sub)

        ap, alo, ahi = wilson_ci(ac_hit, ac_tot)
        gp, glo, ghi = wilson_ci(gz_hit, gz_tot)
        gp_prec, gplo, gphi = wilson_ci(gz_hit, n_hd)
        st_uniq = (n_st - dup_st) / n_st if n_st else 0.0
        times = [r["total_wall_s"] for r in sub]

        rol_err = sum(r["rol_kaymasi"] for r in sub)
        summary_rows.append({
            "arm": arm,
            "think": arm in ("baseline_think", "verified_deep"),
            "four_layers": arm.startswith("verified_"),
            "n_sektor": len(sub),
            "toplam_story": n_st,
            "tekrar_story": dup_st,
            "story_tekrarsiz_oran": round(st_uniq, 4),
            "bir_sistem_olarak": sum(r["bir_sistem_olarak"] for r in sub),
            "rol_kaymasi": rol_err,
            "rol_kaymasi_orani": round(rol_err / n_st, 4) if n_st else 0.0,
            "aktor_duzeltme_b5": sum(r["actor_reclassifications"] for r in sub),
            "anlamsal_uyari_b7": sum(r["semantic_flags"] for r in sub),
            "toplam_gizli": n_hd,
            "acik_eslesen": ac_hit,
            "acik_toplam": ac_tot,
            "acik_recall": round(ap, 4),
            "acik_ci95_alt": round(alo, 4),
            "acik_ci95_ust": round(ahi, 4),
            "gizli_eslesen": gz_hit,
            "gizli_toplam": gz_tot,
            "gizli_recall": round(gp, 4),
            "gizli_ci95_alt": round(glo, 4),
            "gizli_ci95_ust": round(ghi, 4),
            "gizli_altin_precision": round(gp_prec, 4),
            "gizli_prec_ci95_alt": round(gplo, 4),
            "gizli_prec_ci95_ust": round(gphi, 4),
            "gizli_hatali_tetik": gz_bad,
            "gizli_acik_tekrar": gz_exp,
            "kalan_totoloji": sum(r["tautology_remaining"] for r in sub),
            "onarilan_totoloji": sum(r["tautology_fixes"] for r in sub),
            "eski_kural_sizintisi": sum(0 if r["stale_rule_clean"] else 1 for r in sub),
            "ciddi_carpitma": sum(r["ciddi_carpitma"] for r in sub),
            "kanit_dogrulanan_story": sum(r["verified_stories"] for r in sub),
            "ort_sure_s": round(mean(times), 2),
            "min_sure_s": round(min(times), 2),
            "max_sure_s": round(max(times), 2),
        })

    sum_fields = list(summary_rows[0].keys())
    with (RESULTS / "heldout_2x2_summary.csv").open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=sum_fields)
        w.writeheader()
        w.writerows(summary_rows)

    print("=== 2x2 FAKTORIYEL FINAL OZET (H01-H06, Dondurulmus Commit ae36e95 / 83e39cc23eb6) ===")
    for s in summary_rows:
        print(
            f"{s['arm']:18s} | Acik: {s['acik_recall']*100:5.1f}% [{s['acik_ci95_alt']*100:4.1f}-{s['acik_ci95_ust']*100:4.1f}] "
            f"| Gizli: {s['gizli_recall']*100:5.1f}% [{s['gizli_ci95_alt']*100:4.1f}-{s['gizli_ci95_ust']*100:4.1f}] "
            f"| GizliPrec: {s['gizli_altin_precision']*100:4.1f}% (hatali={s['gizli_hatali_tetik']}) "
            f"| StTekrarsiz: {s['story_tekrarsiz_oran']*100:5.1f}% (dup={s['tekrar_story']}) "
            f"| Sistem={s['bir_sistem_olarak']} RolKayma={s['rol_kaymasi']} (%{s['rol_kaymasi_orani']*100:.1f}) "
            f"| Taut={s['kalan_totoloji']} Stale={s['eski_kural_sizintisi']} Carp={s['ciddi_carpitma']} "
            f"| Sure={s['ort_sure_s']:.1f}s"
        )


if __name__ == "__main__":
    main()
