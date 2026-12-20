"""Insan kor degerlendirme CSV dosyalarini (Test 3c, Test 4b ve Held-Out Test 6) puanlar.

Test 6 (heldout_human_blind_sheet.csv) icin:
  - Insan acik/gizli recall ve %95 Wilson guven araliklari
  - Madde bazli LLM vs Insan Cohen's kappa (k) uyum katsayisi ve karisiklik matrisi

Kullanim:
  python model_test/score_human_blind.py
"""
from __future__ import annotations

import csv
import io
import math
from collections import defaultdict
from pathlib import Path
from statistics import mean

RESULTS_DIR = Path(__file__).resolve().parent / "results"


def _load_csv(path: Path) -> list[dict[str, str]]:
    # Turkce Excel CSV'yi ';' ayiriciyla ve bazen cp1254 kodlamasiyla kaydeder; ikisini de kabul et.
    raw = path.read_bytes()
    try:
        text = raw.decode("utf-8-sig")
    except UnicodeDecodeError:
        text = raw.decode("cp1254")
    lines = text.splitlines()
    # Turkce Excel / PowerQuery bazen uste 'Column1;Column2;...' baslik satiri ekler
    if lines and lines[0].lower().startswith("column1"):
        text = "\n".join(lines[1:])
        header = lines[1] if len(lines) > 1 else ""
    else:
        header = lines[0] if lines else ""
    delim = ";" if header.count(";") > header.count(",") else ","
    rows = list(csv.DictReader(io.StringIO(text, newline=""), delimiter=delim))
    return [{(k or "").strip(): v for k, v in r.items()} for r in rows]


def _to_float(val: str | None) -> float | None:
    if val is None:
        return None
    s = val.strip().replace(",", ".")
    if not s:
        return None
    try:
        return float(s)
    except ValueError:
        return None


def _to_bin(val: str | None) -> int | None:
    if val is None:
        return None
    s = val.strip().lower()
    if s in ("1", "true", "evet", "e"):
        return 1
    if s in ("0", "false", "hayir", "hayır", "h"):
        return 0
    return None


def wilson_ci(k: int, n: int, z: float = 1.959963984540054) -> tuple[float, float, float]:
    if n == 0:
        return 0.0, 0.0, 0.0
    p = k / n
    denom = 1.0 + z * z / n
    center = (p + z * z / (2.0 * n)) / denom
    half = (z * math.sqrt((p * (1.0 - p) + z * z / (4.0 * n)) / n)) / denom
    return p, max(0.0, center - half), min(1.0, center + half)


def exact_mcnemar_pvalue(b: int, c: int) -> float:
    """Iki yonlu kesin (exact) binom McNemar testi p-degeri (scipy gerektirmez)."""
    n = b + c
    if n == 0:
        return 1.0
    k = min(b, c)
    tail = sum(math.comb(n, i) for i in range(k + 1)) / (2 ** n)
    return min(1.0, 2.0 * tail)


def cohens_kappa(y_human: list[int], y_llm: list[int]) -> dict[str, float | int | str]:
    n = len(y_human)
    if n == 0:
        return {"n": 0, "po": 0.0, "pe": 0.0, "kappa": 0.0, "yorum": "veri yok", "hh": 0, "hl": 0, "lh": 0, "ll": 0}
    hh = sum(1 for h, l in zip(y_human, y_llm) if h == 1 and l == 1)
    hl = sum(1 for h, l in zip(y_human, y_llm) if h == 1 and l == 0)
    lh = sum(1 for h, l in zip(y_human, y_llm) if h == 0 and l == 1)
    ll = sum(1 for h, l in zip(y_human, y_llm) if h == 0 and l == 0)
    po = (hh + ll) / n
    p_h1 = (hh + hl) / n
    p_l1 = (hh + lh) / n
    pe = p_h1 * p_l1 + (1.0 - p_h1) * (1.0 - p_l1)
    kappa = 1.0 if abs(1.0 - pe) < 1e-12 else (po - pe) / (1.0 - pe)

    if kappa >= 0.81:
        yorum = "neredeyse tam uyum (Landis-Koch)"
    elif kappa >= 0.61:
        yorum = "önemli düzeyde uyum (Landis-Koch)"
    elif kappa >= 0.41:
        yorum = "orta düzeyde uyum (Landis-Koch)"
    elif kappa >= 0.21:
        yorum = "kabul edilebilir uyum"
    else:
        yorum = "zayıf uyum"
    return {"n": n, "po": po, "pe": pe, "kappa": kappa, "yorum": yorum, "hh": hh, "hl": hl, "lh": lh, "ll": ll}


