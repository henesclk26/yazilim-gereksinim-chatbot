"""Test 2: Turkce MMLU (alibayram/turkish_mmlu).
Kullanim:
  python test2_mmlu.py sample            # parquet'i oku, 500 soruluk katmanli orneklem, results/mmlu_sample_ids.json
  python test2_mmlu.py run [model ...] [--think] [--limit N]
Parquet: data/mmlu_<split>.parquet (elle indirilmis) ya da HF_TOKEN ortam degiskeni ile otomatik indirilir.
Sutunlar (README'den): bolum, konu, soru, cevap (int), aciklama, secenekler (liste). Cevap indeksinin
0 mi 1 tabanli oldugu 'sample' adiminda veriden dogrulanir ve yazdirilir."""
import csv
import json
import os
import random
import re
import sys
import time
import urllib.request
from collections import Counter, defaultdict

import pyarrow.parquet as pq

from common import RAW, RESULTS, ROOT, SEED, append_jsonl, chat, read_jsonl, resolve_models

SPLIT = os.environ.get("MMLU_SPLIT", "test")
N = 500
DATA = ROOT / "data" / f"mmlu_{SPLIT}.parquet"
SAMPLE = RESULTS / "mmlu_sample_ids.json"
LETTERS = "ABCDEFGHIJ"

SYSTEM = "Sen çoktan seçmeli sorulara cevap veren bir asistansın."


def download():
    tok = os.environ.get("HF_TOKEN")
    headers = {"Authorization": f"Bearer {tok}"} if tok else {}
    DATA.parent.mkdir(exist_ok=True)
    urls = [f"https://huggingface.co/datasets/alibayram/turkish_mmlu/resolve/main/data/{SPLIT}-00000-of-00001.parquet"]
    try:
        api_req = urllib.request.Request(
            "https://huggingface.co/api/datasets/alibayram/turkish_mmlu/parquet",
            headers=headers,
        )
        with urllib.request.urlopen(api_req, timeout=30) as r:
            pq_map = json.loads(r.read().decode("utf-8"))
        for cfg in pq_map.values():
            if isinstance(cfg, dict) and SPLIT in cfg and cfg[SPLIT]:
                urls = list(cfg[SPLIT]) + urls
                break
    except Exception:
        pass
    last_err = None
    for url in urls:
        try:
            req = urllib.request.Request(url, headers=headers)
            with urllib.request.urlopen(req, timeout=120) as r, open(DATA, "wb") as f:
                f.write(r.read())
            print("Indirildi:", url, "->", DATA)
            return
        except Exception as e:
            last_err = e
    sys.exit(f"Veri indirilemedi (split={SPLIT}). Hata: {last_err}")


def load_rows():
    if not DATA.exists():
        download()
    t = pq.read_table(DATA).to_pylist()
    for i, r in enumerate(t):
        r["_id"] = f"{SPLIT}-{i}"
    return t


def sample():
    rows = load_rows()
    print("Sutunlar:", list(rows[0].keys()))
    print("Ornek:", json.dumps({k: rows[0][k] for k in rows[0]}, ensure_ascii=False)[:500])
    print("Secenek sayisi dagilimi:", Counter(len(r["secenekler"]) for r in rows))
    ans_vals = sorted(Counter(r["cevap"] for r in rows).items())
    print("Cevap degeri dagilimi:", ans_vals)
    min_ans = min(k for k, _ in ans_vals)
    answer_base = 0 if min_ans == 0 else 1
    print("Tespit edilen answer_base:", answer_base)
    print("bolum dagilimi:", Counter(r["bolum"] for r in rows).most_common(12))
    by = defaultdict(list)
    for r in rows:
        by[r["bolum"]].append(r)
    rnd = random.Random(SEED)
    total = len(rows)
    # orantili katmanli ornekleme (en buyuk kalan yontemi)
    quota = {k: N * len(v) / total for k, v in by.items()}
    alloc = {k: int(q) for k, q in quota.items()}
    rest = N - sum(alloc.values())
    for k in sorted(quota, key=lambda k: quota[k] - alloc[k], reverse=True)[:rest]:
        alloc[k] += 1
    ids = []
    for k, v in by.items():
        ids += [r["_id"] for r in rnd.sample(v, min(alloc[k], len(v)))]
    rnd.shuffle(ids)
    SAMPLE.write_text(json.dumps({"split": SPLIT, "seed": SEED, "n": len(ids),
                                  "answer_base": answer_base, "ids": ids,
                                  "katman_dagilimi": alloc}, ensure_ascii=False, indent=1), encoding="utf-8")
    print("Orneklem yazildi:", len(ids))


def build_prompt(r):
    opts = "\n".join(f"{LETTERS[i]}) {o}" for i, o in enumerate(r["secenekler"]))
    letters = ", ".join(LETTERS[: len(r["secenekler"])])
    return (f"Aşağıdaki çoktan seçmeli soruyu cevapla.\n\nSoru: {r['soru']}\n\n{opts}\n\n"
            f"Yalnızca doğru şıkkın harfini yaz ({letters}). Başka hiçbir şey yazma.")


