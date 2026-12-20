"""Test 3b: Bilgi cikarma (3 model x 15 musteri cevabi x [schema, free]).
Kullanim:
  python test3_extract.py run [model ...]      # modelleri calistirir, raw/test3b_extract.jsonl yazar
  python test3_extract.py match                # otomatik eslestirme + belirsizler icin results/judgments_pending.csv
  python test3_extract.py score                # results/judgments.csv (veya otomatik kararlar) ile nihai CSV metrikleri
"""
import csv
import json
import re
import sys
import time
from collections import defaultdict
from difflib import SequenceMatcher

from common import (
    CATEGORIES,
    CATEGORY_SCHEMA,
    RAW,
    RESULTS,
    SEED,
    TESTSET,
    append_jsonl,
    chat,
    read_jsonl,
    resolve_models,
)

RAWFILE = RAW / "test3b_extract.jsonl"

SYSTEM_PROMPT = (
    "Sen bir yazılım gereksinim analistisin. Müşterinin söylediğinden yalnızca metinde açıkça geçen "
    "bilgileri aşağıdaki 6 kategoriye ayırarak JSON nesnesi olarak çıkar:\n"
    "- aktorler: Sistemi kullanan veya süreçte yer alan kişi/rol/birimler (ör. 'müşteri', 'doktor').\n"
    "- is_akislari: Yapılan işler, süreç adımları, işlemler (ör. 'randevu alma', 'fatura kesme').\n"
    "- veriler: Tutulan, girilen veya izlenen bilgi/kayıt türleri (ör. 'hasta dosyası', 'fatura').\n"
    "- is_kurallari: Koşullar, limitler, kısıtlar, yetkilendirme kuralları (ör. 'muayene 15 dakika').\n"
    "- entegrasyonlar: Bağlanılacak dış yazılımlar, servisler veya donanımlar (ör. 'iyzico', 'SAP', 'SMS').\n"
    "- fonksiyonel_olmayan: Performans, güvenlik, KVKK, erişilebilirlik, mobil uyumluluk, denetim izi gibi nitelikler.\n\n"
    "Kesin kurallar:\n"
    "1. Yalnızca müşterinin sözlerinde dayanağı olan bilgileri yaz. Metinde olmayan detay, rol veya sayı uydurma.\n"
    "2. Bir kategoriye giren bilgi yoksa boş liste [] bırak.\n"
    "3. Her öğeyi kısa, net ve tekil Türkçe ifadeyle yaz.\n"
    "4. Sadece şu 6 anahtara sahip geçerli bir JSON nesnesi döndür: "
    "aktorler, is_akislari, veriler, is_kurallari, entegrasyonlar, fonksiyonel_olmayan. "
    "Başka açıklama yazma."
)


def tr_lower(s: str) -> str:
    return s.replace("İ", "i").replace("I", "ı").lower()


