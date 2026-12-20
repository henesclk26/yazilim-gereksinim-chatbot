"""Test 3d Hiz Optimizasyonu (30-60 sn hedefi): 3 transkript x 3 hizli mimari.
Mimariler (hepsi num_ctx=8192 -> %100 GPU):
  1. gemma4_e4b_json        : Tek cagri, JSON semasi (user_stories + gizli_gereksinimler), think=False
  2. qwen35_9b_json_nothink : Tek cagri, JSON semasi (user_stories + gizli_gereksinimler), think=False
  3. qwen35_9b_twostage     : Asama 1 (think=False JSON user_stories) + Asama 2 (think=True kisa butceli gizli_gereksinimler)

Kullanim:
  python test3d_fast.py run [mimari ...]
  python test3d_fast.py inspect
"""
import csv
import json
import re
import sys
import time

from common import RAW, RESULTS, SEED, TESTSET, append_jsonl, chat, read_jsonl, resolve_models

RAWFILE = RAW / "test3d_fast.jsonl"

STORY_ITEM_SCHEMA = {
    "type": "object",
    "properties": {
        "aktor": {"type": "string"},
        "amac": {"type": "string"},
        "ozellik": {"type": "string"},
        "kabul_kriterleri": {"type": "array", "items": {"type": "string"}},
    },
    "required": ["aktor", "amac", "ozellik", "kabul_kriterleri"],
}

HIDDEN_ITEM_SCHEMA = {
    "type": "object",
    "properties": {
        "baslik": {"type": "string"},
        "aciklama": {"type": "string"},
    },
    "required": ["baslik", "aciklama"],
}

FULL_SCHEMA = {
    "type": "object",
    "properties": {
        "user_stories": {"type": "array", "items": STORY_ITEM_SCHEMA},
        "gizli_gereksinimler": {"type": "array", "items": HIDDEN_ITEM_SCHEMA},
    },
    "required": ["user_stories", "gizli_gereksinimler"],
}

STORIES_ONLY_SCHEMA = {
    "type": "object",
    "properties": {
        "user_stories": {"type": "array", "items": STORY_ITEM_SCHEMA},
    },
    "required": ["user_stories"],
}

SYSTEM_FULL = (
    "Sen kıdemli bir Türk yazılım iş analistisin. Verilen görüşme transkriptini analiz edip yalnızca "
    "geçerli JSON üret.\n\n"
    "1. user_stories: Transkriptteki TÜM açık gereksinimleri (aktörler, iş akışları, veriler, iş kuralları, "
    "sayısal değerler, entegrasyonlar, mobil/eşzamanlı kullanım) kapsayan 8-12 user story yaz.\n"
    "   - 'aktor': Sadece insan/rol adı (ör. 'hasta', 'sekreter', 'öğretmen'). ASLA 'sistem' yazma.\n"
    "   - 'amac': 'için' kelimesi olmadan amaç ifadesi (ör. 'iade tarihini unutmamak').\n"
    "   - 'ozellik': 'istiyorum' kelimesi olmadan istenen özellik (ör. 'SMS ile hatırlatma almak').\n"
    "   - 'kabul_kriterleri': Transkriptteki kesin sayılara, kurallara ve entegrasyon adlarına sadık 2-3 somut madde.\n"
    "   - KESİN KURAL: Transkriptte olmayan sayı, özellik veya dış araç UYDURMA; mevcut eski araçları (WhatsApp/Excel) "
    "yeni özellik gibi yazma.\n"
    "2. gizli_gereksinimler: Müşterinin açıkça söylemediği ama bu sektör ve sistemde kritik olan 6 gizli gereksinim "
    "(KVKK/kişisel veri, rol bazlı yetkilendirme, denetim kaydı/audit log, düzenli yedekleme, eşzamanlılık/çakışma kontrolü, "
    "ve transkripte özgü riskler: çevrimdışı mod, versiyonlama, hesap/link güvenliği, yıl sonu devri vb.).\n"
    "Doğal ve hatasız Türkçe kullan."
)

