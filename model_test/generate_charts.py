"""Tez ve sunum icin CSV sonuclarindan yuksek cozunurluklu (300 DPI) Turkce grafikler uretir.

Cikti dizini: model_test/results/charts/
Kullanim: python model_test/generate_charts.py
"""
from __future__ import annotations

import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

RESULTS_DIR = Path(__file__).resolve().parent / "results"
CHARTS_DIR = RESULTS_DIR / "charts"
CHARTS_DIR.mkdir(parents=True, exist_ok=True)

# Tutarli akademik renk paleti (renk korlugu dostu)
C_NAVY = "#1E3A5F"
C_BLUE = "#2563EB"
C_TEAL = "#0D9488"
C_GREEN = "#16A34A"
C_AMBER = "#D97706"
C_RED = "#DC2626"
C_SLATE = "#64748B"
C_LIGHT = "#E2E8F0"
C_BG = "#FFFFFF"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 10,
    "axes.titlesize": 12,
    "axes.titleweight": "bold",
    "axes.labelsize": 10.5,
    "axes.edgecolor": "#CBD5E1",
    "axes.linewidth": 0.9,
    "axes.facecolor": C_BG,
    "figure.facecolor": C_BG,
    "grid.color": "#E2E8F0",
    "grid.linestyle": "--",
    "grid.linewidth": 0.7,
    "xtick.color": "#334155",
    "ytick.color": "#334155",
})


def load_csv(name: str) -> list[dict[str, str]]:
    with (RESULTS_DIR / name).open("r", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def save_fig(fig: plt.Figure, filename: str) -> Path:
    out = CHARTS_DIR / filename
    fig.savefig(out, dpi=300, bbox_inches="tight", facecolor=C_BG)
    plt.close(fig)
    print(f"Kaydedildi: {out.name}", flush=True)
    return out


def chart_01_speed_and_gpu() -> None:
    """Test 1: 6 aday modelin isinmis uretim hizi (tok/s) ve GPU yerlesim orani."""
    r1 = load_csv("test1_speed.csv")
    r2 = load_csv("test_new_speed.csv")

    by_model: dict[str, list[dict[str, str]]] = {}
    for row in r1 + r2:
        if row.get("num_ctx") == "8192" and row.get("run") in ("1", "2"):
            by_model.setdefault(row["model"], []).append(row)

    order = [
        ("nemotron_e4b", "Nemotron 3.5 Bolt E4B"),
        ("qwen35_4b", "Qwen 3.5 4B"),
        ("gemma4_e4b", "Gemma 4 E4B (Seçilen)"),
        ("qwen35_9b", "Qwen 3.5 9B"),
        ("turkish_gemma9b", "Turkish-Gemma 9B"),
        ("gemma4_12b", "Gemma 4 12B (QAT)"),
    ]

    labels, speeds, gpu_pcts, colors = [], [], [], []
    for key, label in order:
        rows = by_model[key]
        avg_tps = float(np.mean([float(x["gen_tps"]) for x in rows]))
        gpct = float(rows[0]["gpu_pct"])
        labels.append(label)
        speeds.append(avg_tps)
        gpu_pcts.append(gpct)
        if key == "gemma4_e4b":
            colors.append(C_TEAL)
        elif gpct < 100.0:
            colors.append(C_AMBER)
        else:
            colors.append(C_BLUE)

    y = np.arange(len(labels))
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.8), gridspec_kw={"width_ratios": [1.55, 1.0]})

    bars1 = ax1.barh(y, speeds, color=colors, height=0.58, edgecolor="none")
    ax1.set_yticks(y)
    ax1.set_yticklabels(labels)
    ax1.invert_yaxis()
    ax1.set_xlabel("Isınmış Üretim Hızı (token/sn, num_ctx=8192)")
    ax1.set_title("A) Isınmış Üretim Hızı (6 Aday Model)")
    ax1.set_xlim(0, max(speeds) * 1.18)
    ax1.grid(axis="x", zorder=0)
    ax1.set_axisbelow(True)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    for bar, val in zip(bars1, speeds):
        ax1.text(val + 1.5, bar.get_y() + bar.get_height() / 2, f"{val:.1f} tok/s",
                 va="center", ha="left", fontsize=9.5, fontweight="bold", color="#1E293B")

    bars2 = ax2.barh(y, gpu_pcts, color=[C_GREEN if g == 100 else C_RED for g in gpu_pcts], height=0.58)
    ax2.set_yticks(y)
    ax2.set_yticklabels([""] * len(labels))
    ax2.invert_yaxis()
    ax2.set_xlabel("GPU Bellek Yerleşimi (%)")
    ax2.set_title("B) 8 GB VRAM Yerleşimi")
    ax2.set_xlim(0, 152)
    ax2.axvline(100, color=C_SLATE, linestyle=":", linewidth=1.0)
    ax2.grid(axis="x", zorder=0)
    ax2.set_axisbelow(True)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)
    for bar, g in zip(bars2, gpu_pcts):
        tag = "%100 GPU" if g == 100 else f"%{g:.1f} (RAM taşması)"
        ax2.text(g + 2.0, bar.get_y() + bar.get_height() / 2, tag,
                 va="center", ha="left", fontsize=9, fontweight="bold", color="#1E293B")

    fig.suptitle("Test 1: RTX 4060 (8 GB VRAM) Üzerinde Aday Modellerin Hız ve GPU Yerleşimi",
                 fontsize=13, fontweight="bold", color=C_NAVY, y=1.02)
    fig.text(0.01, -0.04,
             "Not: Değerler num_ctx=8192 altında ısınmış 2 koşunun (run 1–2) ortalamasıdır. "
             "Nemotron soğuk yüklemede 51,2 sn ve nvidia-smi gerçek VRAM'de 7,2 GB tüketmektedir.",
             fontsize=8.5, color=C_SLATE)
    fig.tight_layout()
    save_fig(fig, "01_hiz_ve_vram.png")


