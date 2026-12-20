"""Test 3d: User story + gizli gereksinim uretimi (3 transkript x 4 kosu).
Kosular: qwen35_9b (think=False), qwen35_9b (think=True), gemma4_e4b (think=False), gemma4_12b (think=False).
Kullanim:
  python test3_userstory.py run [kosu_adi ...]   # or: qwen35_9b_nothink qwen35_9b_think gemma4_e4b gemma4_12b
  python test3_userstory.py inspect              # sablon uyum + sure/token ozetini ve ham metinleri dokumler
"""
import csv
import json
import re
import sys
import time
from collections import defaultdict

from common import RAW, RESULTS, SEED, TESTSET, append_jsonl, chat, read_jsonl, resolve_models

RAWFILE = RAW / "test3d_userstory.jsonl"

RUN_SPECS = [
    ("qwen35_9b_nothink", "qwen35_9b", False, 8192, 4096),
    ("qwen35_9b_think", "qwen35_9b", True, 16384, 6144),
    ("gemma4_e4b", "gemma4_e4b", False, 8192, 4096),
    ("gemma4_12b", "gemma4_12b", False, 8192, 4096),
]

SYSTEM_PROMPT = (
    "Sen kıdemli bir Türk yazılım iş analistisin. Verilen müşteri görüşmesi transkriptini dikkatlice analiz ederek:\n"
    "1. '## User Story Listesi' başlığı altında görüşmede geçen tüm açık gereksinimleri kapsayan user story'ler yaz.\n"
    "   - Her user story KESİNLİKLE şu şablona uymalıdır:\n"
    "     Bir [aktör] olarak, [amaç] için [özellik] istiyorum.\n"
    "   - Her user story'nin hemen altında 'Kabul Kriterleri:' başlığıyla 2-4 somut ve test edilebilir madde yaz.\n"
    "   - Transkriptte dayanağı olmayan özellik, sayı veya dış sistem uydurma.\n"
    "2. '## Gizli Gereksinimler' başlığı altında müşterinin açıkça söylemediği ama bu sektör ve sistem bağlamında "
    "kritik olan gizli gereksinimleri (ör. KVKK/kişisel veri koruması, yetkilendirme, denetim kaydı, yedekleme, "
    "eşzamanlı kullanım/çakışma kontrolü, çevrimdışı çalışma, veri arşivleme vb.) madde madde ve kısa gerekçesiyle yaz.\n"
    "Doğal, akıcı ve hatasız Türkçe kullan."
)


def load_few_shot() -> str:
    fs = json.loads((TESTSET / "few_shot_user_story.json").read_text(encoding="utf-8"))
    parts = ["Örnek çıktı biçimi:\n\n## User Story Listesi"]
    for i, ex in enumerate(fs["ornekler"], 1):
        parts.append(f"\n### US-{i}\n{ex['story']}\nKabul Kriterleri:")
        for ac in ex["kabul_kriterleri"]:
            parts.append(f"- {ac}")
    parts.append("\n## Gizli Gereksinimler")
    for g in fs["gizli_gereksinimler_ornegi"]:
        parts.append(f"- {g}")
    return "\n".join(parts)


def build_user_prompt(tr: dict, few_shot_block: str) -> str:
    conv = "\n".join(
        f"Tur {t['no']} ({'Analist' if t['rol'] == 'bot' else 'Müşteri'}): {t['metin']}"
        for t in tr["turlar"]
    )
    return (
        f"{few_shot_block}\n\n"
        f"---\n\n"
        f"Şimdi aşağıdaki görüşme transkripti için aynı biçimde kapsamlı User Story Listesi ve "
        f"Gizli Gereksinimler üret.\n\n"
        f"Sektör: {tr['sektor']}\n\n"
        f"Görüşme Transkripti:\n{conv}"
    )


