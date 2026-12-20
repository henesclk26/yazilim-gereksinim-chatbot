"""Faz 2: Muhurlu 6 Yeni Sektor (H01-H06) Uzerinde Tek Seferlik Ablasyon Olcumu.
Karsilastirilan iki kol (ayni model: gemma4:e4b-it-qat, num_ctx=8192, seed=42, temp=0.0):
  1. baseline_gemma4_nothink : Duz gemma4_e4b think=False + statik JSON (4 katman YOK)
  2. verified_pipeline_4layer: Dondurulmus 4 katmanli motor (think=True + dinamik enum + kanit + kapsama + kural tetikleyici)

Calistirmadan once SHA-256 muhur butunlugunu (SEAL_MANIFEST.json) zorunlu dogrular.
Ciktilar:
  - raw/heldout_ablation.jsonl
  - results/heldout_ablation_auto.csv
  - results/heldout_ablation_outputs/{H01..H06}_{baseline,pipeline}.md
"""
from __future__ import annotations

import csv
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from app.core.models import Checklist
from app.core.ollama_client import OllamaClient
from app.core.report_pipeline import ReportPipeline
from app.core.text_utils import is_tautology, tr_ascii_fold

MODEL_TEST = ROOT / "model_test"
HELDOUT = MODEL_TEST / "testset_heldout"
MANIFEST = HELDOUT / "SEAL_MANIFEST.json"
RAWFILE = MODEL_TEST / "raw" / "heldout_ablation.jsonl"
RESULTS = MODEL_TEST / "results"
OUTDIR = RESULTS / "heldout_ablation_outputs"
OUTDIR.mkdir(parents=True, exist_ok=True)


