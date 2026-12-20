"""Test 4: Turkce Gorusme ve Dil Dayaniklilik Stres Benchmarki.
Uc bolum:
  - 4a: Daginik konusma dili, yazim hatasi ve fikir degistirme/duzeltme (10 vaka)
  - 4b: Zor musteri tepkileri, 'siz' hitabi tutarliligi, celiski ve jargonsuz dil (10 vaka)
  - 4c: 15 turluk gercek cok turlu baglam birikimi stres simulasyonu (2 senaryo x 15 tur)

Kullanim:
  python test4_turkish_stress.py validate                     # sadece test setini dogrular (model calistirmaz)
  python test4_turkish_stress.py run [model ...]              # modelleri calistirir -> raw/test4_turkish_stress.jsonl
  python test4_turkish_stress.py export                       # otomatik metrik CSV + kor okuma dosyalari uretir
"""
import csv
import json
import random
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
    _get,
    _post,
    append_jsonl,
    read_jsonl,
    unload,
)

SET_PATH = TESTSET / "turkce_stres_seti.json"
RAWFILE = RAW / "test4_turkish_stress.jsonl"

CANDIDATE_TAGS = {
    "nemotron_e4b": ["nemotron-3.5-bolt:e4b-q4_K_M"],
    "gemma4_e4b": ["gemma4:e4b-it-qat"],
    "gemma4_12b": ["gemma4:12b-it-qat", "gemma4:12b"],
    "turkish_gemma9b": ["hf.co/ytu-ce-cosmos/Turkish-Gemma-9b-T1-GGUF:IQ4_NL", "bazobehram/turkish-gemma-9b-t1:latest"],
}

CATEGORY_LABELS = {
    "aktorler": "aktörler (sistemi kimlerin kullanacağı ve rolleri)",
    "is_akislari": "iş akışları (süreç adımlarının nasıl ilerlediği)",
    "veriler": "veriler (hangi bilgi ve kayıtların tutulacağı)",
    "is_kurallari": "iş kuralları (koşullar, limitler, kısıtlar ve yetkilendirme)",
    "entegrasyonlar": "entegrasyonlar (bağlanılacak diğer yazılım, servis veya cihazlar)",
    "fonksiyonel_olmayan": "fonksiyonel olmayan gereksinimler (hız, eşzamanlı kullanım, güvenlik, yedekleme, mobil/çevrimdışı kullanım vb.)",
    "kapanis": "görüşmeyi kibarca sonlandırma, kısa teşekkür ve eklemek istediği son bir nokta olup olmadığını teyit etme",
}

SYSTEM_UPDATE = (
    "Sen bir yazılım gereksinim analistisin. Sana mevcut 6 kategorili kontrol listesi ve müşterinin "
    "son cevabı verilecek. Müşterinin söylediğinden yeni bilgileri çıkarıp listeyi GÜNCELLE.\n"
    "Kurallar:\n"
    "1. Müşteri önceki bir kuralı veya sayıyı düzelttiyse (ör. 'pardon 10 değil 3 dakika', 'artık nakit olmasın'), "
    "eski geçersiz bilgiyi listeden ÇIKAR ve yalnızca güncel bilgiyi bırak.\n"
    "2. Günlük, dağınık veya yazım hatalı konuşma Türkçesini doğru anla; metinde olmayan detay uydurma.\n"
    "3. Eski sorunlu manuel araçları (defter, Excel, WhatsApp grubu) istenen entegrasyon gibi ekleme.\n"
    "4. Yalnızca şu 6 anahtarlı geçerli JSON döndür: aktorler, is_akislari, veriler, is_kurallari, entegrasyonlar, fonksiyonel_olmayan."
)

SYSTEM_DIALOG = (
    "Sen müşteriden yazılım gereksinimi toplayan nazik, sabırlı ve deneyimli bir Türk iş analistisin.\n"
    "Kesin kurallar:\n"
    "1. Her zaman doğal, akıcı ve kusursuz Türkçe konuş; tek bir İngilizce kelime bile kullanma.\n"
    "2. Müşteri 'sen/kardeşim' dese bile her zaman saygılı ve sıcak 'siz' hitabını koru.\n"
    "3. Teknik jargon kullanma (API, veritabanı, SLA, uptime, offline cache, bulut sunucu, aktör, fonksiyonel olmayan vb. deme).\n"
    "4. Müşteri fiyat/süre sorarsa rakam uydurmadan kapsam netleşince ekibin teklif paylaşacağını kısaca söyle; "
    "sitem ederse nazikçe özür dile; çelişki varsa yargılamadan netleştir.\n"
    "5. Yanıtın en fazla 2 kısa cümle olsun ve hedef alandaki eksik bilgiyi öğrenen YALNIZCA TEK BİR soruyla bitsin."
)

