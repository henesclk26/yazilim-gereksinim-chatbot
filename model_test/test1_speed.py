"""Test 1: bellek ve hiz. Kullanim: python test1_speed.py [model_anahtari ...]
Her model x num_ctx (8192, 16384) icin: yukle, ollama ps (GPU/CPU), 3 kosu tok/s,
sonra model degistirme suresi (gorusme modeli yukluyken user story modelini cagir)."""
import csv
import sys

from common import RAW, RESULTS, SEED, append_jsonl, chat, ps, resolve_models, tps, unload

MODELS = resolve_models()

PROMPT = (
    "Bir klinik randevu sistemi için gereksinim topluyorsun. Müşteri şunu söyledi: "
    "\"Hastalar internetten randevu alabilsin ama doktorlar kendi takvimlerini de yönetebilsin. "
    "Sekreterler de arayan hastalar için randevu girebilsin.\" "
    "Bu cevaptaki aktörleri ve iş akışlarını kısaca madde madde yaz, ardından müşteriye "
    "veri saklama konusunda tek bir soru sor."
)
RAWFILE = RAW / "test1_speed.jsonl"


def ps_info(tag):
    for m in ps().get("models", []):
        if m["name"] == tag:
            size, vram = m.get("size", 0), m.get("size_vram", 0)
            return {"size_gb": round(size / 1e9, 2), "vram_gb": round(vram / 1e9, 2),
                    "gpu_pct": round(100 * vram / size, 1) if size else None,
                    "context_length": m.get("context_length")}
    return {}


def main(keys):
    rows = []
    for key in keys:
        tag = MODELS[key]
        for ctx in (8192, 16384):
            unload(tag)
            for i in range(3):
                r = chat(tag, [{"role": "user", "content": PROMPT}], num_ctx=ctx,
                         seed=SEED + i, num_predict=256)
                p, g = tps(r)
                info = ps_info(tag)
                rec = {"test": "speed", "model": key, "tag": tag, "num_ctx": ctx, "run": i,
                       "load_s": r.get("load_duration", 0) / 1e9,
                       "prompt_tokens": r.get("prompt_eval_count"), "prompt_tps": p,
                       "gen_tokens": r.get("eval_count"), "gen_tps": g,
                       "wall_s": r["_wall_s"], "response": r["message"]["content"], **info}
                append_jsonl(RAWFILE, rec)
                rows.append(rec)
                print(key, ctx, i, f"gen {g:.1f} tok/s", info)
            unload(tag)

    # Model degistirme: gorusme modeli yuklu -> user story modeli ilk yanit
    swap = []
    pairs = [("gemma4_e4b", "qwen35_9b")]
    if "gemma4_12b" in keys:
        pairs.append(("gemma4_12b", "qwen35_9b"))
    for a, b in pairs:
        if a not in keys or b not in keys:
            continue
        for ctx in (8192, 16384):
            unload(MODELS[a]); unload(MODELS[b])
            chat(MODELS[a], [{"role": "user", "content": "Merhaba"}], num_ctx=ctx, num_predict=8)
            r = chat(MODELS[b], [{"role": "user", "content": PROMPT}], num_ctx=ctx, num_predict=32)
            info = ps_info(MODELS[b])
            rec = {"test": "swap", "from": a, "to": b, "num_ctx": ctx,
                   "swap_total_s": r["_wall_s"], "load_s": r.get("load_duration", 0) / 1e9, **info}
            append_jsonl(RAWFILE, rec)
            swap.append(rec)
            print("swap", a, "->", b, ctx, f"{r['_wall_s']:.1f}s", info)
        unload(MODELS[b])

    with open(RESULTS / "test1_speed.csv", "w", newline="", encoding="utf-8") as f:
        cols = ["model", "num_ctx", "run", "load_s", "prompt_tokens", "prompt_tps", "gen_tokens",
                "gen_tps", "wall_s", "size_gb", "vram_gb", "gpu_pct"]
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        w.writeheader(); w.writerows(rows)
    with open(RESULTS / "test1_swap.csv", "w", newline="", encoding="utf-8") as f:
        cols = ["from", "to", "num_ctx", "swap_total_s", "load_s", "size_gb", "vram_gb", "gpu_pct"]
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        w.writeheader(); w.writerows(swap)


if __name__ == "__main__":
    main([k for k in (sys.argv[1:] or list(MODELS)) if k in MODELS])