def score_test3c() -> str:
    rev_p = RESULTS_DIR / "blind_review.csv"
    key_p = RESULTS_DIR / "blind_review_key.csv"
    if not rev_p.exists() or not key_p.exists():
        return "## Test 3c (Kör Soru Puanlaması)\nDosyalar bulunamadı.\n"

    key = {r["blind_id"]: r["model"] for r in _load_csv(key_p)}
    cols = ["dilbilgisi_1_5", "dogallik_1_5", "jargonsuz_dil_1_5", "hedefe_uygunluk_1_5"]
    per_model: dict[str, dict[str, list[float]]] = defaultdict(lambda: defaultdict(list))
    filled = total = 0

    for row in _load_csv(rev_p):
        total += 1
        vals = [_to_float(row.get(c)) for c in cols]
        if all(v is not None for v in vals):
            filled += 1
            m = key.get(row["blind_id"], "unknown")
            for c, v in zip(cols, vals):
                per_model[m][c].append(v)
            per_model[m]["genel"].append(mean(vals))

    lines = [f"## Test 3c — İnsan Kör Soru Değerlendirmesi ({filled}/{total} satır dolduruldu)\n"]
    if filled == 0:
        lines.append("_Henüz puan girilmemiş (`model_test/results/blind_review.csv`)._\n")
        return "\n".join(lines)

    lines.append("| Model | N | Dilbilgisi | Doğallık | Jargonsuz Dil | Hedefe Uygunluk | Genel Ort. |")
    lines.append("|---|---:|---:|---:|---:|---:|---:|")
    for m, d in sorted(per_model.items(), key=lambda kv: -mean(kv[1]["genel"])):
        n = len(d["genel"])
        lines.append(
            f"| `{m}` | {n} | {mean(d['dilbilgisi_1_5']):.2f} | {mean(d['dogallik_1_5']):.2f} | "
            f"{mean(d['jargonsuz_dil_1_5']):.2f} | {mean(d['hedefe_uygunluk_1_5']):.2f} | **{mean(d['genel']):.2f}** |"
        )
    lines.append("")
    return "\n".join(lines)


def score_test4b() -> str:
    rev_p = RESULTS_DIR / "test4_blind_review.csv"
    key_p = RESULTS_DIR / "test4_blind_key.csv"
    if not rev_p.exists() or not key_p.exists():
        return "## Test 4b (Kör Zor Müşteri Puanlaması)\nDosyalar bulunamadı.\n"

    key = {r["blind_id"]: r["model"] for r in _load_csv(key_p)}
    cols = ["turkce_dogallik_1_5", "hitap_ve_ton_1_5", "toparlama_basarisi_1_5"]
    per_model: dict[str, dict[str, list[float]]] = defaultdict(lambda: defaultdict(list))
    by_case: dict[str, dict[str, float]] = defaultdict(dict)
    filled = total = 0

    for row in _load_csv(rev_p):
        total += 1
        vals = [_to_float(row.get(c)) for c in cols]
        if all(v is not None for v in vals):
            filled += 1
            m = key.get(row["blind_id"], "unknown")
            avg = mean(vals)
            for c, v in zip(cols, vals):
                per_model[m][c].append(v)
            per_model[m]["genel"].append(avg)
            by_case[row["vaka_id"]][m] = avg

    lines = [f"## Test 4b — İnsan Kör Zor Müşteri Değerlendirmesi ({filled}/{total} satır dolduruldu)\n"]
    if filled == 0:
        lines.append("_Henüz puan girilmemiş (`model_test/results/test4_blind_review.csv`)._\n")
        return "\n".join(lines)

    lines.append("| Model | N | Türkçe Doğallık | Hitap ve Ton | Toparlama Başarısı | Genel Ort. |")
    lines.append("|---|---:|---:|---:|---:|---:|")
    for m, d in sorted(per_model.items(), key=lambda kv: -mean(kv[1]["genel"])):
        n = len(d["genel"])
        lines.append(
            f"| `{m}` | {n} | {mean(d['turkce_dogallik_1_5']):.2f} | {mean(d['hitap_ve_ton_1_5']):.2f} | "
            f"{mean(d['toparlama_basarisi_1_5']):.2f} | **{mean(d['genel']):.2f}** |"
        )

    models = sorted(per_model.keys())
    if len(models) == 2:
        m1, m2 = models
        w1 = w2 = tie = 0
        for scores in by_case.values():
            if m1 in scores and m2 in scores:
                if scores[m1] > scores[m2]:
                    w1 += 1
                elif scores[m2] > scores[m1]:
                    w2 += 1
                else:
                    tie += 1
        lines.append(f"\nKafa kafaya galibiyet: `{m1}` **{w1}** — `{m2}` **{w2}** — Berabere **{tie}**.\n")
    return "\n".join(lines)