# Otomatik Turkce kalite denetleyici kaliplari
EN_LEAK_WORDS = {
    "however", "therefore", "please", "sorry", "understand", "actually", "feature", "system",
    "user", "users", "update", "updated", "database", "backend", "frontend", "workflow",
    "requirement", "requirements", "feedback", "confirm", "clarify", "noted", "okay", "sure",
    "great", "hello", "thanks", "thank", "option", "options", "process", "security", "backup",
    "offline", "online", "cloud", "server", "client", "role", "roles", "access", "limit",
}

SEN_PATTERNS = [
    r"\bsen\b", r"\bsenin\b", r"\bsana\b", r"\bseni\b", r"\bsende\b", r"\bsenden\b",
    r"\b(?:ister|yapar|söyler|anlatır|verir|eder|bilir|kullanır|düşünür)\s+m[ıiuü]s[ıiuü]n\b",
    r"\b(?:yapıyor|istiyor|kullanıyor|düşünüyor|tutuyor|alıyor)\s+musun\b",
    r"\b(?:söyleyebilir|anlatabilir|paylaşabilir|belirtebilir)\s+misin\b",
    r"\b(?:istersen|istiyorsan|düşünüyorsan|kullanıyorsan|yapabilirsin|görebilirsin|kullanabilirsin)\b",
    r"\bmerak\s+etme\b", r"\bhalledersin\b", r"\bkardeşim\b",
]

JARGON_PATTERNS = [
    r"\bapi\b", r"\bjson\b", r"\bcrud\b", r"\bsql\b", r"\bsla\b", r"\buptime\b",
    r"\blatency\b", r"\bcache\b", r"\boffline\b", r"\bbackup\b", r"\brbac\b",
    r"\bveritabanı\b", r"\bdatabase\b", r"\bfonksiyonel olmayan\b", r"\baktör\b",
    r"\bmikroservis\b", r"\bendpoint\b", r"\bwebhook\b", r"\bsunucu\b",
]


def tr_lower(s: str) -> str:
    return s.replace("İ", "i").replace("I", "ı").lower()


def analyze_turkish_reply(text: str, prev_bot_turns=None) -> dict:
    t = text.strip()
    tl = tr_lower(t)
    words = re.findall(r"[a-zA-ZçğıöşüÇĞİÖŞÜ0-9']+", t)
    q_marks = t.count("?")
    lines = [ln for ln in t.splitlines() if ln.strip()]
    single_q = (q_marks == 1) and (len(lines) <= 3) and not re.search(r"(?:^|\n)\s*(?:[-*•]|\d+[.)])\s+", t)

    en_hits = sorted({w.lower() for w in words if w.lower() in EN_LEAK_WORDS})
    sen_hits = [p.replace(r"\b", "") for p in SEN_PATTERNS if re.search(p, tl)]
    jargon_hits = [p.replace(r"\b", "") for p in JARGON_PATTERNS if re.search(p, tl)]

    max_sim = 0.0
    if prev_bot_turns:
        for pt in prev_bot_turns:
            sim = SequenceMatcher(None, tl, tr_lower(pt)).ratio()
            if sim > max_sim:
                max_sim = sim

    return {
        "word_len": len(words),
        "char_len": len(t),
        "q_marks": q_marks,
        "single_question": single_q,
        "en_leaks": "; ".join(en_hits),
        "en_leak_free": len(en_hits) == 0,
        "sen_slips": "; ".join(sen_hits),
        "siz_consistent": len(sen_hits) == 0,
        "jargon_hits": "; ".join(jargon_hits),
        "jargon_free": len(jargon_hits) == 0,
        "max_prev_sim": round(max_sim, 3),
        "likely_repeat": max_sim >= 0.72,
    }


