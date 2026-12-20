"""Dev-Set Hiz/Kalite Deneyi: think=False + 4 Katmanli Dogrulamali Motor (T01-T03, M01-M02).
Yalnizca gelistirme setinde calisir; testset_heldout/'a dokunmaz.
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

from app.core.ollama_client import OllamaClient
from app.core.report_pipeline import ReportPipeline
from model_test.eval_pipeline_dev import (
    M_DEV_CHECKLISTS,
    RESULTS,
    TESTSET,
    checklist_from_t_json,
    load_m_turns,
)

OUTDIR = RESULTS / "dev_pipeline_nothink_outputs"
OUTDIR.mkdir(parents=True, exist_ok=True)


def main():
    client = OllamaClient()
    if not client.is_alive():
        sys.exit("Ollama sunucusu calismiyor.")
    # Adil isinmis olcum icin 1 kez isit
    client.chat([{"role": "user", "content": "hazir yaz"}], think=False, num_predict=5)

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

    rows = []
    for cid, sektor, turns, kl in cases:
        res = pipe.generate_verified_report(sektor, turns, kl, think=False)
        t = res.telemetry
        bir_sistem = len(re.findall(r"bir\s+sistem\s+olarak", res.markdown, flags=re.I))
        row = {
            "id": cid,
            "total_wall_s": t.total_wall_s,
            "initial_wall_s": t.initial_wall_s,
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
            "eval_tokens_total": t.eval_tokens_total,
        }
        rows.append(row)
        print(json.dumps(row, ensure_ascii=False), flush=True)
        (OUTDIR / f"{cid}_nothink_4layer.md").write_text(
            f"# {cid} — think=False + 4 Katman ({t.total_wall_s}s)\n\n" + res.markdown,
            encoding="utf-8",
        )

    with open(RESULTS / "dev_pipeline_nothink_summary.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    client.unload()
    print("Tamamlandi: results/dev_pipeline_nothink_summary.csv")


if __name__ == "__main__":
    main()