def chart_02_mmlu_ci() -> None:
    """Test 2: Turkce MMLU-v2 (500 soru) dogruluk + %95 Wilson guven araliklari."""
    rows = [r for r in load_csv("test2_mmlu_ci.csv") if r["n"] == "500"]
    name_map = {
        "gemma4_12b": "Gemma 4 12B\n(RAM taşmalı)",
        "qwen35_9b": "Qwen 3.5 9B\n(think=False)",
        "gemma4_e4b": "Gemma 4 E4B\n(Seçilen)",
        "nemotron_e4b": "Nemotron 3.5\nBolt E4B",
    }
    color_map = {
        "gemma4_12b": C_AMBER,
        "qwen35_9b": C_BLUE,
        "gemma4_e4b": C_TEAL,
        "nemotron_e4b": C_SLATE,
    }

    labels = [name_map[r["model"]] for r in rows]
    acc = [float(r["dogruluk"]) * 100 for r in rows]
    lo = [(float(r["dogruluk"]) - float(r["wilson_95_alt"])) * 100 for r in rows]
    hi = [(float(r["wilson_95_ust"]) - float(r["dogruluk"])) * 100 for r in rows]
    cols = [color_map[r["model"]] for r in rows]

    x = np.arange(len(labels))
    fig, ax = plt.subplots(figsize=(9.2, 5.0))
    bars = ax.bar(x, acc, width=0.52, color=cols, zorder=3)
    ax.errorbar(x, acc, yerr=[lo, hi], fmt="none", ecolor="#0F172A", elinewidth=1.6, capsize=6, zorder=4)

    for idx, (bar, val, r) in enumerate(zip(bars, acc, rows)):
        ax.text(bar.get_x() + bar.get_width() / 2, val + hi[idx] + 1.3,
                f"%{val:.1f}\n({r['dogru']}/500)",
                ha="center", va="bottom", fontsize=9.5, fontweight="bold", color="#0F172A")

    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=10)
    ax.set_ylabel("Doğruluk Oranı (%)")
    ax.set_ylim(42, 78)
    ax.set_title("Test 2: Türkçe MMLU-v2 (500 Soru) Doğruluk ve %95 Wilson Güven Aralıkları", color=C_NAVY, pad=12)
    ax.grid(axis="y", zorder=0)
    ax.set_axisbelow(True)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    # Anlamlilik kutusu (McNemar p-degerleri)
    note = (
        "Eşleştirilmiş Kesin McNemar Testi (N=500):\n"
        "• Gemma 4 12B > Gemma 4 E4B: +7,6 puan (p = 0,0006, anlamlı)\n"
        "• Qwen 3.5 9B vs Gemma 4 E4B: +2,6 puan (p = 0,255, anlamsız)\n"
        "• Gemma 4 E4B vs Nemotron E4B: +2,2 puan (p = 0,177, anlamsız)\n"
        "• İlk 100 soruda Qwen 9B think=True: %69,0 vs %58,0 (p = 0,061)"
    )
    ax.text(0.98, 0.96, note, transform=ax.transAxes, fontsize=8.6, va="top", ha="right",
            bbox=dict(boxstyle="round,pad=0.55", facecolor="#F8FAFC", edgecolor="#CBD5E1"))

    fig.tight_layout()
    save_fig(fig, "02_turkish_mmlu_ci.png")