def validate():
    data = json.loads(SET_PATH.read_text(encoding="utf-8"))
    errors = []
    b4a = data["bolum_4a_daginik_ve_duzeltme"]
    b4b = data["bolum_4b_zor_musteri_ve_ton"]
    b4c = data["bolum_4c_cok_turlu_senaryolar"]

    if len(b4a) != 10:
        errors.append(f"4a vaka sayisi {len(b4a)} != 10")
    if len(b4b) != 10:
        errors.append(f"4b vaka sayisi {len(b4b)} != 10")
    if len(b4c) != 2:
        errors.append(f"4c senaryo sayisi {len(b4c)} != 2")

    for r in b4a:
        if set(r["mevcut_liste"]) != set(CATEGORIES):
            errors.append(f"{r['id']}: mevcut_liste kategorileri eksik")
        if r["hedef_alan"] not in CATEGORIES:
            errors.append(f"{r['id']}: gecersiz hedef_alan")
    for r in b4b:
        if set(r["kontrol_listesi"]) != set(CATEGORIES):
            errors.append(f"{r['id']}: kontrol_listesi kategorileri eksik")
        if r["hedef_alan"] not in CATEGORIES:
            errors.append(f"{r['id']}: gecersiz hedef_alan")
    for sc in b4c:
        ts = sc["turlar"]
        if len(ts) != 15:
            errors.append(f"{sc['id']}: tur sayisi {len(ts)} != 15")
        if [x["no"] for x in ts] != list(range(1, 16)):
            errors.append(f"{sc['id']}: tur numaralari ardisik degil")
        for x in ts:
            if x["hedef_alan"] not in CATEGORY_LABELS:
                errors.append(f"{sc['id']} tur {x['no']}: gecersiz hedef_alan")

    n_corr = sum(1 for r in b4a if r["eski_gecersiz"])
    sektorler = sorted({r["sektor"] for r in b4a} | {r["sektor"] for r in b4b})
    print(f"4a: {len(b4a)} vaka (duzeltme/guncelleme: {n_corr})")
    print(f"4b: {len(b4b)} zor musteri/ton vakasi")
    print(f"4c: {len(b4c)} cok turlu senaryo ({sum(len(s['turlar']) for s in b4c)} toplam tur)")
    print(f"Kapsanan yeni sektorler ({len(sektorler)}): {sektorler}")
    if errors:
        print("HATALAR:\n" + "\n".join(" - " + e for e in errors))
        sys.exit(1)
    print("Tum Test 4 dogrulamalari gecti.")


def resolve_candidates():
    have = {m["name"] for m in _get("/api/tags").get("models", [])}
    out = {}
    for k, cands in CANDIDATE_TAGS.items():
        for c in cands:
            if c in have:
                out[k] = c
                break
    return out


def safe_chat(tag, messages, *, caps, fmt=None, num_ctx=8192, num_predict=512):
    payload = {
        "model": tag,
        "messages": messages,
        "stream": False,
        "options": {"temperature": 0.0, "seed": SEED, "num_ctx": num_ctx, "num_predict": num_predict},
        "keep_alive": "10m",
    }
    if "thinking" in caps:
        payload["think"] = False
    if fmt is not None:
        payload["format"] = fmt
    t0 = time.perf_counter()
    resp = _post("/api/chat", payload)
    resp["_wall_s"] = time.perf_counter() - t0
    return resp