SYSTEM_STORIES_ONLY = (
    "Sen kıdemli bir Türk yazılım iş analistisin. Verilen görüşme transkriptindeki TÜM açık gereksinimleri "
    "(tüm aktörler, iş akışları, veriler, iş kuralları, kesin sayılar, dış entegrasyon adları, mobil/eşzamanlı kullanım) "
    "kapsayan 8-12 user story'yi yalnızca geçerli JSON olarak üret.\n"
    "- 'aktor': Sadece transkriptte geçen insan/rol adı (ASLA 'sistem' yazma).\n"
    "- 'amac': 'için' kelimesi olmadan amaç ifadesi.\n"
    "- 'ozellik': 'istiyorum' kelimesi olmadan istenen özellik.\n"
    "- 'kabul_kriterleri': Transkriptteki kesin sayılara (gün, dakika, yüzde, taksit, eşzamanlı kullanıcı) ve "
    "entegrasyon adlarına (Dentsoft, Paraşüt, Mobiliz, Mikro, e-Okul, iyzico, SMS vb. — hangisi metinde geçiyorsa) "
    "birebir sadık 2-3 somut madde.\n"
    "- KESİN KURAL: Transkriptte olmayan özellik, sayı veya araç UYDURMA; rol karmaşası yapma (kim hangi işi yapıyorsa "
    "ona yaz). Doğal ve hatasız Türkçe kullan."
)

SYSTEM_HIDDEN_THINK = (
    "Sen kıdemli bir Türk yazılım mimarı ve iş analistisin. Verilen görüşme transkriptinde müşterinin AÇIKÇA SÖYLEMEDİĞİ "
    "ama bu sistemin gerçek hayatta sorunsuz ve yasal çalışması için kritik olan tam 6 gizli gereksinim belirle.\n"
    "Kısa ve öz düşün (uzatma, en fazla birkaç kısa maddeyle karar ver). Sonra doğrudan şu markdown biçiminde yaz:\n"
    "## Gizli Gereksinimler\n"
    "- **Başlık:** Somut gereksinim ve transkriptteki hangi bilgiye dayandığı.\n\n"
    "Özellikle transkriptteki ipuçlarına göre şunları değerlendir: KVKK/hassas veri, erişim/değişiklik denetim kaydı (audit log), "
    "yedekleme/yasal arşiv, eşzamanlı kullanım/çakışma kilidi, rol bazlı yetkilendirme, hesap/doğrulama/link güvenliği, "
    "çevrimdışı çalışma/senkronizasyon, fiyat/dönem sürümleme ve devir."
)

FEW_SHOT_JSON_FULL = json.dumps({
    "user_stories": [
        {
            "aktor": "üye",
            "amac": "ödünç aldığım kitabın iade tarihini unutmamak",
            "ozellik": "iade tarihi yaklaşınca SMS ile hatırlatma almak",
            "kabul_kriterleri": [
                "İade tarihinden 2 gün önce üyeye SMS gönderilir.",
                "Üye, hatırlatma tercihini profilinden kapatabilir.",
            ],
        },
        {
            "aktor": "resepsiyon görevlisi",
            "amac": "misafir giriş yaparken zaman kaybetmemek",
            "ozellik": "rezervasyonu kimlik numarasıyla bulup tek ekrandan onaylamak",
            "kabul_kriterleri": [
                "Rezervasyon, kimlik numarası veya rezervasyon koduyla aranabilir.",
                "Giriş onaylandığında oda durumu otomatik olarak 'dolu' olur.",
            ],
        },
    ],
    "gizli_gereksinimler": [
        {
            "baslik": "KVKK ve Kişisel Veri Güvenliği",
            "aciklama": "Kişisel veriler (kimlik numarası, telefon) KVKK'ya uygun şekilde şifrelenerek saklanmalı ve yalnızca yetkili kullanıcılar görmelidir.",
        },
        {
            "baslik": "Düzenli Yedekleme",
            "aciklama": "Sistem rezervasyon ve ödünç verilerini veri kaybına karşı düzenli olarak yedeklemelidir.",
        },
    ],
}, ensure_ascii=False, indent=2)

FEW_SHOT_JSON_STORIES = json.dumps(
    {"user_stories": json.loads(FEW_SHOT_JSON_FULL)["user_stories"]},
    ensure_ascii=False,
    indent=2,
)


def fmt_conv(tr: dict) -> str:
    return "\n".join(
        f"Tur {t['no']} ({'Analist' if t['rol'] == 'bot' else 'Müşteri'}): {t['metin']}"
        for t in tr["turlar"]
    )