def analyze_template(text: str) -> dict:
    """User story sablon uyumunu ve gizli gereksinim bolumunun varligini olcer."""
    # Gizli gereksinimler bolumunu ayir
    m_hidden = re.search(r"(?:^|\n)#{1,3}\s*gizli\s+gereksinim.*", text, flags=re.I)
    if m_hidden:
        story_part = text[: m_hidden.start()]
        hidden_part = text[m_hidden.start() :]
    else:
        story_part = text
        hidden_part = ""

    # Strict template: "Bir ... olarak, ... için ... istiyorum."
    strict_pat = re.compile(r"Bir\s+.+?\s+olarak\s*,\s*.+?\s+için\s+.+?\s+istiyorum\.?", flags=re.I)
    # Story aday satirlari (US basliklari veya "Bir ... olarak" satirlari)
    us_headers = re.findall(r"(?:^|\n)\s*(?:#{2,4}\s*|\*{0,2})(?:US[- ]?\d+|User\s+Story\s*\d+|\d+\.)\b", story_part, flags=re.I)
    strict_matches = strict_pat.findall(story_part)
    loose_matches = re.findall(r"Bir\s+.+?\s+olarak.+?istiyorum\.?", story_part, flags=re.I)
    ac_blocks = re.findall(r"Kabul\s+Kriterleri\s*:", story_part, flags=re.I)
    hidden_bullets = re.findall(r"(?:^|\n)\s*(?:[-*•]|\d+[.)])\s+\S+", hidden_part)

    total_stories = max(len(loose_matches), len(strict_matches), len(ac_blocks))
    return {
        "n_stories_est": total_stories,
        "n_strict_template": len(strict_matches),
        "n_loose_template": len(loose_matches),
        "n_us_headers": len(us_headers),
        "n_ac_blocks": len(ac_blocks),
        "has_hidden_section": bool(m_hidden),
        "n_hidden_items": len(hidden_bullets),
        "strict_template_rate": round(len(strict_matches) / total_stories, 4) if total_stories else 0.0,
    }


def run(selected):
    models = resolve_models()
    tr_files = sorted(TESTSET.glob("transkript_*.json"))
    few_shot_block = load_few_shot()
    done = {(r["run_name"], r["transcript_id"]) for r in read_jsonl(RAWFILE)}

    for run_name, model_key, think, ctx, num_pred in RUN_SPECS:
        if selected and run_name not in selected and model_key not in selected:
            continue
        if model_key not in models:
            print("atlandi (kurulu degil):", model_key)
            continue
        tag = models[model_key]
        t0 = time.perf_counter()
        for tf in tr_files:
            tr = json.loads(tf.read_text(encoding="utf-8"))
            if (run_name, tr["id"]) in done:
                continue
            prompt = build_user_prompt(tr, few_shot_block)
            resp = chat(
                tag,
                [{"role": "system", "content": SYSTEM_PROMPT}, {"role": "user", "content": prompt}],
                think=think,
                num_ctx=ctx,
                temperature=0.0,
                seed=SEED,
                num_predict=num_pred,
            )
            msg = resp["message"]
            raw = msg["content"]
            tpl = analyze_template(raw)
            rec = {
                "run_name": run_name,
                "model": model_key,
                "tag": tag,
                "think": think,
                "num_ctx": ctx,
                "transcript_id": tr["id"],
                "sektor": tr["sektor"],
                "prompt": prompt,
                "raw": raw,
                "thinking": msg.get("thinking") or "",
                "wall_s": resp["_wall_s"],
                "prompt_eval_count": resp.get("prompt_eval_count"),
                "eval_count": resp.get("eval_count"),
                "done_reason": resp.get("done_reason"),
                **tpl,
            }
            append_jsonl(RAWFILE, rec)
            print(
                f"{run_name} {tr['id']} stories={tpl['n_stories_est']} strict={tpl['strict_template_rate']} "
                f"hidden={tpl['n_hidden_items']} tok={rec['eval_count']} done={rec['done_reason']} {resp['_wall_s']:.1f}s",
                flush=True,
            )
        print(f"Bitti: {run_name} ({time.perf_counter() - t0:.1f}s)", flush=True)


def inspect():
    recs = read_jsonl(RAWFILE)
    if not recs:
        sys.exit("raw/test3d_userstory.jsonl bos veya yok.")
    out_dir = RESULTS / "test3d_outputs"
    out_dir.mkdir(exist_ok=True)
    rows = []
    for r in recs:
        fname = out_dir / f"{r['run_name']}_{r['transcript_id']}.md"
        fname.write_text(r["raw"], encoding="utf-8")
        rows.append({
            "run_name": r["run_name"],
            "model": r["model"],
            "think": r["think"],
            "transcript_id": r["transcript_id"],
            "n_stories_est": r["n_stories_est"],
            "n_strict_template": r["n_strict_template"],
            "strict_template_rate": r["strict_template_rate"],
            "n_ac_blocks": r["n_ac_blocks"],
            "has_hidden_section": r["has_hidden_section"],
            "n_hidden_items": r["n_hidden_items"],
            "prompt_tokens": r.get("prompt_eval_count"),
            "eval_tokens": r.get("eval_count"),
            "thinking_chars": len(r.get("thinking") or ""),
            "done_reason": r.get("done_reason"),
            "wall_s": round(r["wall_s"], 1),
        })
    with open(RESULTS / "test3d_auto.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print(json.dumps(rows, ensure_ascii=False, indent=2))
    print("Metinler yazildi:", out_dir)


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "run"
    if cmd == "run":
        run(sys.argv[2:])
    elif cmd == "inspect":
        inspect()
    else:
        sys.exit("Bilinmeyen komut: " + cmd)
