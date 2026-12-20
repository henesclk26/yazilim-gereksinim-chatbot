"""Adim 2 (Dev-Set Deneyi): gemma4:e4b-it-qat (think=True + format=FULL_SCHEMA).
Yalnizca mevcut gelistirme setinde (T01, T02, T03 + M01, M02) calisir;
testset_heldout/ klasorune ASLA dokunmaz.

Kullanim:
  python test_gemma_think_dev.py run
  python test_gemma_think_dev.py export
"""
import csv
import json
import re
import sys
import time
from pathlib import Path

from common import RAW, RESULTS, SEED, TESTSET, _post, append_jsonl, read_jsonl, tps, unload
from test3d_fast import (
    FEW_SHOT_JSON_FULL,
    FULL_SCHEMA,
    SYSTEM_FULL,
    check_template,
    fmt_conv,
    render_markdown,
)
from test5_swap_and_noisy3d import check_noisy_rules

TAG = "gemma4:e4b-it-qat"
RAWFILE = RAW / "test_gemma_think_dev.jsonl"
OUTDIR = RESULTS / "test_gemma_think_dev_outputs"


def load_dev_transcripts() -> list[dict]:
    items = []
    for p in sorted(TESTSET.glob("transkript_*.json")):
        d = json.loads(p.read_text(encoding="utf-8"))
        items.append({
            "id": d["id"],
            "grup": "temiz_dev",
            "sektor": d["sektor"],
            "conv": fmt_conv(d),
        })
    for sid, sektor in [
        ("M01", "oto servis (özel bakım ve onarım atölyesi)"),
        ("M02", "site ve apartman yönetimi (240 daireli site)"),
    ]:
        tp = RESULTS / "test5_noisy3d_outputs" / f"run1_{sid}_transkript.md"
        txt = tp.read_text(encoding="utf-8")
        # Baslik satirini cikar, yalnizca diyalog satirlarini al
        body = "\n".join(ln for ln in txt.splitlines() if not ln.startswith("# ")).strip()
        items.append({
            "id": sid,
            "grup": "daginik_dev",
            "sektor": sektor,
            "conv": body,
        })
    return items


def build_messages(sektor: str, conv_text: str) -> list[dict]:
    user_msg = (
        f"Aşağıda gerçek bir müşteri görüşmesinin tam transkripti var.\n"
        f"Sektör: {sektor}\n\n"
        f"Örnek JSON çıktısı:\n{FEW_SHOT_JSON_FULL}\n\n"
        f"---\nGörüşme Transkripti:\n{conv_text}\n---\n\n"
        f"Yukarıdaki görüşme için tüm açık gereksinimleri kapsayan user story'leri ve "
        f"6 gizli gereksinimi yalnızca geçerli JSON olarak üret:"
    )
    return [
        {"role": "system", "content": SYSTEM_FULL},
        {"role": "user", "content": user_msg},
    ]


