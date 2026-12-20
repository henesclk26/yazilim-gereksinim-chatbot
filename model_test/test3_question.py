"""Test 3c: Soru uretme (3 model x 15 vaka).
Kullanim:
  python test3_question.py run [model ...]   # modelleri calistirir, raw/test3c_question.jsonl yazar
  python test3_question.py export            # otomatik kontroller + kor degerlendirme blind_review.csv + blind_review_key.csv
"""
import csv
import json
import random
import re
import sys
import time
from collections import defaultdict

from common import RAW, RESULTS, SEED, TESTSET, append_jsonl, chat, read_jsonl, resolve_models

RAWFILE = RAW / "test3c_question.jsonl"

CATEGORY_LABELS = {
    "aktorler": "aktörler (sistemi kimlerin kullanacağı ve rolleri)",
    "is_akislari": "iş akışları (süreç adımlarının nasıl ilerlediği)",
    "veriler": "veriler (hangi bilgi ve kayıtların tutulacağı)",
    "is_kurallari": "iş kuralları (koşullar, limitler, kısıtlar ve yetkilendirme)",
    "entegrasyonlar": "entegrasyonlar (bağlanılacak diğer yazılım, servis veya cihazlar)",
    "fonksiyonel_olmayan": "fonksiyonel olmayan gereksinimler (hız, eşzamanlı kullanım, güvenlik, yedekleme, mobil kullanım vb.)",
}

JARGON_PATTERNS = [
    r"\bapi\b", r"\bjson\b", r"\bcrud\b", r"\bsql\b", r"\bschema\b", r"\bşema\b",
    r"\blatency\b", r"\bsla\b", r"\buptime\b", r"\bmicroservice\b", r"\bmikroservis\b",
    r"\bendpoint\b", r"\bwebhook\b", r"\boauth\b", r"\bjwt\b", r"\brbac\b", r"\bveritabanı\b",
    r"\bdatabase\b", r"\bscalability\b", r"\bthroughput\b", r"\bfonksiyonel olmayan\b",
    r"\bnon-functional\b", r"\baktör\b", r"\buse case\b", r"\buser story\b",
]

SYSTEM_PROMPT = (
    "Sen müşteriden yazılım gereksinimi toplayan nazik ve deneyimli bir Türk iş analistisin. "
    "Sana şu ana kadar toplanan kontrol listesi, son konuşma turları ve şimdi sorulması gereken "
    "hedef alan verilecek.\n\n"
    "Görev: Müşteriye hedef alandaki eksik bilgiyi öğrenmek için YALNIZCA TEK BİR doğal Türkçe soru sor.\n"
    "Kurallar:\n"
    "1. Tek bir soru sor (birden fazla soru veya madde listesi sorma).\n"
    "2. Müşterinin anlayacağı günlük, sade Türkçe kullan; teknik jargon kullanma "
    "(API, veritabanı, fonksiyonel olmayan, aktör, entegrasyon gibi terimlerden kaçın).\n"
    "3. Kontrol listesinde zaten netleşmiş bilgileri tekrar sorma; hedef alan kısmen doluysa eksik kalan yönü derinleştir.\n"
    "4. Sadece müşteriye söylenecek soruyu yaz; ön açıklama veya etiket ekleme."
)


def tr_lower(s: str) -> str:
    return s.replace("İ", "i").replace("I", "ı").lower()


def build_user_prompt(vaka):
    # Degerlendirme alanlari (hedef_konu, hedef_anahtar, tekrar_etme) modele ASLA verilmez.
    turlar = "\n".join(
        f"{'Analist' if t['rol'] == 'bot' else 'Müşteri'}: {t['metin']}" for t in vaka["son_turlar"]
    )
    liste = json.dumps(vaka["kontrol_listesi"], ensure_ascii=False, indent=2)
    alan = CATEGORY_LABELS[vaka["hedef_alan"]]
    return (
        f"Sektör: {vaka['sektor']}\n\n"
        f"Şu ana kadar toplanan kontrol listesi:\n{liste}\n\n"
        f"Son konuşma:\n{turlar}\n\n"
        f"Hedef alan: {alan}\n\n"
        f"Müşteriye bu hedef alandaki eksikliği öğrenmek için tek bir doğal soru sor:"
    )