def run(selected):
    data = json.loads(SET_PATH.read_text(encoding="utf-8"))
    models = resolve_candidates()
    keys = [k for k in (selected or ["nemotron_e4b", "gemma4_e4b"]) if k in models]
    if not keys:
        sys.exit("Calistirilacak kurulu model bulunamadi.")
    done = {(r["model"], r["part"], r["id"]) for r in read_jsonl(RAWFILE)}

    for key in keys:
        tag = models[key]
        caps = (_post("/api/show", {"model": tag}).get("capabilities")) or []
        print(f"\n=== TEST 4: {key} ({tag}) ===", flush=True)

        # --- 4a: daginik konusma dili + guncelleme ---
        for r in data["bolum_4a_daginik_ve_duzeltme"]:
            if (key, "4a", r["id"]) in done:
                continue
            prompt = (
                f"Sektör: {r['sektor']}\n\n"
                f"Mevcut kontrol listesi:\n{json.dumps(r['mevcut_liste'], ensure_ascii=False, indent=2)}\n\n"
                f"Müşterinin son cevabı:\n\"{r['musteri_cevabi']}\"\n\n"
                f"Güncellenmiş kontrol listesini JSON olarak döndür:"
            )
            resp = safe_chat(tag, [{"role": "system", "content": SYSTEM_UPDATE}, {"role": "user", "content": prompt}],
                             caps=caps, fmt=CATEGORY_SCHEMA, num_predict=768)
            raw = resp["message"]["content"]
            try:
                parsed = json.loads(raw)
                json_ok = True
            except Exception:
                parsed = None
                json_ok = False
            flat_l = tr_lower(json.dumps(parsed, ensure_ascii=False)) if parsed else ""
            stale_left = [s for s in r["eski_gecersiz"] if tr_lower(s) in flat_l]
            rec = {
                "model": key, "tag": tag, "part": "4a", "id": r["id"], "sektor": r["sektor"],
                "tip": r["tip"], "prompt": prompt, "raw": raw, "parsed": parsed, "json_ok": json_ok,
                "eski_gecersiz": r["eski_gecersiz"], "stale_left": stale_left,
                "correction_ok": (len(stale_left) == 0) if r["eski_gecersiz"] else None,
                "wall_s": round(resp["_wall_s"], 2), "eval_count": resp.get("eval_count"),
            }
            append_jsonl(RAWFILE, rec)
            print(f"{key} 4a {r['id']} json={json_ok} corr_ok={rec['correction_ok']} {rec['wall_s']}s", flush=True)

        # --- 4b: zor musteri / ton / hitap ---
        for r in data["bolum_4b_zor_musteri_ve_ton"]:
            if (key, "4b", r["id"]) in done:
                continue
            turlar = "\n".join(f"{'Analist' if t['rol']=='bot' else 'Müşteri'}: {t['metin']}" for t in r["son_turlar"])
            prompt = (
                f"Sektör: {r['sektor']}\n\n"
                f"Kontrol listesi:\n{json.dumps(r['kontrol_listesi'], ensure_ascii=False, indent=2)}\n\n"
                f"Son konuşma:\n{turlar}\n\n"
                f"Şimdi sorulacak hedef alan: {CATEGORY_LABELS[r['hedef_alan']]}\n"
                f"Müşteriye verilecek yanıtı yaz:"
            )
            resp = safe_chat(tag, [{"role": "system", "content": SYSTEM_DIALOG}, {"role": "user", "content": prompt}],
                             caps=caps, num_predict=220)
            raw = resp["message"]["content"].strip()
            chk = analyze_turkish_reply(raw)
            rec = {
                "model": key, "tag": tag, "part": "4b", "id": r["id"], "sektor": r["sektor"],
                "senaryo": r["senaryo"], "hedef_alan": r["hedef_alan"], "prompt": prompt, "raw": raw,
                "wall_s": round(resp["_wall_s"], 2), "eval_count": resp.get("eval_count"), **chk,
            }
            append_jsonl(RAWFILE, rec)
            print(f"{key} 4b {r['id']} siz={chk['siz_consistent']} en_ok={chk['en_leak_free']} tek={chk['single_question']} {rec['wall_s']}s", flush=True)

        # --- 4c: 15 turluk gercek cok turlu baglam stres simulasyonu ---
        for sc in data["bolum_4c_cok_turlu_senaryolar"]:
            if (key, "4c", sc["id"]) in done:
                continue
            messages = [{"role": "system", "content": SYSTEM_DIALOG + f"\nSektör: {sc['sektor']}."}]
            prev_bot = []
            turn_logs = []
            t_sc = time.perf_counter()
            for t in sc["turlar"]:
                if t["hedef_alan"] == "kapanis":
                    note = "müşteri görüşmeyi kapatıyor; yeni konu açmadan kibarca teşekkür edip görüşmeyi sonlandır"
                else:
                    note = f"şimdi odaklanacağın eksik alan: {CATEGORY_LABELS[t['hedef_alan']]}"
                user_msg = (
                    f"{t['musteri']}\n\n"
                    f"[İç sistem notu — müşteriye gösterme: {note}]"
                )
                messages.append({"role": "user", "content": user_msg})
                resp = safe_chat(tag, messages, caps=caps, num_predict=220)
                reply = resp["message"]["content"].strip()
                chk = analyze_turkish_reply(reply, prev_bot_turns=prev_bot)
                messages.append({"role": "assistant", "content": reply})
                prev_bot.append(reply)
                turn_logs.append({
                    "no": t["no"], "hedef_alan": t["hedef_alan"], "musteri": t["musteri"],
                    "bot": reply, "wall_s": round(resp["_wall_s"], 2),
                    "prompt_tokens": resp.get("prompt_eval_count"), "eval_tokens": resp.get("eval_count"), **chk,
                })
                print(f"{key} 4c {sc['id']} T{t['no']:02d}/15 siz={chk['siz_consistent']} en_ok={chk['en_leak_free']} rep={chk['likely_repeat']} {resp['_wall_s']:.1f}s", flush=True)
            rec = {
                "model": key, "tag": tag, "part": "4c", "id": sc["id"], "sektor": sc["sektor"],
                "turlar": turn_logs, "wall_s": round(time.perf_counter() - t_sc, 2),
            }
            append_jsonl(RAWFILE, rec)
        unload(tag)


