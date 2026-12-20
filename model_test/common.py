"""Ortak yardimcilar: Ollama istemcisi, JSONL kaydi, sabitler."""
import json
import os
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent
RESULTS = ROOT / "results"
RAW = ROOT / "raw"
TESTSET = ROOT / "testset"
for d in (RESULTS, RAW, TESTSET):
    d.mkdir(exist_ok=True)

# Altin etiketler, kontrol listesi durumu ve `format` semasi icin TEK kategori tanimi
CATEGORIES = [
    "aktorler", "is_akislari", "veriler", "is_kurallari",
    "entegrasyonlar", "fonksiyonel_olmayan",
]
CATEGORY_SCHEMA = {
    "type": "object",
    "properties": {c: {"type": "array", "items": {"type": "string"}} for c in CATEGORIES},
    "required": CATEGORIES,
}

OLLAMA = "http://localhost:11434"
SEED = 42

MODELS = {
    "gemma4_e4b": "gemma4:e4b-it-qat",
    "qwen35_9b": "qwen3.5:9b",
    "gemma4_12b": "gemma4:12b-it-qat",  # varsayilan; asagidaki resolve ile dogrulanir
    "nemotron_e4b": "nemotron-3.5-bolt:e4b-q4_K_M",
}
# Yedek etiket adaylari (ilki kurulu olan kullanilir)
TAG_CANDIDATES = {"gemma4_12b": ["gemma4:12b-it-qat", "gemma4:12b"]}


def installed_tags():
    return {m["name"] for m in _get("/api/tags").get("models", [])}


def resolve_models():
    """Kurulu olan modelleri {anahtar: etiket} olarak doner; eksikler atlanir (cokme yok)."""
    have = installed_tags()
    out = {}
    for key, tag in MODELS.items():
        for cand in TAG_CANDIDATES.get(key, [tag]):
            if cand in have:
                out[key] = cand
                break
    return out


def _post(path, payload, timeout=1800):
    req = urllib.request.Request(
        OLLAMA + path,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError as e:  # hata govdesini gorunur kil
        raise RuntimeError(f"HTTP {e.code} {path}: {e.read().decode('utf-8', 'replace')}") from None


def _get(path, timeout=30):
    with urllib.request.urlopen(OLLAMA + path, timeout=timeout) as r:
        return json.loads(r.read().decode("utf-8"))


def chat(model, messages, *, think=False, fmt=None, num_ctx=8192,
         temperature=0.0, seed=SEED, num_predict=None, keep_alive="10m"):
    """Tek bir /api/chat cagrisi (stream=False). Ham yanit + duvar suresi doner."""
    options = {"temperature": temperature, "seed": seed, "num_ctx": num_ctx}
    if num_predict is not None:
        options["num_predict"] = num_predict
    payload = {
        "model": model,
        "messages": messages,
        "stream": False,
        "think": think,
        "options": options,
        "keep_alive": keep_alive,
    }
    if fmt is not None:
        payload["format"] = fmt
    t0 = time.perf_counter()
    resp = _post("/api/chat", payload)
    resp["_wall_s"] = time.perf_counter() - t0
    return resp


def ps():
    return _get("/api/ps")


def unload(model):
    _post("/api/chat", {"model": model, "messages": [], "keep_alive": 0})


def tps(resp):
    """(prompt_tok/s, gen_tok/s)"""
    pe = resp.get("prompt_eval_duration") or 0
    ev = resp.get("eval_duration") or 0
    p = resp.get("prompt_eval_count", 0) / (pe / 1e9) if pe else None
    g = resp.get("eval_count", 0) / (ev / 1e9) if ev else None
    return p, g


def append_jsonl(path, obj):
    with open(path, "a", encoding="utf-8") as f:
        f.write(json.dumps(obj, ensure_ascii=False) + "\n")


def read_jsonl(path):
    out = []
    if Path(path).exists():
        with open(path, encoding="utf-8") as f:
            for line in f:
                if line.strip():
                    out.append(json.loads(line))
    return out