def render_story(s: dict) -> str:
    aktor = re.sub(r"^bir\s+", "", s["aktor"].strip(), flags=re.I)
    aktor = re.sub(r"\s+olarak\s*,?$", "", aktor, flags=re.I)
    amac = re.sub(r"\s+için\s*,?$", "", s["amac"].strip(), flags=re.I)
    ozellik = re.sub(r"\s+istiyorum\.?$", "", s["ozellik"].strip(), flags=re.I)
    return f"Bir {aktor} olarak, {amac} için {ozellik} istiyorum."


def render_markdown(stories: list, hidden_items=None, hidden_md: str = "") -> str:
    lines = ["## User Story Listesi"]
    for i, s in enumerate(stories, 1):
        lines.append(f"\n### US-{i}")
        lines.append(render_story(s))
        lines.append("Kabul Kriterleri:")
        for ac in s.get("kabul_kriterleri", []):
            lines.append(f"- {ac.strip()}")
    if hidden_items is not None:
        lines.append("\n## Gizli Gereksinimler")
        for g in hidden_items:
            lines.append(f"- **{g['baslik'].strip()}:** {g['aciklama'].strip()}")
    elif hidden_md:
        lines.append("")
        lines.append(hidden_md.strip())
    return "\n".join(lines) + "\n"


def check_template(md: str) -> dict:
    m_h = re.search(r"(?:^|\n)#{1,3}\s*gizli\s+gereksinim.*", md, flags=re.I)
    sp = md[: m_h.start()] if m_h else md
    hp = md[m_h.start() :] if m_h else ""
    strict = re.findall(r"Bir\s+.+?\s+olarak\s*,\s*.+?\s+için\s+.+?\s+istiyorum\.?", sp, flags=re.I)
    ac = re.findall(r"Kabul\s+Kriterleri\s*:", sp, flags=re.I)
    hb = re.findall(r"(?:^|\n)\s*(?:[-*•]|\d+[.)])\s+\S+", hp)
    n = max(len(strict), len(ac))
    return {
        "n_stories": n,
        "n_strict_template": len(strict),
        "strict_template_rate": round(len(strict) / n, 4) if n else 0.0,
        "n_hidden": len(hb),
    }