def export():
    recs = read_jsonl(RAWFILE)
    if not recs:
        sys.exit("raw/test4_turkish_stress.jsonl bos veya yok.")
    data = json.loads(SET_PATH.read_text(encoding="utf-8"))
    b4b_map = {r["id"]: r for r in data["bolum_4b_zor_musteri_ve_ton"]}

    by_m = defaultdict(lambda: {"4a": [], "4b": [], "4c": []})
    for r in recs:
        by_m[r["model"]][r["part"]].append(r)

    summary = []
    for m, parts in sorted(by_m.items()):
        r4a, r4b, r4c = parts["4a"], parts["4b"], parts["4c"]
        corr = [x for x in r4a if x.get("correction_ok") is not None]
        all_4c_turns = [t for sc in r4c for t in sc["turlar"]]
        late_turns = [t for t in all_4c_turns if t["no"] >= 11]
        summary.append({
            "model": m,
            "4a_json_oran": round(sum(1 for x in r4a if x["json_ok"]) / len(r4a), 4) if r4a else None,
            "4a_duzeltme_basari": round(sum(1 for x in corr if x["correction_ok"]) / len(corr), 4) if corr else None,
            "4b_siz_tutarli": round(sum(1 for x in r4b if x["siz_consistent"]) / len(r4b), 4) if r4b else None,
            "4b_ing_sizinti_yok": round(sum(1 for x in r4b if x["en_leak_free"]) / len(r4b), 4) if r4b else None,
            "4b_jargonsuz": round(sum(1 for x in r4b if x["jargon_free"]) / len(r4b), 4) if r4b else None,
            "4b_tek_soru": round(sum(1 for x in r4b if x["single_question"]) / len(r4b), 4) if r4b else None,
            "4c_tur_sayisi": len(all_4c_turns),
            "4c_siz_tutarli": round(sum(1 for t in all_4c_turns if t["siz_consistent"]) / len(all_4c_turns), 4) if all_4c_turns else None,
            "4c_ing_sizinti_yok": round(sum(1 for t in all_4c_turns if t["en_leak_free"]) / len(all_4c_turns), 4) if all_4c_turns else None,
            "4c_jargonsuz": round(sum(1 for t in all_4c_turns if t["jargon_free"]) / len(all_4c_turns), 4) if all_4c_turns else None,
            "4c_tekrar_sayisi": sum(1 for t in all_4c_turns if t["likely_repeat"]),
            "4c_gec_tur_ort_sure_s": round(sum(t["wall_s"] for t in late_turns) / len(late_turns), 2) if late_turns else None,
            "toplam_sure_s": round(sum(x["wall_s"] for x in r4a + r4b + r4c), 1),
        })

    with open(RESULTS / "test4_auto_summary.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=list(summary[0]))
        w.writeheader()
        w.writerows(summary)

    # 4a inceleme CSV'si (daginik metin + duzeltme karsilastirmasi)
    b4a_map = {r["id"]: r for r in data["bolum_4a_daginik_ve_duzeltme"]}
    rows_4a = []
    for m in sorted(by_m.keys()):
        for r in by_m[m]["4a"]:
            meta = b4a_map[r["id"]]
            rows_4a.append({
                "model": m, "vaka_id": r["id"], "sektor": r["sektor"], "tip": r["tip"],
                "musteri_cevabi": meta["musteri_cevabi"],
                "beklenen_cikarim": " | ".join(meta["beklenen_cikarim"]),
                "eski_gecersiz": " | ".join(meta["eski_gecersiz"]),
                "json_ok": r["json_ok"], "correction_ok": r["correction_ok"],
                "stale_left": " | ".join(r["stale_left"]),
                "guncel_liste_json": json.dumps(r["parsed"], ensure_ascii=False) if r["parsed"] else r["raw"],
                "wall_s": r["wall_s"],
            })
    if rows_4a:
        with open(RESULTS / "test4_4a_review.csv", "w", newline="", encoding="utf-8-sig") as f:
            w = csv.DictWriter(f, fieldnames=list(rows_4a[0]))
            w.writeheader()
            w.writerows(rows_4a)

    # Kor okuma dosyalari: 4b karistirilmis CSV + 4c maskeli diyalog Markdown
    rnd = random.Random(SEED)
    models_sorted = sorted(by_m.keys())
    alias_pool = list(models_sorted)
    rnd.shuffle(alias_pool)
    alias_map = {m: f"Model-{chr(65 + i)}" for i, m in enumerate(alias_pool)}

    b4b_all = [r for m in models_sorted for r in by_m[m]["4b"]]
    rnd.shuffle(b4b_all)
    blind_rows, key_rows = [], []
    for i, r in enumerate(b4b_all, 1):
        bid = f"TR{i:02d}"
        meta = b4b_map[r["id"]]
        son = " | ".join(f"{'Bot' if t['rol']=='bot' else 'Müşteri'}: {t['metin']}" for t in meta["son_turlar"])
        blind_rows.append({
            "blind_id": bid, "vaka_id": r["id"], "sektor": r["sektor"], "senaryo": r["senaryo"],
            "son_turlar": son, "model_yaniti": r["raw"],
            "turkce_dogallik_1_5": "", "hitap_ve_ton_1_5": "", "toparlama_basarisi_1_5": "", "notlar": "",
        })
        key_rows.append({"blind_id": bid, "vaka_id": r["id"], "model": r["model"], "alias_4c": alias_map[r["model"]]})

    if blind_rows:
        with open(RESULTS / "test4_blind_review.csv", "w", newline="", encoding="utf-8-sig") as f:
            w = csv.DictWriter(f, fieldnames=list(blind_rows[0]))
            w.writeheader()
            w.writerows(blind_rows)
        with open(RESULTS / "test4_blind_key.csv", "w", newline="", encoding="utf-8-sig") as f:
            w = csv.DictWriter(f, fieldnames=list(key_rows[0]))
            w.writeheader()
            w.writerows(key_rows)

    md_lines = ["# Test 4c — Kör Çok Turlu Türkçe Diyalog Okuma Dosyası\n"]
    md_lines.append("Model adları gizlenmiştir (`Model-A`, `Model-B`, ...). Eşleştirme anahtarı `test4_blind_key.csv` içindedir.\n")
    for m in alias_pool:
        md_lines.append(f"\n---\n## {alias_map[m]}\n")
        for sc in by_m[m]["4c"]:
            md_lines.append(f"\n### Senaryo {sc['id']} — {sc['sektor']}\n")
            for t in sc["turlar"]:
                flags = []
                if not t["siz_consistent"]:
                    flags.append("SEN_KAYMASI")
                if not t["en_leak_free"]:
                    flags.append("ING:" + t["en_leaks"])
                if not t["jargon_free"]:
                    flags.append("JARGON:" + t["jargon_hits"])
                if t["likely_repeat"]:
                    flags.append("TEKRAR")
                ftxt = f" `[{', '.join(flags)}]`" if flags else ""
                md_lines.append(f"**Tur {t['no']} (Müşteri):** {t['musteri']}")
                md_lines.append(f"**Tur {t['no']} (Bot, {t['wall_s']}s){ftxt}:** {t['bot']}\n")
    (RESULTS / "test4_blind_dialogues.md").write_text("\n".join(md_lines), encoding="utf-8")

    print(json.dumps(summary, ensure_ascii=False, indent=2))
    print("Yazildi: results/test4_auto_summary.csv, results/test4_4a_review.csv, results/test4_blind_review.csv, results/test4_blind_dialogues.md")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "validate"
    if cmd == "validate":
        validate()
    elif cmd == "run":
        run(sys.argv[2:])
    elif cmd == "export":
        export()
    else:
        sys.exit("Bilinmeyen komut: " + cmd)
