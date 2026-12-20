"""Yeni 2026 / Turkce 8GB-VRAM aday modelleri icin hiz + Test 3d (30-60 sn) benchmarki.
Modeller:
  - nemotron_e4b    : nemotron-3.5-bolt:e4b-q4_K_M (veya hf.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB:Q4_K_M)
  - qwen35_4b       : qwen3.5:4b-q4_K_M
  - turkish_gemma9b : hf.co/ytu-ce-cosmos/Turkish-Gemma-9b-T1-GGUF:IQ4_NL (veya bazobehram/turkish-gemma-9b-t1)

Kullanim:
  python test_new_candidates.py speed
  python test_new_candidates.py test3d [kosu ...]
  python test_new_candidates.py inspect
"""
import csv
import json
import sys
import time

from common import RAW, RESULTS, SEED, TESTSET, _get, _post, append_jsonl, ps, read_jsonl, tps, unload
from test3d_fast import (
    FEW_SHOT_JSON_FULL,
    FULL_SCHEMA,
    SYSTEM_FULL,
    check_template,
    fmt_conv,
    render_markdown,
)
from test3_userstory import SYSTEM_PROMPT as SYSTEM_US_FREE, analyze_template, build_user_prompt, load_few_shot

SPEED_PROMPT = (
    "Bir klinik randevu sistemi için gereksinim topluyorsun. Müşteri şunu söyledi: "
    "\"Hastalar internetten randevu alabilsin ama doktorlar kendi takvimlerini de yönetebilsin. "
    "Sekreterler de arayan hastalar için randevu girebilsin.\" "
    "Bu cevaptaki aktörleri ve iş akışlarını kısaca madde madde yaz, ardından müşteriye "
    "veri saklama konusunda tek bir soru sor."
)

NEW_CANDIDATES = {
    "nemotron_e4b": [
        "nemotron-3.5-bolt:e4b-q4_K_M",
        "hf.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB:Q4_K_M",
    ],
    "qwen35_4b": [
        "qwen3.5:4b-q4_K_M",
        "qwen3.5:4b",
    ],
    "turkish_gemma9b": [
        "hf.co/ytu-ce-cosmos/Turkish-Gemma-9b-T1-GGUF:IQ4_NL",
        "bazobehram/turkish-gemma-9b-t1:latest",
    ],
}

RAW_SPEED = RAW / "test_new_speed.jsonl"
RAW_3D = RAW / "test_new_3d.jsonl"


def resolve_new():
    have = {m["name"] for m in _get("/api/tags").get("models", [])}
    out = {}
    for k, cands in NEW_CANDIDATES.items():
        for c in cands:
            if c in have:
                out[k] = c
                break
    return out


def model_caps(tag):
    try:
        info = _post("/api/show", {"model": tag})
        return info.get("capabilities") or []
    except Exception:
        return []


def safe_chat(tag, messages, *, think=None, fmt=None, num_ctx=8192, temperature=0.0, seed=SEED, num_predict=None):
    caps = model_caps(tag)
    options = {"temperature": temperature, "seed": seed, "num_ctx": num_ctx}
    if num_predict is not None:
        options["num_predict"] = num_predict
    payload = {
        "model": tag,
        "messages": messages,
        "stream": False,
        "options": options,
        "keep_alive": "10m",
    }
    if think is not None and "thinking" in caps:
        payload["think"] = think
    if fmt is not None:
        payload["format"] = fmt
    t0 = time.perf_counter()
    resp = _post("/api/chat", payload)
    resp["_wall_s"] = time.perf_counter() - t0
    return resp


def ps_info(tag):
    for m in ps().get("models", []):
        if m["name"] == tag:
            size, vram = m.get("size", 0), m.get("size_vram", 0)
            return {
                "size_gb": round(size / 1e9, 2),
                "vram_gb": round(vram / 1e9, 2),
                "gpu_pct": round(100 * vram / size, 1) if size else None,
                "context_length": m.get("context_length"),
            }
    return {}