def norm_text(s: str) -> str:
    s = tr_lower(s)
    s = re.sub(r"[^\w\sçğıöşü]", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


def tokens(s: str) -> set[str]:
    stop = {"ve", "veya", "ile", "için", "bir", "bu", "da", "de", "olmalı", "olsun", "edilir", "yapılır", "gider"}
    return {w for w in norm_text(s).split() if len(w) > 1 and w not in stop}


def parse_json_response(raw: str):
    """(strict_ok, any_ok, parsed_dict_or_None)."""
    t = raw.strip()
    strict_ok = False
    obj = None
    try:
        cand = json.loads(t)
        if isinstance(cand, dict):
            strict_ok = True
            obj = cand
    except Exception:
        pass

    if obj is None:
        m = re.search(r"```(?:json)?\s*(\{.*?\})\s*```", t, flags=re.S | re.I)
        if not m:
            m = re.search(r"(\{.*\})", t, flags=re.S)
        if m:
            try:
                cand = json.loads(m.group(1))
                if isinstance(cand, dict):
                    obj = cand
            except Exception:
                pass

    if obj is None:
        return False, False, None

    schema_ok = all(k in obj and isinstance(obj[k], list) and all(isinstance(x, str) for x in obj[k]) for k in CATEGORIES)
    cleaned = {}
    for k in CATEGORIES:
        v = obj.get(k, [])
        if isinstance(v, list):
            cleaned[k] = [str(x).strip() for x in v if str(x).strip()]
        elif isinstance(v, str) and v.strip():
            cleaned[k] = [v.strip()]
        else:
            cleaned[k] = []
    return strict_ok and schema_ok, schema_ok, cleaned


def build_user_prompt(item):
    return f"Sektör: {item['sektor']}\nMüşteri cevabı:\n\"{item['metin']}\""


def run(keys):
    data = json.loads((TESTSET / "musteri_cevaplari.json").read_text(encoding="utf-8"))["cevaplar"]
    models = resolve_models()
    done = {(r["model"], r["mode"], r["id"]) for r in read_jsonl(RAWFILE)}

    for key in keys or list(models):
        if key not in models:
            print("atlandi (kurulu degil):", key)
            continue
        tag = models[key]
        for mode in ("schema", "free"):
            fmt = CATEGORY_SCHEMA if mode == "schema" else None
            t0 = time.perf_counter()
            for idx, item in enumerate(data, 1):
                if (key, mode, item["id"]) in done:
                    continue
                prompt = build_user_prompt(item)
                resp = chat(
                    tag,
                    [{"role": "system", "content": SYSTEM_PROMPT}, {"role": "user", "content": prompt}],
                    think=False,
                    fmt=fmt,
                    num_ctx=8192,
                    temperature=0.0,
                    seed=SEED,
                    num_predict=768,
                )
                raw = resp["message"]["content"]
                strict_ok, schema_ok, parsed = parse_json_response(raw)
                rec = {
                    "model": key,
                    "tag": tag,
                    "mode": mode,
                    "id": item["id"],
                    "sektor": item["sektor"],
                    "prompt": prompt,
                    "raw": raw,
                    "strict_json": strict_ok,
                    "schema_valid": schema_ok,
                    "parsed": parsed,
                    "wall_s": resp["_wall_s"],
                    "prompt_eval_count": resp.get("prompt_eval_count"),
                    "eval_count": resp.get("eval_count"),
                }
                append_jsonl(RAWFILE, rec)
                print(f"{key} {mode} {item['id']} ({idx}/{len(data)}) valid={schema_ok} {resp['_wall_s']:.1f}s", flush=True)
            print(f"Bitti: {key} {mode} ({time.perf_counter() - t0:.1f}s)", flush=True)


def sim_score(pred: str, gold_item: dict) -> float:
    np = norm_text(pred)
    if not np:
        return 0.0
    cands = [gold_item["oge"]] + list(gold_item.get("kabul_edilen", []))
    best = 0.0
    tp = tokens(pred)
    for c in cands:
        nc = norm_text(c)
        if not nc:
            continue
        if np == nc:
            return 1.0
        # kisa ogelerde (orn. aktor/entegrasyon) tam kelime icerme
        if nc in np or np in nc:
            shorter = min(len(np), len(nc))
            longer = max(len(np), len(nc))
            if shorter >= 3 and shorter / longer >= 0.45:
                best = max(best, 0.85)
        seq = SequenceMatcher(None, np, nc).ratio()
        tc = tokens(c)
        jac = len(tp & tc) / len(tp | tc) if (tp and tc) else 0.0
        overlap = len(tp & tc) / min(len(tp), len(tc)) if (tp and tc) else 0.0
        best = max(best, seq, jac, 0.75 * overlap if len(tp & tc) >= 1 else 0.0)
    return round(best, 3)


def match():
    """Otomatik eslestirme yapar; emin olunamayan tum ogeleri results/judgments_pending.csv dosyasina yazar."""
    gold_by_id = {
        r["id"]: r for r in json.loads((TESTSET / "musteri_cevaplari.json").read_text(encoding="utf-8"))["cevaplar"]
    }
    recs = read_jsonl(RAWFILE)
    rows = []
    for r in recs:
        if r["mode"] != "schema":
            continue
        gdoc = gold_by_id[r["id"]]
        gold_items = gdoc["altin"]
        parsed = r.get("parsed") or {c: [] for c in CATEGORIES}
        for cat in CATEGORIES:
            for p_idx, pred in enumerate(parsed.get(cat, [])):
                best_g = None
                best_s = -1.0
                for g in gold_items:
                    s = sim_score(pred, g)
                    # ayni veya alternatif kategoriye ufak bonus (esitlik bozucu)
                    cat_ok = (g["kategori"] == cat) or (cat in g.get("alternatif_kategoriler", []))
                    s_adj = s + (0.05 if cat_ok else 0.0)
                    if s_adj > best_s:
                        best_s = s_adj
                        best_g = (g, s, cat_ok)
                g, raw_s, cat_ok = best_g if best_g else (None, 0.0, False)
                if g and raw_s >= 0.78 and cat_ok:
                    auto = "MATCH"
                    needs_review = False
                elif g and raw_s >= 0.78 and not cat_ok:
                    auto = "WRONG_CAT"
                    needs_review = True
                elif g and raw_s >= 0.30:
                    auto = "AMBIGUOUS"
                    needs_review = True
                else:
                    auto = "CHECK_HALLUCINATION"
                    needs_review = True
                rows.append({
                    "model": r["model"],
                    "cevap_id": r["id"],
                    "pred_cat": cat,
                    "pred_idx": p_idx,
                    "pred_text": pred,
                    "best_gold_id": g["id"] if g else "",
                    "best_gold_cat": g["kategori"] if g else "",
                    "best_gold_text": g["oge"] if g else "",
                    "sim": raw_s,
                    "auto_label": auto,
                    "needs_review": needs_review,
                    "final_label": "MATCH" if auto == "MATCH" else "",
                    "final_gold_id": g["id"] if auto == "MATCH" else "",
                    "gerekce": "Otomatik yuksek benzerlik eslesmesi" if auto == "MATCH" else "",
                })
    out = RESULTS / "judgments_pending.csv"
    if rows:
        with open(out, "w", newline="", encoding="utf-8-sig") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0]))
            w.writeheader()
            w.writerows(rows)
    n_rev = sum(1 for x in rows if x["needs_review"])
    print(f"Toplam tahmin ogesi (schema): {len(rows)}, otomatik MATCH: {len(rows) - n_rev}, inceleme gereken: {n_rev}")
    print("Yazildi:", out)