def score_heldout_blind() -> str:
    sheet_p = RESULTS_DIR / "heldout_human_blind_sheet.csv"
    key_p = RESULTS_DIR / "heldout_human_blind_key.csv"
    if not sheet_p.exists() or not key_p.exists():
        return "## Test 6 — Mühürlü Held-Out Kör İnsan Değerlendirmesi\n_Paket henüz oluşturulmamış (`build_heldout_blind.py`)._\n"

    key_map = {r["eval_id"]: r for r in _load_csv(key_p)}
    rows = _load_csv(sheet_p)
    total = len(rows)
    filled = 0

    by_arm_type: dict[tuple[str, str], list[int]] = defaultdict(list)
    by_item_arm: dict[tuple[str, str], dict[str, int]] = defaultdict(dict)
    r1_by_eval: dict[str, int] = {}
    actor_by_arm: dict[str, list[int]] = defaultdict(list)
    h_all: list[int] = []
    l_all: list[int] = []
    h_by_type: dict[str, list[int]] = defaultdict(list)
    l_by_type: dict[str, list[int]] = defaultdict(list)

    for r in rows:
        hv = _to_bin(r.get("karsilandi_0_1"))
        if hv is None:
            continue
        filled += 1
        krow = key_map[r["eval_id"]]
        arm = krow["true_arm"]
        mtype = krow["madde_tipi"]
        by_arm_type[(arm, mtype)].append(hv)
        by_item_arm[(mtype, krow["madde_id"])][arm] = hv
        r1_by_eval[r["eval_id"]] = hv

        av = _to_bin(r.get("aktor_dogru_0_1"))
        if av is not None:
            actor_by_arm[arm].append(av)

        lv = _to_bin(krow.get("llm_0_1"))
        if lv is not None:
            h_all.append(hv)
            l_all.append(lv)
            h_by_type[mtype].append(hv)
            l_by_type[mtype].append(lv)

    lines = [f"## Test 6 — Mühürlü Held-Out Kör İnsan Değerlendirmesi ({filled}/{total} madde dolduruldu)\n"]
    if filled == 0:
        lines.append("_Henüz puan girilmemiş (`model_test/results/heldout_human_blind_sheet.csv`)._\n")
        return "\n".join(lines)

    lines.append("| Kol | Açık Recall (%95 Wilson GA) | Gizli Recall (%95 Wilson GA) |")
    lines.append("|---|---:|---:|")
    for arm in ["baseline_nothink", "verified_deep"]:
        ac = by_arm_type.get((arm, "acik"), [])
        gz = by_arm_type.get((arm, "gizli"), [])
        if ac:
            ap, alo, ahi = wilson_ci(sum(ac), len(ac))
            ac_str = f"**%{ap*100:.1f}** ({sum(ac)}/{len(ac)}) `[%{alo*100:.1f}–%{ahi*100:.1f}]`"
        else:
            ac_str = "— *(puanlanmadı)*"
        if gz:
            gp, glo, ghi = wilson_ci(sum(gz), len(gz))
            gz_str = f"**%{gp*100:.1f}** ({sum(gz)}/{len(gz)}) `[%{glo*100:.1f}–%{ghi*100:.1f}]`"
        else:
            gz_str = "— *(puanlanmadı)*"
        lines.append(f"| `{arm}` | {ac_str} | {gz_str} |")
    lines.append("")

    if h_all:
        k_all = cohens_kappa(h_all, l_all)
        k_ac = cohens_kappa(h_by_type["acik"], l_by_type["acik"])
        k_gz = cohens_kappa(h_by_type["gizli"], l_by_type["gizli"])
        lines.append("### İnsan — LLM Değerlendirici Uyumu (Cohen's Kappa)")
        lines.append(
            f"- **Genel (N={k_all['n']}):** Ham uyum $p_o = {k_all['po']:.3f}$, "
            f"**$\\kappa = {k_all['kappa']:.3f}$** ({k_all['yorum']}) | "
            f"Matris: İkisi=1: `{k_all['hh']}`, İnsan=1/LLM=0: `{k_all['hl']}`, "
            f"İnsan=0/LLM=1: `{k_all['lh']}`, İkisi=0: `{k_all['ll']}`"
        )
        if k_ac["n"]:
            lines.append(f"- **Açık Gereksinimler (N={k_ac['n']}):** $p_o = {k_ac['po']:.3f}$, $\\kappa = {k_ac['kappa']:.3f}$ ({k_ac['yorum']})")
        if k_gz["n"]:
            lines.append(f"- **Gizli Gereksinimler (N={k_gz['n']}):** $p_o = {k_gz['po']:.3f}$, $\\kappa = {k_gz['kappa']:.3f}$ ({k_gz['yorum']})")
        lines.append("")

    # Eslestirilmis kesin McNemar testi (baseline_nothink vs verified_deep)
    for mtype, label in (("acik", "Açık Gereksinimler"), ("gizli", "Gizli Gereksinimler")):
        pairs = [
            (d["baseline_nothink"], d["verified_deep"])
            for (mt, _), d in by_item_arm.items()
            if mt == mtype and "baseline_nothink" in d and "verified_deep" in d
        ]
        if pairs:
            b = sum(1 for base_v, pipe_v in pairs if base_v == 0 and pipe_v == 1)
            c = sum(1 for base_v, pipe_v in pairs if base_v == 1 and pipe_v == 0)
            pval = exact_mcnemar_pvalue(b, c)
            lines.append(
                f"- **Eşleştirilmiş Kesin McNemar ({label}, N={len(pairs)}):** "
                f"yalnızca pipeline=1: `{b}`, yalnızca baseline=1: `{c}`, iki yönlü $p = {pval:.4f}$"
            )
    # Ayri story-bazli kor aktor dogrulugu formu (heldout_human_blind_actors_sheet.csv)
    report_to_arm = {r["report_code"]: r["true_arm"] for r in key_map.values()}
    act_path = RESULTS_DIR / "heldout_human_blind_actors_sheet.csv"
    if act_path.exists():
        act_rows = _load_csv(act_path)
        act_by_arm: dict[str, list[int]] = defaultdict(list)
        act_filled = 0
        for ar in act_rows:
            av = _to_bin(ar.get("aktor_dogru_0_1"))
            if av is None:
                continue
            act_filled += 1
            arm = report_to_arm.get(ar.get("report_code", ""), "unknown")
            act_by_arm[arm].append(av)
        if act_filled > 0:
            lines.append(f"\n### Story Bazlı Kör Aktör Doğruluğu ({act_filled}/{len(act_rows)} story dolduruldu)")
            for arm in ["baseline_nothink", "verified_deep"]:
                vals = act_by_arm.get(arm, [])
                if vals:
                    ap, alo, ahi = wilson_ci(sum(vals), len(vals))
                    lines.append(
                        f"- `{arm}`: **%{ap*100:.1f}** ({sum(vals)}/{len(vals)}) `[%{alo*100:.1f}–%{ahi*100:.1f}]`"
                    )
        else:
            lines.append(
                f"\n_Story bazlı kör aktör formu hazır (`model_test/results/heldout_human_blind_actors_sheet.csv`, 0/{len(act_rows)} dolu; referans transkriptler: `heldout_blind_transcripts.md`)._"
            )

    # ae36e95 verified_fast 80-story aktor dogrulama formu
    ae36_act = RESULTS_DIR / "heldout_ae36_fast_actors_80_sheet.csv"
    if ae36_act.exists():
        a80_rows = _load_csv(ae36_act)
        a80_vals = [_to_bin(r.get("aktor_dogru_0_1")) for r in a80_rows]
        a80_valid = [v for v in a80_vals if v is not None]
        if a80_valid:
            ap, alo, ahi = wilson_ci(sum(a80_valid), len(a80_valid))
            lines.append(
                f"\n### `ae36e95 verified_fast` Story Aktör Doğruluğu ({len(a80_valid)}/{len(a80_rows)} dolu): "
                f"**%{ap*100:.1f}** ({sum(a80_valid)}/{len(a80_valid)}) `[%{alo*100:.1f}–%{ahi*100:.1f}]` "
                f"(rol kayması: `{len(a80_valid) - sum(a80_valid)}`)"
            )
        else:
            lines.append(
                f"\n_`ae36e95 verified_fast` 80-story aktör formu hazır (`model_test/results/heldout_ae36_fast_actors_80_sheet.csv`, 0/{len(a80_rows)} dolu; transkriptler: `heldout_blind_transcripts.md`)._"
            )

    # 2. Bagimsiz insan puanlayici (heldout_human_blind_rater2_36.csv) varsa Insan-Insan Kappa hesapla
    r2_path = RESULTS_DIR / "heldout_human_blind_rater2_36.csv"
    if r2_path.exists():
        r2_rows = _load_csv(r2_path)
        r1_vec: list[int] = []
        r2_vec: list[int] = []
        r2_llm: list[int] = []
        r2_filled = 0
        for rr in r2_rows:
            v2 = _to_bin(rr.get("karsilandi_0_1"))
            if v2 is None:
                continue
            r2_filled += 1
            eid = rr["eval_id"]
            if eid in r1_by_eval:
                r1_vec.append(r1_by_eval[eid])
                r2_vec.append(v2)
            lv = _to_bin(key_map.get(eid, {}).get("llm_0_1"))
            if lv is not None:
                r2_llm.append(lv)
        if r2_filled > 0 and r1_vec:
            k_hh = cohens_kappa(r1_vec, r2_vec)
            lines.append(
                f"\n### İkinci Bağımsız Puanlayıcı — İnsan-İnsan Uyumu (N={k_hh['n']}/{len(r2_rows)})"
            )
            lines.append(
                f"- **İnsan-1 vs İnsan-2:** Ham uyum $p_o = {k_hh['po']:.3f}$, "
                f"**$\\kappa = {k_hh['kappa']:.3f}$** ({k_hh['yorum']}) | "
                f"Matris: İkisi=1: `{k_hh['hh']}`, İ1=1/İ2=0: `{k_hh['hl']}`, "
                f"İ1=0/İ2=1: `{k_hh['lh']}`, İkisi=0: `{k_hh['ll']}`"
            )
            if len(r2_llm) == len(r2_vec):
                k_r2l = cohens_kappa(r2_vec, r2_llm)
                lines.append(
                    f"- **İnsan-2 vs LLM:** $p_o = {k_r2l['po']:.3f}$, $\\kappa = {k_r2l['kappa']:.3f}$ ({k_r2l['yorum']})"
                )
        else:
            lines.append(
                f"\n_2. bağımsız puanlayıcı formu hazır (`model_test/results/heldout_human_blind_rater2_36.csv`, 0/{len(r2_rows)} dolu); doldurulduğunda İnsan-İnsan $\\kappa$ otomatik hesaplanır._"
            )
    lines.append("")

    return "\n".join(lines)


def main() -> None:
    report = (
        "# İnsan Kör Değerlendirme ve Cohen's Kappa Özeti\n\n"
        + score_heldout_blind()
        + "\n"
        + score_test4b()
        + "\n"
        + score_test3c()
    )
    out = RESULTS_DIR / "human_blind_summary.md"
    out.write_text(report, encoding="utf-8")
    print(report)
    print(f"Kaydedildi: {out}")


if __name__ == "__main__":
    main()