def chart_03_test3b_extract() -> None:
    """Test 3b: 15 vakada Turkce gereksinim cikarma Precision, Recall ve F1."""
    rows = load_csv("test3b_extract_summary.csv")
    order = ["gemma4_12b", "nemotron_e4b", "gemma4_e4b", "qwen35_9b"]
    by_m = {r["model"]: r for r in rows}
    labels_map = {
        "gemma4_12b": "Gemma 4 12B\n(345 sn)",
        "nemotron_e4b": "Nemotron E4B\n(53 sn)",
        "gemma4_e4b": "Gemma 4 E4B\n(130 sn, Seçilen)",
        "qwen35_9b": "Qwen 3.5 9B\n(155 sn)",
    }

    labels = [labels_map[m] for m in order]
    prec = [float(by_m[m]["precision"]) * 100 for m in order]
    rec = [float(by_m[m]["recall_kesin"]) * 100 for m in order]
    f1 = [float(by_m[m]["f1"]) * 100 for m in order]

    x = np.arange(len(labels))
    w = 0.25
    fig, ax = plt.subplots(figsize=(9.8, 4.9))
    b1 = ax.bar(x - w, prec, width=w, label="Kesinlik (Precision)", color=C_BLUE, zorder=3)
    b2 = ax.bar(x, rec, width=w, label="Duyarlılık (Kesin Recall)", color=C_TEAL, zorder=3)
    b3 = ax.bar(x + w, f1, width=w, label="F1 Skoru", color=C_NAVY, zorder=3)

    for bars in (b1, b2, b3):
        for bar in bars:
            v = bar.get_height()
            ax.text(bar.get_x() + bar.get_width() / 2, v + 0.8, f"%{v:.1f}",
                    ha="center", va="bottom", fontsize=8.5, fontweight="bold", color="#1E293B")

    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=9.8)
    ax.set_ylabel("Skor (%)")
    ax.set_ylim(68, 106)
    ax.set_title("Test 3b: Türkçe Bilgi Çıkarma Performansı (15 Vaka, 6 Kategori, Şemalı JSON)", color=C_NAVY, pad=12)
    ax.legend(loc="upper right", frameon=True, facecolor="#F8FAFC", edgecolor="#CBD5E1")
    ax.grid(axis="y", zorder=0)
    ax.set_axisbelow(True)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    fig.text(0.01, -0.03,
             "Not: Tüm modeller şemalı çağrıda %100 geçerli JSON üretti. "
             "Parantez içindeki süreler 15 vakanın toplam şemalı çıkarım süresidir.",
             fontsize=8.5, color=C_SLATE)
    fig.tight_layout()
    save_fig(fig, "03_test3b_bilgi_cikarma.png")