def run():
    items = load_dev_transcripts()
    done = {r["id"] for r in read_jsonl(RAWFILE)}

    # Modeli isit (ilk yukleme suresini T01'den ayir ki isinmis sure net olculsun; load_s de ayri kaydedilir)
    for it in items:
        if it["id"] in done:
            continue
        msgs = build_messages(it["sektor"], it["conv"])
        payload = {
            "model": TAG,
            "messages": msgs,
            "stream": False,
            "think": True,
            "format": FULL_SCHEMA,
            "options": {"temperature": 0.0, "seed": SEED, "num_ctx": 8192, "num_predict": 6144},
            "keep_alive": "10m",
        }
        t0 = time.perf_counter()
        resp = _post("/api/chat", payload, timeout=600)
        wall_s = time.perf_counter() - t0

        msg = resp.get("message", {})
        raw = msg.get("content", "")
        thinking = msg.get("thinking", "") or ""
        load_s = round(resp.get("load_duration", 0) / 1e9, 2)
        ptps, gtps = tps(resp)

        json_ok = False
        obj = None
        md = ""
        tmpl = {"n_stories": 0, "n_strict_template": 0, "strict_template_rate": 0.0, "n_hidden": 0}
        bir_sistem = 0
        noisy_chk = None

        try:
            obj = json.loads(raw)
            json_ok = True
            md = render_markdown(obj.get("user_stories", []), obj.get("gizli_gereksinimler", []))
            tmpl = check_template(md)
            bir_sistem = len(re.findall(r"bir\s+sistem\s+olarak", md, flags=re.I))
            if it["id"] in ("M01", "M02"):
                noisy_chk = check_noisy_rules(it["id"], md)
        except Exception as e:
            md = f"JSON_PARSE_ERROR: {e}\n\nRAW:\n{raw}"

        rec = {
            "id": it["id"],
            "grup": it["grup"],
            "sektor": it["sektor"],
            "model": "gemma4_e4b_think_json",
            "tag": TAG,
            "think": True,
            "total_wall_s": round(wall_s, 2),
            "load_s": load_s,
            "warm_wall_s": round(wall_s - load_s, 2),
            "prompt_tokens": resp.get("prompt_eval_count"),
            "prompt_tps": round(ptps or 0.0, 1),
            "eval_tokens": resp.get("eval_count"),
            "gen_tps": round(gtps or 0.0, 1),
            "thinking_chars": len(thinking),
            "done_reason": resp.get("done_reason"),
            "json_ok": json_ok,
            "bir_sistem_olarak": bir_sistem,
            "noisy_check": noisy_chk,
            **tmpl,
            "parsed": obj,
            "markdown": md,
            "thinking_preview": thinking[:600],
        }
        append_jsonl(RAWFILE, rec)
        print(
            f"[{it['id']}] wall={rec['total_wall_s']}s load={load_s}s warm={rec['warm_wall_s']}s "
            f"eval={rec['eval_tokens']} think_ch={rec['thinking_chars']} done={rec['done_reason']} "
            f"json={json_ok} stories={rec['n_stories']} hidden={rec['n_hidden']} sistem={bir_sistem}",
            flush=True,
        )

    unload(TAG)


def export():
    recs = read_jsonl(RAWFILE)
    if not recs:
        sys.exit("raw/test_gemma_think_dev.jsonl bos veya yok.")
    OUTDIR.mkdir(parents=True, exist_ok=True)
    rows = []
    for r in recs:
        nc = r.get("noisy_check") or {}
        rows.append({
            "id": r["id"],
            "grup": r["grup"],
            "total_wall_s": r["total_wall_s"],
            "load_s": r["load_s"],
            "warm_wall_s": r["warm_wall_s"],
            "prompt_tokens": r["prompt_tokens"],
            "eval_tokens": r["eval_tokens"],
            "gen_tps": r["gen_tps"],
            "thinking_chars": r["thinking_chars"],
            "done_reason": r["done_reason"],
            "json_ok": r["json_ok"],
            "n_stories": r["n_stories"],
            "n_hidden": r["n_hidden"],
            "strict_template_rate": r["strict_template_rate"],
            "bir_sistem_olarak": r["bir_sistem_olarak"],
            "duzeltme_temiz": nc.get("duzeltme_temiz"),
        })
        (OUTDIR / f"{r['id']}_think_json.md").write_text(
            f"# {r['id']} — gemma4_e4b_think_json (warm={r['warm_wall_s']}s, think_chars={r['thinking_chars']})\n\n{r['markdown']}\n",
            encoding="utf-8",
        )
    with open(RESULTS / "test_gemma_think_dev_auto.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print(json.dumps(rows, ensure_ascii=False, indent=2))
    print("Yazildi: results/test_gemma_think_dev_auto.csv ve results/test_gemma_think_dev_outputs/*.md")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "run"
    if cmd == "run":
        run()
    elif cmd == "export":
        export()
    else:
        sys.exit("Bilinmeyen komut: " + cmd)
