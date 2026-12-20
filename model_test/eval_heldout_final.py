"""Final dondurulmus (git commit + SHA-256 sabit) kodla held-out 2x2 dogrulama kosusu.

Degismeyen taban kollari (baseline_nothink, baseline_think) onceki ham kayitlardan korunur;
B5+B6+B7 ile guncellenen final report_pipeline.py (tek sabit git commit + SHA-256) ile
muhurlu H01-H06 uzerinde 12 kosu (verified_fast x 6 + verified_deep x 6) tek seferde alinir.

Ciktilar:
  - model_test/raw/heldout_final_validation.jsonl
  - model_test/results/heldout_final_auto.csv (4 kol x 6 sektor = 24 satir)
  - model_test/results/heldout_final_outputs/{H01..H06}_{arm}.md
"""
from __future__ import annotations

import csv
import datetime
import hashlib
import json
import re
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from app.core.models import Checklist, ReportResult
from app.core.ollama_client import OllamaClient
from app.core.report_pipeline import ReportPipeline
from app.core.text_utils import is_tautology, tr_ascii_fold

MODEL_TEST = ROOT / "model_test"
HELDOUT = MODEL_TEST / "testset_heldout"
MANIFEST = HELDOUT / "SEAL_MANIFEST.json"
ORIG_RAW = MODEL_TEST / "raw" / "heldout_ablation.jsonl"
PREV_VAL_RAW = MODEL_TEST / "raw" / "heldout_2x2_validation.jsonl"
FINAL_RAW = MODEL_TEST / "raw" / "heldout_final_validation.jsonl"
RESULTS = MODEL_TEST / "results"
OUTDIR = RESULTS / "heldout_final_outputs"
OUTDIR.mkdir(parents=True, exist_ok=True)


def sha256_file(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def get_git_commit() -> str:
    try:
        out = subprocess.check_output(["git", "rev-parse", "--short", "HEAD"], cwd=str(ROOT), stderr=subprocess.DEVNULL)
        return out.decode("utf-8").strip()
    except Exception:
        return "no-git"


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
    p.parent.mkdir(parents=True, exist_ok=True)
    with open(p, "a", encoding="utf-8") as f:
        f.write(json.dumps(obj, ensure_ascii=False) + "\n")


def auto_metrics(doc: dict, res: ReportResult) -> dict:
    stories_text = "\n".join(s.cumle + " " + " ".join(s.kabul_kriterleri) for s in res.user_stories)
    stories_fold = tr_ascii_fold(stories_text)
    full_md = res.markdown

    strict = re.findall(r"Bir\s+.+?\s+olarak\s*,\s*.+?\s+için\s+.+?\s+istiyorum\.?", full_md, flags=re.I)
    n_st = len(res.user_stories)
    bir_sistem = len(re.findall(r"bir\s+sistem\s+olarak", full_md, flags=re.I))
    taut_rem = sum(1 for s in res.user_stories if is_tautology(s.amac, s.ozellik)[0])
    stale_hits = [x for x in doc["tuzaklar"]["eski_gecersiz"] if tr_ascii_fold(x) in stories_fold]
    teyit_n = sum(1 for s in res.user_stories if s.teyit_gerekli)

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
        "teyit_gerekli_stories": teyit_n,
        "actor_reclassifications": t.actor_reclassifications,
        "semantic_flags": t.semantic_flags,
        "fired_triggers_n": len(t.fired_hidden_triggers),
        "total_wall_s": t.total_wall_s,
        "initial_wall_s": t.initial_wall_s,
        "load_s": t.load_s,
        "eval_tokens_total": t.eval_tokens_total,
    }


def run() -> None:
    verify_seal()
    client = OllamaClient()
    if not client.is_alive():
        sys.exit("Ollama sunucusu (127.0.0.1:11434) calismiyor.")

    git_commit = get_git_commit()
    pipeline_sha = sha256_file(ROOT / "app" / "core" / "report_pipeline.py")
    print(f"Final Dondurulmus Git Commit: {git_commit} | report_pipeline.py SHA-256: {pipeline_sha}", flush=True)

    pipe = ReportPipeline(client, max_coverage_calls=2)
    done = {(r["id"], r["arm"]) for r in read_jsonl(FINAL_RAW)}

    print("Model isitiliyor (gemma4:e4b-it-qat)...", flush=True)
    client.warmup(num_ctx=8192, keep_alive="30m")

    files = sorted(HELDOUT.glob("heldout_*.json"))
    for fp in files:
        doc = json.loads(fp.read_text(encoding="utf-8"))
        hid = doc["id"]
        sektor = doc["sektor"]
        turns = doc["turlar"]
        kl = Checklist.from_dict(doc["kontrol_listesi"])

        for arm, think_flag in (("verified_fast", False), ("verified_deep", True)):
            if (hid, arm) in done:
                continue
            print(f"\n=== [{hid}] {arm.upper()} ({sektor}) ===", flush=True)
            res = pipe.generate_verified_report(sektor, turns, kl, think=think_flag)
            m = auto_metrics(doc, res)
            rec = {
                "id": hid,
                "arm": arm,
                "sektor": sektor,
                "git_commit": git_commit,
                "pipeline_sha256": pipeline_sha,
                "timestamp_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
                "think": think_flag,
                **m,
                "report": res.to_dict(),
            }
            append_jsonl(FINAL_RAW, rec)
            print(json.dumps({"id": hid, "arm": arm, **m}, ensure_ascii=False), flush=True)

    client.unload()
    export()