def run_speed():
    models = resolve_new()
    rows = []
    for key, tag in models.items():
        caps = model_caps(tag)
        print(f"=== SPEED {key} ({tag}) caps={caps} ===", flush=True)
        unload(tag)
        for i in range(3):
            r = safe_chat(
                tag,
                [{"role": "user", "content": SPEED_PROMPT}],
                think=False,
                num_ctx=8192,
                seed=SEED + i,
                num_predict=256,
            )
            p, g = tps(r)
            info = ps_info(tag)
            rec = {
                "model": key,
                "tag": tag,
                "caps": caps,
                "num_ctx": 8192,
                "run": i,
                "load_s": round((r.get("load_duration") or 0) / 1e9, 2),
                "prompt_tokens": r.get("prompt_eval_count"),
                "prompt_tps": round(p, 1) if p else None,
                "gen_tokens": r.get("eval_count"),
                "gen_tps": round(g, 1) if g else None,
                "wall_s": round(r["_wall_s"], 2),
                "response": r["message"]["content"],
                **info,
            }
            append_jsonl(RAW_SPEED, rec)
            rows.append(rec)
            print(key, i, f"gen={rec['gen_tps']} tok/s load={rec['load_s']}s", info, flush=True)
        unload(tag)

    if rows:
        cols = ["model", "tag", "num_ctx", "run", "load_s", "prompt_tokens", "prompt_tps", "gen_tokens", "gen_tps", "wall_s", "size_gb", "vram_gb", "gpu_pct"]
        with open(RESULTS / "test_new_speed.csv", "w", newline="", encoding="utf-8-sig") as f:
            w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
            w.writeheader()
            w.writerows(rows)