def sha256_file(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def verify_seal() -> dict:
    if not MANIFEST.exists():
        sys.exit("HATA: SEAL_MANIFEST.json bulunamadi.")
    saved = json.loads(MANIFEST.read_text(encoding="utf-8"))
    for fname, info in saved["files"].items():
        fp = HELDOUT / fname
        if not fp.exists() or sha256_file(fp) != info["sha256"]:
            sys.exit(f"HATA: Muhurlu dosya degismis veya eksik: {fname}")
    print("SHA-256 muhur dogrulandi (6 dosya degistirilmemis).", flush=True)
    return saved


def read_jsonl(p: Path) -> list[dict]:
    if not p.exists():
        return []
    return [json.loads(ln) for ln in p.read_text(encoding="utf-8").splitlines() if ln.strip()]


def append_jsonl(p: Path, obj: dict) -> None:
    with open(p, "a", encoding="utf-8") as f:
        f.write(json.dumps(obj, ensure_ascii=False) + "\n")


def auto_metrics(doc: dict, res) -> dict:
    stories_text = "\n".join(s.cumle + " " + " ".join(s.kabul_kriterleri) for s in res.user_stories)
    stories_fold = tr_ascii_fold(stories_text)
    full_md = res.markdown

    strict = re.findall(r"Bir\s+.+?\s+olarak\s*,\s*.+?\s+için\s+.+?\s+istiyorum\.?", full_md, flags=re.I)
    n_st = len(res.user_stories)
    bir_sistem = len(re.findall(r"bir\s+sistem\s+olarak", full_md, flags=re.I))
    taut_rem = sum(1 for s in res.user_stories if is_tautology(s.amac, s.ozellik)[0])

    # Tuzak kontrolleri: eski gecersiz deger story/AC metninde kalmis mi?
    stale_hits = [x for x in doc["tuzaklar"]["eski_gecersiz"] if tr_ascii_fold(x) in stories_fold]

    t = res.telemetry
    return {
        "n_stories": n_st,
        "n_hidden": len(res.gizli_gereksinimler),
        "strict_template_rate": round(len(strict) / n_st, 4) if n_st else 0.0,
        "bir_sistem_olarak": bir_sistem,
        "tautology_remaining": taut_rem,
        "tautology_fixes": t.tautology_fixes,
        "stale_rule_hits": "; ".join(stale_hits),
        "stale_rule_clean": len(stale_hits) == 0,
        "coverage_calls": t.coverage_calls,
        "coverage_added": t.coverage_added_stories,
        "initial_missing_n": len(t.initial_missing_items),
        "remaining_missing_n": len(t.remaining_missing_items),
        "verified_stories": t.verified_story_count,
        "unverified_stories": t.unverified_story_count,
        "fired_triggers_n": len(t.fired_hidden_triggers),
        "total_wall_s": t.total_wall_s,
        "initial_wall_s": t.initial_wall_s,
        "load_s": t.load_s,
        "eval_tokens_total": t.eval_tokens_total,
    }


def run():
    verify_seal()
    client = OllamaClient()
    if not client.is_alive():
        sys.exit("Ollama sunucusu (localhost:11434) calismiyor.")

    pipeline_sha = sha256_file(ROOT / "app" / "core" / "report_pipeline.py")
    pipe = ReportPipeline(client, max_coverage_calls=2)
    done = {(r["id"], r["arm"]) for r in read_jsonl(RAWFILE)}

    # Adil sure olcumu icin gemma4_e4b'yi 1 kez isit (sohbet sonrasi zaten VRAM'de yuklu senaryosu)
    print("Model isitiliyor (gemma4:e4b-it-qat)...", flush=True)
    client.chat([{"role": "user", "content": "Merhaba, sadece 'hazir' yaz."}], think=False, num_predict=10)

    files = sorted(HELDOUT.glob("heldout_*.json"))
    for fp in files:
        doc = json.loads(fp.read_text(encoding="utf-8"))
        hid = doc["id"]
        sektor = doc["sektor"]
        turns = doc["turlar"]
        kl = Checklist.from_dict(doc["kontrol_listesi"])

        # Kol 1: Baseline (think=False, duz statik JSON)
        if (hid, "baseline") not in done:
            print(f"\n=== [{hid}] BASELINE ({sektor}) ===", flush=True)
            res_b = pipe.generate_baseline_report(sektor, turns)
            m_b = auto_metrics(doc, res_b)
            rec_b = {
                "id": hid,
                "arm": "baseline",
                "sektor": sektor,
                "pipeline_sha256": pipeline_sha,
                **m_b,
                "report": res_b.to_dict(),
            }
            append_jsonl(RAWFILE, rec_b)
            print(json.dumps({"id": hid, "arm": "baseline", **m_b}, ensure_ascii=False), flush=True)

        # Kol 2: 4 Katmanli Dogrulamali Motor (think=True + 4 katman)
        if (hid, "pipeline") not in done:
            print(f"\n=== [{hid}] VERIFIED PIPELINE ({sektor}) ===", flush=True)
            res_p = pipe.generate_verified_report(sektor, turns, kl, think=True)
            m_p = auto_metrics(doc, res_p)
            rec_p = {
                "id": hid,
                "arm": "pipeline",
                "sektor": sektor,
                "pipeline_sha256": pipeline_sha,
                **m_p,
                "report": res_p.to_dict(),
            }
            append_jsonl(RAWFILE, rec_p)
            print(json.dumps({"id": hid, "arm": "pipeline", **m_p}, ensure_ascii=False), flush=True)

    client.unload()
    export()


def export():
    recs = read_jsonl(RAWFILE)
    if not recs:
        sys.exit("raw/heldout_ablation.jsonl bos veya yok.")
    fields = [
        "id", "arm", "sektor", "total_wall_s", "initial_wall_s", "load_s", "eval_tokens_total",
        "n_stories", "n_hidden", "strict_template_rate", "bir_sistem_olarak", "tautology_remaining",
        "tautology_fixes", "stale_rule_clean", "stale_rule_hits", "coverage_calls", "coverage_added",
        "initial_missing_n", "remaining_missing_n", "verified_stories", "unverified_stories", "fired_triggers_n",
    ]
    rows = []
    for r in recs:
        rows.append({k: r.get(k) for k in fields})
        md = r["report"]["markdown"]
        header = (
            f"# {r['id']} — {r['arm'].upper()} ({r['sektor']}) | {r['total_wall_s']}s\n\n"
            f"- Story: {r['n_stories']} | Gizli: {r['n_hidden']} | Bir Sistem Olarak: {r['bir_sistem_olarak']} "
            f"| Kalan Totoloji: {r['tautology_remaining']} | Eski Kural Temiz: {r['stale_rule_clean']}\n"
        )
        if r["arm"] == "pipeline":
            tel = r["report"]["telemetry"]
            header += (
                f"- Doğrulanan Kanıt: {r['verified_stories']}/{r['n_stories']} | "
                f"Kapsama: {r['initial_missing_n']} → {r['remaining_missing_n']} (+{r['coverage_added']} story) | "
                f"Tetikleyiciler: {', '.join(tel.get('fired_hidden_triggers', []))}\n"
            )
        (OUTDIR / f"{r['id']}_{r['arm']}.md").write_text(header + "\n" + md, encoding="utf-8")

    with open(RESULTS / "heldout_ablation_auto.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)
    print("\nYazildi: results/heldout_ablation_auto.csv ve results/heldout_ablation_outputs/*.md", flush=True)


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "run"
    if cmd == "run":
        run()
    elif cmd == "export":
        export()
    else:
        sys.exit("Bilinmeyen komut: " + cmd)