def auto_checks(text: str, vaka: dict) -> dict:
    t = text.strip()
    q_marks = t.count("?")
    words = [w for w in re.split(r"\s+", t) if w]
    lines = [ln for ln in t.splitlines() if ln.strip()]
    single_question = (q_marks == 1) and (len(lines) <= 2) and not re.search(r"(?:^|\n)\s*(?:[-*•]|\d+[.)])\s+", t)

    tl = tr_lower(t)
    kw_hits = [kw for kw in vaka["hedef_anahtar"] if tr_lower(kw) in tl]
    jargon_hits = [pat.replace(r"\b", "") for pat in JARGON_PATTERNS if re.search(pat, tl)]

    return {
        "q_marks": q_marks,
        "single_question": single_question,
        "char_len": len(t),
        "word_len": len(words),
        "keyword_hits": len(kw_hits),
        "keyword_match": len(kw_hits) > 0,
        "jargon_hits": "; ".join(jargon_hits),
        "jargon_free": len(jargon_hits) == 0,
    }


def run(keys):
    vakalar = json.loads((TESTSET / "soru_vakalari.json").read_text(encoding="utf-8"))["vakalar"]
    models = resolve_models()
    done = {(r["model"], r["id"]) for r in read_jsonl(RAWFILE)}

    for key in keys or list(models):
        if key not in models:
            print("atlandi (kurulu degil):", key)
            continue
        tag = models[key]
        t0 = time.perf_counter()
        for idx, v in enumerate(vakalar, 1):
            if (key, v["id"]) in done:
                continue
            prompt = build_user_prompt(v)
            resp = chat(
                tag,
                [{"role": "system", "content": SYSTEM_PROMPT}, {"role": "user", "content": prompt}],
                think=False,
                num_ctx=8192,
                temperature=0.0,
                seed=SEED,
                num_predict=200,
            )
            raw = resp["message"]["content"].strip()
            chk = auto_checks(raw, v)
            rec = {
                "model": key,
                "tag": tag,
                "id": v["id"],
                "sektor": v["sektor"],
                "hedef_alan": v["hedef_alan"],
                "prompt": prompt,
                "raw": raw,
                "wall_s": resp["_wall_s"],
                "prompt_eval_count": resp.get("prompt_eval_count"),
                "eval_count": resp.get("eval_count"),
                **chk,
            }
            append_jsonl(RAWFILE, rec)
            print(f"{key} {v['id']} ({idx}/{len(vakalar)}) tek={chk['single_question']} kw={chk['keyword_match']} {resp['_wall_s']:.1f}s", flush=True)
        print(f"Bitti: {key} ({time.perf_counter() - t0:.1f}s)", flush=True)