def run_3d(selected):
    models = resolve_new()
    tr_files = sorted(TESTSET.glob("transkript_*.json"))
    done = {(r["arch"], r["transcript_id"]) for r in read_jsonl(RAW_3D)}
    few_shot_free = load_few_shot()

    # Kosu plani: 3 yeni model JSON (think=False) + qwen35_4b think=True (serbest)
    specs = [
        ("nemotron_e4b_json", "nemotron_e4b", "json", False),
        ("nemotron_e4b_think", "nemotron_e4b", "free", True),
        ("qwen35_4b_json", "qwen35_4b", "json", False),
        ("qwen35_4b_think", "qwen35_4b", "free", True),
        ("turkish_gemma9b_json", "turkish_gemma9b", "json", False),
    ]

    for arch, mkey, mode, think in specs:
        if selected and arch not in selected and mkey not in selected:
            continue
        if mkey not in models:
            print("atlandi (kurulu degil):", mkey)
            continue
        tag = models[mkey]
        t_arch = time.perf_counter()
        for tf in tr_files:
            tr = json.loads(tf.read_text(encoding="utf-8"))
            if (arch, tr["id"]) in done:
                continue
            if mode == "json":
                conv = fmt_conv(tr)
                prompt = (
                    f"Örnek çıktı (farklı sektör):\n{FEW_SHOT_JSON_FULL}\n\n"
                    f"Sektör: {tr['sektor']}\n\nGörüşme Transkripti:\n{conv}"
                )
                resp = safe_chat(
                    tag,
                    [{"role": "system", "content": SYSTEM_FULL}, {"role": "user", "content": prompt}],
                    think=False,
                    fmt=FULL_SCHEMA,
                    num_ctx=8192,
                    temperature=0.0,
                    seed=SEED,
                    num_predict=2500,
                )
                raw = resp["message"]["content"]
                try:
                    obj = json.loads(raw)
                    md = render_markdown(obj["user_stories"], hidden_items=obj["gizli_gereksinimler"])
                    json_ok = True
                except Exception as e:
                    md = f"JSON_PARSE_ERROR: {e}\n\n{raw}"
                    json_ok = False
                tpl = check_template(md)
                rec = {
                    "arch": arch,
                    "model": mkey,
                    "tag": tag,
                    "mode": mode,
                    "think": False,
                    "transcript_id": tr["id"],
                    "sektor": tr["sektor"],
                    "json_ok": json_ok,
                    "total_wall_s": round(resp["_wall_s"], 2),
                    "load_s": round((resp.get("load_duration") or 0) / 1e9, 2),
                    "eval_tokens": resp.get("eval_count") or 0,
                    "thinking_chars": 0,
                    "done_reason": resp.get("done_reason"),
                    "rendered_md": md,
                    "raw": raw,
                    **tpl,
                }
            else:
                prompt = build_user_prompt(tr, few_shot_free)
                resp = safe_chat(
                    tag,
                    [{"role": "system", "content": SYSTEM_US_FREE}, {"role": "user", "content": prompt}],
                    think=think,
                    fmt=None,
                    num_ctx=8192,
                    temperature=0.0,
                    seed=SEED,
                    num_predict=4096,
                )
                msg = resp["message"]
                md = msg["content"]
                tpl_raw = analyze_template(md)
                rec = {
                    "arch": arch,
                    "model": mkey,
                    "tag": tag,
                    "mode": mode,
                    "think": think,
                    "transcript_id": tr["id"],
                    "sektor": tr["sektor"],
                    "json_ok": None,
                    "total_wall_s": round(resp["_wall_s"], 2),
                    "load_s": round((resp.get("load_duration") or 0) / 1e9, 2),
                    "eval_tokens": resp.get("eval_count") or 0,
                    "thinking_chars": len(msg.get("thinking") or ""),
                    "done_reason": resp.get("done_reason"),
                    "rendered_md": md,
                    "raw": md,
                    "thinking": msg.get("thinking") or "",
                    "n_stories": tpl_raw["n_stories_est"],
                    "n_strict_template": tpl_raw["n_strict_template"],
                    "strict_template_rate": tpl_raw["strict_template_rate"],
                    "n_hidden": tpl_raw["n_hidden_items"],
                }
            append_jsonl(RAW_3D, rec)
            warm = round(rec["total_wall_s"] - rec["load_s"], 1)
            print(
                f"{arch} {tr['id']} tot={rec['total_wall_s']:.1f}s warm={warm:.1f}s (load={rec['load_s']:.1f}s) "
                f"stories={rec['n_stories']} strict={rec['strict_template_rate']} hidden={rec['n_hidden']} "
                f"tok={rec['eval_tokens']} done={rec['done_reason']}",
                flush=True,
            )
        unload(tag)
        print(f"Bitti: {arch} ({time.perf_counter() - t_arch:.1f}s)", flush=True)


def inspect():
    recs = read_jsonl(RAW_3D)
    if not recs:
        sys.exit("raw/test_new_3d.jsonl bos veya yok.")
    out_dir = RESULTS / "test_new_3d_outputs"
    out_dir.mkdir(exist_ok=True)
    rows = []
    for r in recs:
        (out_dir / f"{r['arch']}_{r['transcript_id']}.md").write_text(r["rendered_md"], encoding="utf-8")
        rows.append({
            "arch": r["arch"],
            "model": r["model"],
            "mode": r["mode"],
            "think": r["think"],
            "transcript_id": r["transcript_id"],
            "n_stories": r["n_stories"],
            "strict_template_rate": r["strict_template_rate"],
            "n_hidden": r["n_hidden"],
            "total_wall_s": r["total_wall_s"],
            "load_s": r["load_s"],
            "warm_wall_s": round(r["total_wall_s"] - r["load_s"], 2),
            "eval_tokens": r["eval_tokens"],
            "thinking_chars": r["thinking_chars"],
            "done_reason": r["done_reason"],
        })
    with open(RESULTS / "test_new_3d_auto.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print(json.dumps(rows, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "speed"
    if cmd == "speed":
        run_speed()
    elif cmd == "test3d":
        run_3d(sys.argv[2:])
    elif cmd == "inspect":
        inspect()
    else:
        sys.exit("Bilinmeyen komut: " + cmd)