def run(selected):
    models = resolve_models()
    tr_files = sorted(TESTSET.glob("transkript_*.json"))
    done = {(r["arch"], r["transcript_id"]) for r in read_jsonl(RAWFILE)}
    archs = selected or ["gemma4_e4b_json", "qwen35_9b_json_nothink", "qwen35_9b_twostage"]

    for arch in archs:
        t_arch = time.perf_counter()
        for tf in tr_files:
            tr = json.loads(tf.read_text(encoding="utf-8"))
            if (arch, tr["id"]) in done:
                continue
            conv = fmt_conv(tr)

            if arch in ("gemma4_e4b_json", "qwen35_9b_json_nothink"):
                mkey = "gemma4_e4b" if arch == "gemma4_e4b_json" else "qwen35_9b"
                tag = models[mkey]
                prompt = (
                    f"Örnek çıktı (farklı sektör):\n{FEW_SHOT_JSON_FULL}\n\n"
                    f"Sektör: {tr['sektor']}\n\nGörüşme Transkripti:\n{conv}"
                )
                resp = chat(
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
                obj = json.loads(raw)
                md = render_markdown(obj["user_stories"], hidden_items=obj["gizli_gereksinimler"])
                tpl = check_template(md)
                rec = {
                    "arch": arch,
                    "model": mkey,
                    "transcript_id": tr["id"],
                    "sektor": tr["sektor"],
                    "stage1_wall_s": round(resp["_wall_s"], 2),
                    "stage2_wall_s": 0.0,
                    "total_wall_s": round(resp["_wall_s"], 2),
                    "load_s": round((resp.get("load_duration") or 0) / 1e9, 2),
                    "eval_tokens": resp.get("eval_count") or 0,
                    "stage1_tokens": resp.get("eval_count") or 0,
                    "stage2_tokens": 0,
                    "thinking_chars": 0,
                    "done_reason": resp.get("done_reason"),
                    "rendered_md": md,
                    "raw_stage1": raw,
                    **tpl,
                }
            elif arch == "qwen35_9b_twostage":
                tag = models["qwen35_9b"]
                p1 = (
                    f"Örnek çıktı (farklı sektör):\n{FEW_SHOT_JSON_STORIES}\n\n"
                    f"Sektör: {tr['sektor']}\n\nGörüşme Transkripti:\n{conv}"
                )
                r1 = chat(
                    tag,
                    [{"role": "system", "content": SYSTEM_STORIES_ONLY}, {"role": "user", "content": p1}],
                    think=False,
                    fmt=STORIES_ONLY_SCHEMA,
                    num_ctx=8192,
                    temperature=0.0,
                    seed=SEED,
                    num_predict=2048,
                )
                obj1 = json.loads(r1["message"]["content"])

                p2 = f"Sektör: {tr['sektor']}\n\nGörüşme Transkripti:\n{conv}"
                r2 = chat(
                    tag,
                    [{"role": "system", "content": SYSTEM_HIDDEN_THINK}, {"role": "user", "content": p2}],
                    think=True,
                    num_ctx=8192,
                    temperature=0.0,
                    seed=SEED,
                    num_predict=2048,
                )
                h_md = r2["message"]["content"]
                md = render_markdown(obj1["user_stories"], hidden_md=h_md)
                tpl = check_template(md)
                rec = {
                    "arch": arch,
                    "model": "qwen35_9b",
                    "transcript_id": tr["id"],
                    "sektor": tr["sektor"],
                    "stage1_wall_s": round(r1["_wall_s"], 2),
                    "stage2_wall_s": round(r2["_wall_s"], 2),
                    "total_wall_s": round(r1["_wall_s"] + r2["_wall_s"], 2),
                    "load_s": round(((r1.get("load_duration") or 0) + (r2.get("load_duration") or 0)) / 1e9, 2),
                    "eval_tokens": (r1.get("eval_count") or 0) + (r2.get("eval_count") or 0),
                    "stage1_tokens": r1.get("eval_count") or 0,
                    "stage2_tokens": r2.get("eval_count") or 0,
                    "thinking_chars": len(r2["message"].get("thinking") or ""),
                    "done_reason": f"{r1.get('done_reason')}/{r2.get('done_reason')}",
                    "rendered_md": md,
                    "raw_stage1": r1["message"]["content"],
                    "raw_stage2": h_md,
                    "thinking": r2["message"].get("thinking") or "",
                    **tpl,
                }
            else:
                sys.exit("Bilinmeyen mimari: " + arch)

            append_jsonl(RAWFILE, rec)
            print(
                f"{arch} {tr['id']} s1={rec['stage1_wall_s']:.1f}s s2={rec['stage2_wall_s']:.1f}s "
                f"tot={rec['total_wall_s']:.1f}s (load={rec['load_s']:.1f}s) "
                f"stories={rec['n_stories']} strict={rec['strict_template_rate']} hidden={rec['n_hidden']} "
                f"tok={rec['eval_tokens']} done={rec['done_reason']}",
                flush=True,
            )
        print(f"Bitti: {arch} ({time.perf_counter() - t_arch:.1f}s)", flush=True)


def inspect():
    recs = read_jsonl(RAWFILE)
    if not recs:
        sys.exit("raw/test3d_fast.jsonl bos veya yok.")
    out_dir = RESULTS / "test3d_fast_outputs"
    out_dir.mkdir(exist_ok=True)
    rows = []
    for r in recs:
        (out_dir / f"{r['arch']}_{r['transcript_id']}.md").write_text(r["rendered_md"], encoding="utf-8")
        rows.append({
            "arch": r["arch"],
            "transcript_id": r["transcript_id"],
            "n_stories": r["n_stories"],
            "strict_template_rate": r["strict_template_rate"],
            "n_hidden": r["n_hidden"],
            "stage1_wall_s": r["stage1_wall_s"],
            "stage2_wall_s": r["stage2_wall_s"],
            "total_wall_s": r["total_wall_s"],
            "load_s": r["load_s"],
            "warm_wall_s": round(r["total_wall_s"] - r["load_s"], 2),
            "eval_tokens": r["eval_tokens"],
            "stage1_tokens": r["stage1_tokens"],
            "stage2_tokens": r["stage2_tokens"],
            "thinking_chars": r["thinking_chars"],
            "done_reason": r["done_reason"],
        })
    with open(RESULTS / "test3d_fast_auto.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print(json.dumps(rows, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "run"
    if cmd == "run":
        run(sys.argv[2:])
    elif cmd == "inspect":
        inspect()
    else:
        sys.exit("Bilinmeyen komut: " + cmd)