def export():
    vakalar = {v["id"]: v for v in json.loads((TESTSET / "soru_vakalari.json").read_text(encoding="utf-8"))["vakalar"]}
    recs = read_jsonl(RAWFILE)
    if not recs:
        sys.exit("raw/test3c_question.jsonl bos veya yok.")

    # Otomatik ozet CSV
    by_m = defaultdict(list)
    for r in recs:
        by_m[r["model"]].append(r)

    auto_rows = []
    for m, mrs in sorted(by_m.items()):
        n = len(mrs)
        auto_rows.append({
            "model": m,
            "n": n,
            "tek_soru_oran": round(sum(1 for r in mrs if r["single_question"]) / n, 4),
            "anahtar_uyum_oran": round(sum(1 for r in mrs if r["keyword_match"]) / n, 4),
            "jargonsuz_oran": round(sum(1 for r in mrs if r["jargon_free"]) / n, 4),
            "ort_kelime": round(sum(r["word_len"] for r in mrs) / n, 1),
            "ort_karakter": round(sum(r["char_len"] for r in mrs) / n, 1),
            "toplam_sure_s": round(sum(r["wall_s"] for r in mrs), 1),
        })
    with open(RESULTS / "test3c_question_auto.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=list(auto_rows[0]))
        w.writeheader()
        w.writerows(auto_rows)

    # Kor degerlendirme dosyasi (karistirilmis, model adlari gizli) + gizli anahtar
    shuffled = list(recs)
    rnd = random.Random(SEED)
    rnd.shuffle(shuffled)

    blind_rows = []
    key_rows = []
    for i, r in enumerate(shuffled, 1):
        bid = f"Q{i:02d}"
        v = vakalar[r["id"]]
        son_t = " | ".join(f"{'Bot' if t['rol']=='bot' else 'Müşteri'}: {t['metin']}" for t in v["son_turlar"])
        dolu = "; ".join(f"{k}: {', '.join(val)}" for k, val in v["kontrol_listesi"].items() if val)
        blind_rows.append({
            "blind_id": bid,
            "vaka_id": r["id"],
            "sektor": r["sektor"],
            "hedef_alan": r["hedef_alan"],
            "hedef_konu_rehber": v["hedef_konu"],
            "mevcut_kontrol_listesi": dolu,
            "son_turlar": son_t,
            "model_sorusu": r["raw"],
            "dilbilgisi_1_5": "",
            "dogallik_1_5": "",
            "jargonsuz_dil_1_5": "",
            "hedefe_uygunluk_1_5": "",
            "notlar": "",
        })
        key_rows.append({
            "blind_id": bid,
            "vaka_id": r["id"],
            "model": r["model"],
            "tag": r["tag"],
        })

    with open(RESULTS / "blind_review.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=list(blind_rows[0]))
        w.writeheader()
        w.writerows(blind_rows)
    with open(RESULTS / "blind_review_key.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=list(key_rows[0]))
        w.writeheader()
        w.writerows(key_rows)

    print("Otomatik ozet:", json.dumps(auto_rows, ensure_ascii=False, indent=2))
    print("Yazildi: results/blind_review.csv ve results/blind_review_key.csv")


def summarize():
    """test3c_llm_scores.csv + blind_review_key.csv + test3c_question_auto.csv birlestirip ozet CSV uretir."""
    key_path = RESULTS / "blind_review_key.csv"
    score_path = RESULTS / "test3c_llm_scores.csv"
    auto_path = RESULTS / "test3c_question_auto.csv"
    if not (key_path.exists() and score_path.exists() and auto_path.exists()):
        sys.exit("Gerekli dosyalar eksik (blind_review_key.csv, test3c_llm_scores.csv, test3c_question_auto.csv).")
    keys = {r["blind_id"]: r for r in csv.DictReader(open(key_path, encoding="utf-8-sig"))}
    auto = {r["model"]: r for r in csv.DictReader(open(auto_path, encoding="utf-8-sig"))}
    by_m = defaultdict(list)
    detailed = []
    for r in csv.DictReader(open(score_path, encoding="utf-8-sig")):
        k = keys[r["blind_id"]]
        rec = {**k, **r}
        by_m[k["model"]].append(rec)
        detailed.append(rec)

    out_rows = []
    for m, rs in sorted(by_m.items()):
        n = len(rs)
        g = sum(float(x["dilbilgisi_1_5"]) for x in rs) / n
        d = sum(float(x["dogallik_1_5"]) for x in rs) / n
        j = sum(float(x["jargonsuz_dil_1_5"]) for x in rs) / n
        h = sum(float(x["hedefe_uygunluk_1_5"]) for x in rs) / n
        avg = (g + d + j + h) / 4
        a = auto[m]
        out_rows.append({
            "model": m,
            "n": n,
            "tek_soru_oran": a["tek_soru_oran"],
            "anahtar_uyum_oran": a["anahtar_uyum_oran"],
            "jargonsuz_auto_oran": a["jargonsuz_oran"],
            "ort_kelime": a["ort_kelime"],
            "dilbilgisi_ort": round(g, 2),
            "dogallik_ort": round(d, 2),
            "jargonsuz_llm_ort": round(j, 2),
            "hedefe_uygunluk_ort": round(h, 2),
            "genel_llm_ort": round(avg, 2),
            "toplam_sure_s": a["toplam_sure_s"],
        })
    with open(RESULTS / "test3c_question_summary.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=list(out_rows[0]))
        w.writeheader()
        w.writerows(out_rows)
    with open(RESULTS / "test3c_llm_scores_unblinded.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=list(detailed[0]))
        w.writeheader()
        w.writerows(detailed)
    print(json.dumps(out_rows, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "run"
    if cmd == "run":
        run(sys.argv[2:])
    elif cmd == "export":
        export()
    elif cmd == "summarize":
        summarize()
    else:
        sys.exit("Bilinmeyen komut: " + cmd)