def export() -> None:
    merged: dict[tuple[str, str], dict] = {}
    # 1. Degismeyen taban kollar: baseline_nothink (heldout_ablation.jsonl) + baseline_think (heldout_2x2_validation.jsonl)
    for r in read_jsonl(ORIG_RAW):
        if r["arm"] == "baseline":
            c = dict(r)
            c["arm"] = "baseline_nothink"
            c.setdefault("git_commit", "pre-git")
            c.setdefault("teyit_gerekli_stories", 0)
            c.setdefault("actor_reclassifications", 0)
            c.setdefault("semantic_flags", 0)
            merged[(r["id"], "baseline_nothink")] = c

    for r in read_jsonl(PREV_VAL_RAW):
        if r["arm"] == "baseline_think":
            c = dict(r)
            c.setdefault("git_commit", "pre-git")
            c.setdefault("teyit_gerekli_stories", 0)
            c.setdefault("actor_reclassifications", 0)
            c.setdefault("semantic_flags", 0)
            merged[(r["id"], "baseline_think")] = c

    # 2. Final dondurulmus verified_fast ve verified_deep
    for r in read_jsonl(FINAL_RAW):
        merged[(r["id"], r["arm"])] = dict(r)

    arm_order = ["baseline_nothink", "baseline_think", "verified_fast", "verified_deep"]
    fields = [
        "id", "arm", "sektor", "git_commit", "pipeline_sha256", "total_wall_s", "initial_wall_s", "load_s",
        "eval_tokens_total", "n_stories", "n_hidden", "strict_template_rate", "bir_sistem_olarak",
        "tautology_remaining", "tautology_fixes", "stale_rule_clean", "stale_rule_hits",
        "coverage_calls", "coverage_added", "initial_missing_n", "remaining_missing_n",
        "verified_stories", "unverified_stories", "teyit_gerekli_stories",
        "actor_reclassifications", "semantic_flags", "fired_triggers_n",
    ]
    rows = []
    for hid in [f"H0{i}" for i in range(1, 7)]:
        for arm in arm_order:
            r = merged.get((hid, arm))
            if not r:
                continue
            row = {k: r.get(k) for k in fields}
            row["pipeline_sha256"] = str(r.get("pipeline_sha256") or "")[:12]
            rows.append(row)

            md = r["report"]["markdown"]
            header = (
                f"# {r['id']} — {arm.upper()} ({r['sektor']}) | {r['total_wall_s']}s\n\n"
                f"- Git: `{row['git_commit']}` | SHA-256: `{row['pipeline_sha256']}` | Story: {r['n_stories']} | Gizli: {r['n_hidden']} "
                f"| Bir Sistem Olarak: {r['bir_sistem_olarak']} | Kalan Totoloji: {r['tautology_remaining']} "
                f"| Eski Kural Temiz: {r['stale_rule_clean']}\n"
            )
            if arm.startswith("verified_"):
                tel = r["report"]["telemetry"]
                header += (
                    f"- Doğrulanan Kanıt: {r['verified_stories']}/{r['n_stories']} | Teyit Gerekli: {r.get('teyit_gerekli_stories', 0)} "
                    f"| Aktör Düzeltme (B5): {r.get('actor_reclassifications', 0)} | Anlamsal Uyarı (B7): {r.get('semantic_flags', 0)}\n"
                    f"- Kapsama: {r['initial_missing_n']} → {r['remaining_missing_n']} (+{r['coverage_added']} story) | "
                    f"Tetikleyiciler: {', '.join(tel.get('fired_hidden_triggers', []))}\n"
                )
            (OUTDIR / f"{r['id']}_{arm}.md").write_text(header + "\n" + md, encoding="utf-8")

    with open(RESULTS / "heldout_final_auto.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)
    print(f"\nYazildi: results/heldout_final_auto.csv ({len(rows)} satir) ve results/heldout_final_outputs/*.md", flush=True)


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "run"
    if cmd == "run":
        run()
    elif cmd == "export":
        export()
    else:
        sys.exit("Bilinmeyen komut: " + cmd)
