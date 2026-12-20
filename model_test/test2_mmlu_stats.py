"""Test 2 Turkce MMLU istatistiksel analiz: %95 Wilson guven araliklari + eslestirilmis McNemar testi.
Ham kayitlar: raw/test2_mmlu_*.jsonl
Ciktilar:
  - results/test2_mmlu_ci.csv
  - results/test2_mmlu_mcnemar.csv
"""
import csv
import json
import math
from itertools import combinations

from common import RAW, RESULTS, read_jsonl

LETTERS = "ABCDE"
MODELS_500 = ["gemma4_12b", "qwen35_9b", "gemma4_e4b", "nemotron_e4b"]


def load_correct_map(name: str) -> dict[str, bool]:
    recs = read_jsonl(RAW / f"test2_mmlu_{name}.jsonl")
    out = {}
    for r in recs:
        gold = LETTERS[r["gold_index"]]
        out[r["id"]] = (r.get("pred_letter") == gold)
    return out


def wilson_ci(k: int, n: int, z: float = 1.959963984540054) -> tuple[float, float]:
    p = k / n
    denom = 1.0 + z * z / n
    center = (p + z * z / (2 * n)) / denom
    half = z * math.sqrt((p * (1 - p) + z * z / (4 * n)) / n) / denom
    return (center - half, center + half)


def mcnemar_exact_p(b: int, c: int) -> float:
    n = b + c
    if n == 0:
        return 1.0
    k = min(b, c)
    # Exact two-sided binomial p-value with p=0.5
    tail = sum(math.comb(n, i) for i in range(k + 1)) / (2 ** n)
    return min(1.0, 2.0 * tail)


def mcnemar_chi2_cc(b: int, c: int) -> float:
    n = b + c
    if n == 0:
        return 0.0
    diff = max(0.0, abs(b - c) - 1.0)
    return (diff * diff) / n


def main():
    maps = {m: load_correct_map(m) for m in MODELS_500}
    maps["qwen35_9b_think"] = load_correct_map("qwen35_9b_think")

    ci_rows = []
    for name in MODELS_500 + ["qwen35_9b_think"]:
        mp = maps[name]
        n = len(mp)
        k = sum(mp.values())
        acc = k / n
        lo, hi = wilson_ci(k, n)
        ci_rows.append({
            "model": name,
            "n": n,
            "dogru": k,
            "dogruluk": round(acc, 4),
            "wilson_95_alt": round(lo, 4),
            "wilson_95_ust": round(hi, 4),
            "yari_genislik_puan": round((hi - lo) * 50.0, 2),
        })

    with open(RESULTS / "test2_mmlu_ci.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=list(ci_rows[0]))
        w.writeheader()
        w.writerows(ci_rows)

    mc_rows = []
    # 500 soruluk tum ciftler
    common_500 = sorted(set.intersection(*(set(maps[m]) for m in MODELS_500)))
    assert len(common_500) == 500, f"Beklenen 500 ortak soru, bulunan {len(common_500)}"
    for m1, m2 in combinations(MODELS_500, 2):
        a = sum(1 for i in common_500 if maps[m1][i] and maps[m2][i])
        b = sum(1 for i in common_500 if maps[m1][i] and not maps[m2][i])
        c = sum(1 for i in common_500 if not maps[m1][i] and maps[m2][i])
        d = sum(1 for i in common_500 if not maps[m1][i] and not maps[m2][i])
        p_exact = mcnemar_exact_p(b, c)
        chi2 = mcnemar_chi2_cc(b, c)
        mc_rows.append({
            "kapsam": "500_soru",
            "model_a": m1,
            "model_b": m2,
            "n": len(common_500),
            "fark_puan": round((b - c) / len(common_500) * 100.0, 2),
            "her_ikisi_dogru": a,
            "sadece_a_dogru": b,
            "sadece_b_dogru": c,
            "her_ikisi_yanlis": d,
            "chi2_cc": round(chi2, 4),
            "p_exact_two_sided": round(p_exact, 6),
            "anlamli_005": p_exact < 0.05,
        })

    # Ilk 100 soruda qwen35_9b_think eslestirilmis karsilastirmalar
    common_100 = sorted(maps["qwen35_9b_think"])
    for other in ["qwen35_9b", "gemma4_12b", "gemma4_e4b"]:
        m1, m2 = "qwen35_9b_think", other
        a = sum(1 for i in common_100 if maps[m1][i] and maps[m2][i])
        b = sum(1 for i in common_100 if maps[m1][i] and not maps[m2][i])
        c = sum(1 for i in common_100 if not maps[m1][i] and maps[m2][i])
        d = sum(1 for i in common_100 if not maps[m1][i] and not maps[m2][i])
        p_exact = mcnemar_exact_p(b, c)
        chi2 = mcnemar_chi2_cc(b, c)
        mc_rows.append({
            "kapsam": "ilk_100_soru",
            "model_a": m1,
            "model_b": m2,
            "n": len(common_100),
            "fark_puan": round((b - c) / len(common_100) * 100.0, 2),
            "her_ikisi_dogru": a,
            "sadece_a_dogru": b,
            "sadece_b_dogru": c,
            "her_ikisi_yanlis": d,
            "chi2_cc": round(chi2, 4),
            "p_exact_two_sided": round(p_exact, 6),
            "anlamli_005": p_exact < 0.05,
        })

    with open(RESULTS / "test2_mmlu_mcnemar.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=list(mc_rows[0]))
        w.writeheader()
        w.writerows(mc_rows)

    print("=== %95 Wilson Guven Araliklari ===")
    print(json.dumps(ci_rows, ensure_ascii=False, indent=2))
    print("\n=== Eslestirilmis McNemar Testleri ===")
    print(json.dumps(mc_rows, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