def chart_04_test5_swap_vram() -> None:
    """Test 5: Gercek model gecisi (swap) suresi kirilimi ve gercek nvidia-smi VRAM."""
    rows = load_csv("test5_swap_summary.csv")
    m01_b = next(r for r in rows if r["scenario_id"] == "M01" and r["adim"] == "plan_b_gemma4_0swap")
    m01_h = next(r for r in rows if r["scenario_id"] == "M01" and r["adim"] == "hibrit_nemotron_real_swap")
    m02_b = next(r for r in rows if r["scenario_id"] == "M02" and r["adim"] == "plan_b_gemma4_0swap")
    m02_h = next(r for r in rows if r["scenario_id"] == "M02" and r["adim"] == "hibrit_nemotron_real_swap")

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.4, 4.8), gridspec_kw={"width_ratios": [1.35, 1.0]})

    # Sol panel: Rapor suresi kirilimi (Yukleme/Swap + Uretim)
    cats = ["M01 Tek Model\n(Gemma 4 E4B)", "M01 Hibrit\n(→ Nemotron)", "M02 Tek Model\n(Gemma 4 E4B)", "M02 Hibrit\n(→ Nemotron)"]
    recs = [m01_b, m01_h, m02_b, m02_h]
    load_s = [float(r["load_s"]) for r in recs]
    warm_s = [float(r["warm_wall_s"]) for r in recs]
    tot_s = [float(r["total_wall_s"]) for r in recs]

    x = np.arange(len(cats))
    ax1.bar(x, load_s, width=0.52, label="Model Geçiş / Yükleme (sn)", color=C_RED, zorder=3)
    ax1.bar(x, warm_s, width=0.52, bottom=load_s, label="Rapor Üretimi (sn)", color=C_TEAL, zorder=3)

    for i, (ld, wm, tot) in enumerate(zip(load_s, warm_s, tot_s)):
        ax1.text(i, tot + 0.8, f"{tot:.1f} sn", ha="center", va="bottom", fontsize=9.5, fontweight="bold", color="#0F172A")
        if ld > 3:
            ax1.text(i, ld / 2, f"Swap\n{ld:.1f} sn", ha="center", va="center", fontsize=8.3, color="white", fontweight="bold")
        ax1.text(i, ld + wm / 2, f"{wm:.1f} sn", ha="center", va="center", fontsize=8.5, color="white", fontweight="bold")

    ax1.set_xticks(x)
    ax1.set_xticklabels(cats, fontsize=9.2)
    ax1.set_ylabel("Toplam Rapor Süresi (sn)")
    ax1.set_ylim(0, 38)
    ax1.set_title("A) 15 Turluk Görüşme Sonrası Rapor Süresi")
    ax1.legend(loc="upper right", fontsize=8.8, frameon=True, facecolor="#F8FAFC")
    ax1.grid(axis="y", zorder=0)
    ax1.set_axisbelow(True)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)

    # Sag panel: Gercek nvidia-smi VRAM tuketimi vs 8 GB sinir
    v_labels = ["Gemma 4 E4B\n(Sohbet/Rapor)", "Nemotron E4B\n(Swap Sonrası)", "İkisi Birlikte\n(Teorik Toplam)"]
    gemma_v = float(np.mean([float(m01_b["vram_used_gb"]), float(m02_b["vram_used_gb"])]))
    nemo_v = float(np.mean([float(m01_h["vram_used_gb"]), float(m02_h["vram_used_gb"])]))
    v_vals = [gemma_v, nemo_v, gemma_v + nemo_v]
    v_cols = [C_TEAL, C_AMBER, C_RED]

    xv = np.arange(len(v_labels))
    vb = ax2.bar(xv, v_vals, width=0.52, color=v_cols, zorder=3)
    ax2.axhline(8.0, color=C_RED, linestyle="--", linewidth=1.6, label="RTX 4060 Sınırı (8,0 GB)", zorder=4)
    for bar, val in zip(vb, v_vals):
        ax2.text(bar.get_x() + bar.get_width() / 2, val / 2, f"{val:.2f} GB",
                 ha="center", va="center", fontsize=10, fontweight="bold", color="white")

    ax2.set_xticks(xv)
    ax2.set_xticklabels(v_labels, fontsize=9.2)
    ax2.set_ylabel("Gerçek GPU Belleği — nvidia-smi (GB)")
    ax2.set_ylim(0, 14.5)
    ax2.set_title("B) Gerçek VRAM Tüketimi (8 GB Sınırı)")
    ax2.legend(loc="upper left", fontsize=8.8, frameon=True, facecolor="#F8FAFC")
    ax2.grid(axis="y", zorder=0)
    ax2.set_axisbelow(True)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)

    fig.suptitle("Test 5: Gerçek Model Geçişi (Swap) ve 8 GB VRAM Fiziksel Sınır Analizi",
                 fontsize=13, fontweight="bold", color=C_NAVY, y=1.02)
    fig.text(0.01, -0.04,
             "Not: nvidia-smi ölçümleri ~0,9 GB sistem/masaüstü taban kullanımını içerir (model ek yükü ~4,2 GB / ~6,3 GB). "
             "İki model birlikte ~12,2 GB toplam VRAM gerektirdiğinden 8 GB kartta eşzamanlı tutulamaz; hibrit dönüşte ek 8,8 sn ters swap gerekir.",
             fontsize=8.3, color=C_SLATE)
    fig.tight_layout()
    save_fig(fig, "04_test5_gercek_swap_vram.png")