def score():
    """results/judgments.csv dosyasini okuyarak model ve kategori bazli nihai metrikleri hesaplar."""
    gold_by_id = {
        r["id"]: r for r in json.loads((TESTSET / "musteri_cevaplari.json").read_text(encoding="utf-8"))["cevaplar"]
    }
    gold_flat = {g["id"]: g for r in gold_by_id.values() for g in r["altin"]}
    recs = read_jsonl(RAWFILE)

    # JSON gecerlilik oranlari (schema vs free)
    json_stats = defaultdict(lambda: {"n": 0, "strict": 0, "valid": 0, "wall_s": 0.0, "eval_tok": 0})
    for r in recs:
        st = json_stats[(r["model"], r["mode"])]
        st["n"] += 1
        st["strict"] += int(bool(r.get("strict_json")))
        st["valid"] += int(bool(r.get("schema_valid")))
        st["wall_s"] += r.get("wall_s", 0.0)
        st["eval_tok"] += r.get("eval_count") or 0

    jpath = RESULTS / "judgments.csv"
    if not jpath.exists():
        sys.exit(f"{jpath} bulunamadi. Once 'match' calistirip kararlari judgments.csv olarak kaydedin.")

    with open(jpath, encoding="utf-8-sig") as f:
        judgments = list(csv.DictReader(f))

    # Model bazinda degerlendirme
    by_model = defaultdict(list)
    for j in judgments:
        by_model[j["model"]].append(j)

    summary_rows = []
    cat_rows = []

    for model in sorted({r["model"] for r in recs}):
        mj = by_model[model]
        # final_label degerleri:
        # MATCH (dogru altin oge + dogru/alternatif kategori)
        # WRONG_CAT (dogru altin oge ama yanlis kategori)
        # HALLUCINATION (metinde dayanak yok / uydurma)
        # VALID_EXTRA (metinde acik dayanagi var ama altin listede ayri madde degil; uydurma degil)
        # DUPLICATE (ayni cevaptaki ayni altin ogeyi ikinci kez cikarmis)
        matched_gold_ids = set()
        tp_pred = 0
        wrong_cat = 0
        halluc = 0
        valid_extra = 0
        dup = 0
        cat_pred_tp = defaultdict(int)
        cat_pred_tot = defaultdict(int)
        cat_wrong = defaultdict(int)
        cat_halluc = defaultdict(int)

        for j in mj:
            lbl = j["final_label"].strip().upper()
            pcat = j["pred_cat"]
            gid = j["final_gold_id"].strip()
            cat_pred_tot[pcat] += 1
            if lbl == "MATCH":
                if gid and gid not in matched_gold_ids:
                    matched_gold_ids.add(gid)
                    tp_pred += 1
                    cat_pred_tp[pcat] += 1
                else:
                    dup += 1
            elif lbl == "WRONG_CAT":
                wrong_cat += 1
                cat_wrong[pcat] += 1
            elif lbl == "HALLUCINATION":
                halluc += 1
                cat_halluc[pcat] += 1
            elif lbl == "VALID_EXTRA":
                valid_extra += 1
                tp_pred += 1
                cat_pred_tp[pcat] += 1
            elif lbl == "DUPLICATE":
                dup += 1

        certain_gold = [g for g in gold_flat.values() if not g.get("belirsiz")]
        matched_certain = [g for g in certain_gold if g["id"] in matched_gold_ids]
        matched_uncertain = [g for g in gold_flat.values() if g.get("belirsiz") and g["id"] in matched_gold_ids]

        tot_pred = len(mj)
        prec = tp_pred / tot_pred if tot_pred else 0.0
        rec_certain = len(matched_certain) / len(certain_gold) if certain_gold else 0.0
        rec_all = len(matched_gold_ids) / len(gold_flat) if gold_flat else 0.0
        f1 = 2 * prec * rec_certain / (prec + rec_certain) if (prec + rec_certain) else 0.0

        js_s = json_stats[(model, "schema")]
        js_f = json_stats[(model, "free")]
        summary_rows.append({
            "model": model,
            "schema_json_oran": round(js_s["valid"] / js_s["n"], 4) if js_s["n"] else None,
            "free_strict_json_oran": round(js_f["strict"] / js_f["n"], 4) if js_f["n"] else None,
            "free_valid_json_oran": round(js_f["valid"] / js_f["n"], 4) if js_f["n"] else None,
            "toplam_tahmin": tot_pred,
            "dogru_eslesme": tp_pred,
            "eslesen_kesin_altin": len(matched_certain),
            "toplam_kesin_altin": len(certain_gold),
            "eslesen_belirsiz_altin": len(matched_uncertain),
            "yanlis_kategori": wrong_cat,
            "uydurma": halluc,
            "gecerli_ekstra": valid_extra,
            "tekrar_duplicate": dup,
            "precision": round(prec, 4),
            "recall_kesin": round(rec_certain, 4),
            "recall_tum": round(rec_all, 4),
            "f1": round(f1, 4),
            "schema_sure_s": round(js_s["wall_s"], 1),
            "free_sure_s": round(js_f["wall_s"], 1),
        })

        for cat in CATEGORIES:
            c_certain = [g for g in certain_gold if g["kategori"] == cat]
            c_matched = [g for g in c_certain if g["id"] in matched_gold_ids]
            cp_tot = cat_pred_tot[cat]
            cp_tp = cat_pred_tp[cat]
            c_prec = cp_tp / cp_tot if cp_tot else 0.0
            c_rec = len(c_matched) / len(c_certain) if c_certain else 0.0
            cat_rows.append({
                "model": model,
                "kategori": cat,
                "kesin_altin": len(c_certain),
                "eslesen_kesin": len(c_matched),
                "tahmin": cp_tot,
                "dogru_tahmin": cp_tp,
                "yanlis_kategori": cat_wrong[cat],
                "uydurma": cat_halluc[cat],
                "precision": round(c_prec, 4),
                "recall": round(c_rec, 4),
            })

    with open(RESULTS / "test3b_extract_summary.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=list(summary_rows[0]))
        w.writeheader()
        w.writerows(summary_rows)
    with open(RESULTS / "test3b_extract_by_cat.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=list(cat_rows[0]))
        w.writeheader()
        w.writerows(cat_rows)
    print(json.dumps(summary_rows, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "run"
    if cmd == "run":
        run(sys.argv[2:])
    elif cmd == "match":
        match()
    elif cmd == "score":
        score()
    else:
        sys.exit("Bilinmeyen komut: " + cmd)