def parse(text, n_opts):
    """Ilk anlamli harf. Ayrıştırılamazsa None (yanlis sayilmaz, ayri sayilir)."""
    allowed = LETTERS[:n_opts]
    t = text.strip()
    t_clean = t.strip("*`\"' ")
    m = re.fullmatch(rf"\(?([{allowed}])\)?[.):]?", t_clean, flags=re.I)
    if not m:
        m = re.search(rf"(?:cevap|yanıt|doğru\s+(?:şık|cevap|seçenek))[^A-Za-zÇĞİÖŞÜçğıöşü]{{0,15}}\(?([{allowed}])\b", t, flags=re.I)
    if not m:
        m = re.match(rf"\(?([{allowed}])\)[\s.]|^([{allowed}])[.):]\s", t_clean)
        if m:
            return (m.group(1) or m.group(2)).upper()
    return m.group(1).upper() if m else None


def run(keys, think, limit):
    ids = json.loads(SAMPLE.read_text(encoding="utf-8"))["ids"][:limit]
    rows = {r["_id"]: r for r in load_rows()}
    models = resolve_models()
    zero_based = None
    for key in keys or models:
        if key not in models:
            print("atlandi (kurulu degil):", key); continue
        tag = models[key]
        name = f"{key}{'_think' if think else ''}"
        out = RAW / f"test2_mmlu_{name}.jsonl"
        done = {r["id"] for r in read_jsonl(out)}
        t0 = time.perf_counter()
        for n, qid in enumerate(ids):
            if qid in done:
                continue
            r = rows[qid]
            prompt = build_prompt(r)
            resp = chat(tag, [{"role": "system", "content": SYSTEM},
                              {"role": "user", "content": prompt}],
                        think=think, num_ctx=4096 if not think else 8192,
                        num_predict=16 if not think else 4096)
            msg = resp["message"]
            raw = msg["content"]
            pred = parse(raw, len(r["secenekler"]))
            rec = {"id": qid, "bolum": r["bolum"], "konu": r["konu"], "gold_index": r["cevap"],
                   "n_opts": len(r["secenekler"]), "prompt": prompt, "raw": raw, "pred_letter": pred,
                   "wall_s": resp["_wall_s"], "prompt_eval_count": resp.get("prompt_eval_count"),
                   "eval_count": resp.get("eval_count")}
            if think:
                rec["thinking"] = msg.get("thinking") or ""
            append_jsonl(out, rec)
            if (n + 1) % 25 == 0 or n == 0:
                print(name, f"{n + 1}/{len(ids)}", f"{time.perf_counter() - t0:.0f}s", flush=True)
    summarize()


def summarize():
    sample_meta = json.loads(SAMPLE.read_text(encoding="utf-8")) if SAMPLE.exists() else {}
    gold_base = int(os.environ.get("MMLU_ANSWER_BASE", str(sample_meta.get("answer_base", 0))))
    rows_out = []
    bolum_out = []
    for p in sorted(RAW.glob("test2_mmlu_*.jsonl")):
        name = p.stem.replace("test2_mmlu_", "")
        recs = read_jsonl(p)
        if not recs:
            continue
        ok = sum(1 for r in recs if r["pred_letter"] and LETTERS.index(r["pred_letter"]) == r["gold_index"] - gold_base)
        unp = sum(1 for r in recs if r["pred_letter"] is None)
        n = len(recs)
        rows_out.append({"model": name, "n": n, "dogru": ok, "dogruluk": round(ok / n, 4),
                         "ayristirilamayan": unp, "ayristirilamayan_oran": round(unp / n, 4),
                         "ayristirilanlar_uzerinden_dogruluk": round(ok / (n - unp), 4) if n > unp else None,
                         "toplam_sure_s": round(sum(r["wall_s"] for r in recs), 1)})
        by_b = defaultdict(list)
        for r in recs:
            by_b[r["bolum"]].append(r)
        for b, brecs in sorted(by_b.items()):
            bn = len(brecs)
            bok = sum(1 for r in brecs if r["pred_letter"] and LETTERS.index(r["pred_letter"]) == r["gold_index"] - gold_base)
            bunp = sum(1 for r in brecs if r["pred_letter"] is None)
            bolum_out.append({"model": name, "bolum": b, "n": bn, "dogru": bok,
                              "dogruluk": round(bok / bn, 4), "ayristirilamayan": bunp,
                              "ayristirilamayan_oran": round(bunp / bn, 4),
                              "ayristirilanlar_uzerinden_dogruluk": round(bok / (bn - bunp), 4) if bn > bunp else None})
    if rows_out:
        with open(RESULTS / "test2_mmlu_summary.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(rows_out[0])); w.writeheader(); w.writerows(rows_out)
        with open(RESULTS / "test2_mmlu_by_bolum.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(bolum_out[0])); w.writeheader(); w.writerows(bolum_out)
        print(json.dumps(rows_out, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    args = sys.argv[1:]
    if not args or args[0] == "sample":
        sample()
    elif args[0] == "summarize":
        summarize()
    elif args[0] == "run":
        lim = int(args[args.index("--limit") + 1]) if "--limit" in args else N
        ks = [a for a in args[1:] if not a.startswith("--") and not a.isdigit()]
        run(ks, "--think" in args, lim)