def chart_05_heldout_ablation_overall() -> None:
    """Test 6: Muhurlu Held-Out (6 sektor) 2x2 faktoriyel ablasyon (Wilson %95 GA + Precision + Hatalar)."""
    rows = load_csv("heldout_2x2_summary.csv")
    by_arm = {r["arm"]: r for r in rows}
    arm_order = [
        ("baseline_nothink", "Baseline\n(think=False)", C_SLATE),
        ("baseline_think", "Baseline\n(think=True)", C_AMBER),
        ("verified_fast", "4 Katman\n(verified_fast)", C_BLUE),
        ("verified_deep", "4 Katman\n(verified_deep)", C_TEAL),
    ]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.6, 5.4), gridspec_kw={"width_ratios": [1.35, 1.0]})

    # Sol panel: 2x2 Acik Recall, Gizli Recall (Wilson %95 GA) ve Gizli Altin Precision
    metrics = [
        ("Açık Recall\n(N=125)", "acik_recall", "acik_ci95_alt", "acik_ci95_ust"),
        ("Gizli Recall\n(N=36, 9-sınıf)", "gizli_recall", "gizli_ci95_alt", "gizli_ci95_ust"),
        ("Gizli Altın\nHassasiyeti (Prec.)", "gizli_altin_precision", "gizli_prec_ci95_alt", "gizli_prec_ci95_ust"),
    ]
    x = np.arange(len(metrics))
    w = 0.19
    offsets = [-1.5 * w, -0.5 * w, 0.5 * w, 1.5 * w]

    for (arm_key, arm_lbl, col), off in zip(arm_order, offsets):
        r = by_arm[arm_key]
        vals = [float(r[m[1]]) * 100 for m in metrics]
        lo = [(float(r[m[1]]) - float(r[m[2]])) * 100 for m in metrics]
        hi = [(float(r[m[3]]) - float(r[m[1]])) * 100 for m in metrics]
        bars = ax1.bar(x + off, vals, width=w, label=arm_lbl.replace("\n", " "), color=col, zorder=3)
        ax1.errorbar(x + off, vals, yerr=[lo, hi], fmt="none", ecolor="#0F172A", elinewidth=1.1, capsize=3, zorder=4)
        for idx, (bar, v) in enumerate(zip(bars, vals)):
            ax1.text(bar.get_x() + bar.get_width() / 2, v + hi[idx] + 1.6, f"%{v:.0f}",
                     ha="center", va="bottom", fontsize=7.8, fontweight="bold", color="#0F172A")

    ax1.set_xticks(x)
    ax1.set_xticklabels([m[0] for m in metrics], fontsize=9.5)
    ax1.set_ylabel("Oran (%) — %95 Wilson Güven Aralığı")
    ax1.set_ylim(0, 122)
    ax1.set_title("A) 2×2 Faktöriyel Kapsama ve Hassasiyet Ayrıştırması")
    ax1.legend(loc="upper center", ncol=2, fontsize=8.2, frameon=True, facecolor="#F8FAFC")
    ax1.grid(axis="y", zorder=0)
    ax1.set_axisbelow(True)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)

    # Sag panel: 4 kolda bicim, aktor ve sadakat hatalari (adet — 'Bir Sistem olarak' ve 'Rol Kaymasi' AYRI!)
    e_labels = ["\"Bir Sistem\nolarak\"", "Rol\nKayması", "Kalan\nTotoloji", "Ciddi\nÇarpıtma", "Eski Kural\nSızıntısı"]
    e_keys = ["bir_sistem_olarak", "rol_kaymasi", "kalan_totoloji", "ciddi_carpitma", "eski_kural_sizintisi"]
    xe = np.arange(len(e_labels))

    for (arm_key, arm_lbl, col), off in zip(arm_order, offsets):
        r = by_arm[arm_key]
        vals = [int(r[k]) for k in e_keys]
        bars = ax2.bar(xe + off, vals, width=w, label=arm_lbl.replace("\n", " "), color=col, zorder=3)
        for bar, v in zip(bars, vals):
            ax2.text(bar.get_x() + bar.get_width() / 2, v + 0.25, str(v),
                     ha="center", va="bottom", fontsize=7.6, fontweight="bold", color="#1E293B")

    ax2.set_xticks(xe)
    ax2.set_xticklabels(e_labels, fontsize=8.4)
    ax2.set_ylabel("Toplam Hata Sayısı (6 Sektör)")
    ax2.set_ylim(0, 13.5)
    ax2.set_title("B) Biçim, Aktör ve Sadakat Hataları (Ayrıştırılmış)")
    ax2.legend(loc="upper right", fontsize=7.8, frameon=True, facecolor="#F8FAFC")
    ax2.grid(axis="y", zorder=0)
    ax2.set_axisbelow(True)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)

    vf_row = by_arm["verified_fast"]
    vd_row = by_arm["verified_deep"]
    bn_row = by_arm["baseline_nothink"]
    bt_row = by_arm["baseline_think"]
    fig.suptitle("Test 6: Mühürlü Held-Out (H01–H06) 2×2 Faktöriyel Ablasyon (thinking × 4 Katman) — Gemma 4 E4B",
                 fontsize=12.4, fontweight="bold", color=C_NAVY, y=1.01)
    fig.text(0.01, -0.06,
             "Not: ae36e95 (SHA-256 83e39cc23eb6) çıktıları yalnızca LLM tarafından puanlanmıştır (insan κ=0,846 önceki sürümlere eb74/a82e/ff7c aittir); held-out 3. kez kullanılmıştır.\n"
             f"Kanıt doğrulama 4 katmanlı mimari özelliktir (fast: {vf_row['kanit_dogrulanan_story']}/{vf_row['toplam_story']}, "
             f"deep: {vd_row['kanit_dogrulanan_story']}/{vd_row['toplam_story']}; eşik 0,50). "
             f"Ort. süre: base_nothink {float(bn_row['ort_sure_s']):.1f}s, base_think {float(bt_row['ort_sure_s']):.1f}s, "
             f"fast {float(vf_row['ort_sure_s']):.1f}s, deep {float(vd_row['ort_sure_s']):.1f}s.",
             fontsize=7.8, color=C_SLATE)
    fig.tight_layout()
    save_fig(fig, "05_heldout_ablasyon_genel.png")


def chart_06_heldout_by_sector() -> None:
    """Test 6: H01-H06 sektor bazli acik ve gizli gereksinim yakalama (final dondurulmus ae36e95)."""
    rows = load_csv("heldout_2x2_eval_details.csv")
    sectors = [
        ("H01", "H01\nÖzel Kreş"),
        ("H02", "H02\nHalı Yıkama"),
        ("H03", "H03\nSürücü Kursu"),
        ("H04", "H04\nNakliyat/Depo"),
        ("H05", "H05\nOptik (2 Şube)"),
        ("H06", "H06\nMatbaa"),
    ]
    lookup = {(r["id"], r["arm"]): r for r in rows}

    labels = [s[1] for s in sectors]
    b_acik = [float(lookup[(s[0], "baseline_nothink")]["acik_recall"]) * 100 for s in sectors]
    vf_acik = [float(lookup[(s[0], "verified_fast")]["acik_recall"]) * 100 for s in sectors]
    vd_acik = [float(lookup[(s[0], "verified_deep")]["acik_recall"]) * 100 for s in sectors]

    b_giz = [float(lookup[(s[0], "baseline_nothink")]["gizli_recall"]) * 100 for s in sectors]
    vf_giz = [float(lookup[(s[0], "verified_fast")]["gizli_recall"]) * 100 for s in sectors]
    vd_giz = [float(lookup[(s[0], "verified_deep")]["gizli_recall"]) * 100 for s in sectors]

    x = np.arange(len(labels))
    w = 0.26
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(11.0, 7.3), sharex=True)

    # Ust panel: Acik gereksinim recall
    b1 = ax1.bar(x - w, b_acik, width=w, label="Baseline (think=False)", color=C_SLATE, zorder=3)
    f1 = ax1.bar(x, vf_acik, width=w, label="4 Katman Hızlı (verified_fast)", color=C_BLUE, zorder=3)
    d1 = ax1.bar(x + w, vd_acik, width=w, label="4 Katman Derin (verified_deep)", color=C_NAVY, zorder=3)
    for bars, col in ((b1, "#334155"), (f1, C_BLUE), (d1, C_NAVY)):
        for bar in bars:
            v = bar.get_height()
            ax1.text(bar.get_x() + bar.get_width() / 2, v + 1.0, f"%{v:.0f}", ha="center", va="bottom", fontsize=8.0, color=col, fontweight="bold")
    ax1.set_ylabel("Açık Yakalama (%)")
    ax1.set_ylim(55, 118)
    ax1.set_title("A) Sektör Bazlı Açık Gereksinim Yakalama Oranı (H01–H06)")
    ax1.legend(loc="upper left", ncol=3, fontsize=8.6, frameon=True, facecolor="#F8FAFC")
    ax1.grid(axis="y", zorder=0)
    ax1.set_axisbelow(True)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)

    # Alt panel: Gizli gereksinim recall
    b2 = ax2.bar(x - w, b_giz, width=w, label="Baseline (think=False)", color=C_SLATE, zorder=3)
    f2 = ax2.bar(x, vf_giz, width=w, label="4 Katman Hızlı (verified_fast)", color=C_BLUE, zorder=3)
    d2 = ax2.bar(x + w, vd_giz, width=w, label="4 Katman Derin (verified_deep)", color=C_TEAL, zorder=3)
    for bars, col in ((b2, "#334155"), (f2, C_BLUE), (d2, C_NAVY)):
        for bar in bars:
            v = bar.get_height()
            ax2.text(bar.get_x() + bar.get_width() / 2, v + 1.6, f"%{v:.0f}", ha="center", va="bottom", fontsize=8.0, color=col, fontweight="bold")
    ax2.set_xticks(x)
    ax2.set_xticklabels(labels, fontsize=9.8)
    ax2.set_ylabel("Gizli Yakalama (%)")
    ax2.set_ylim(0, 126)
    ax2.set_title("B) Sektör Bazlı Gizli Gereksinim Yakalama Oranı (Her Sektörde 6 Altın Gizli Gereksinim)")
    ax2.legend(loc="upper left", ncol=3, fontsize=8.6, frameon=True, facecolor="#F8FAFC")
    ax2.grid(axis="y", zorder=0)
    ax2.set_axisbelow(True)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)

    fig.suptitle("Mühürlü Held-Out (ae36e95): 6 Farklı Sektörde Baseline vs 4 Katmanlı Boru Hattı",
                 fontsize=13, fontweight="bold", color=C_NAVY, y=0.99)
    fig.tight_layout()
    save_fig(fig, "06_heldout_sektor_bazli.png")


def main() -> None:
    chart_01_speed_and_gpu()
    chart_02_mmlu_ci()
    chart_03_test3b_extract()
    chart_04_test5_swap_vram()
    chart_05_heldout_ablation_overall()
    chart_06_heldout_by_sector()
    print(f"\nTum 6 grafik hazir: {CHARTS_DIR}", flush=True)


if __name__ == "__main__":
    main()
