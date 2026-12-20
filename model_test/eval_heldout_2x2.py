"""Dondurulmus kodla (report_pipeline.py degistirilmeden) 2x2 faktoriyel held-out dogrulama kosusu.

Mevcut raw/heldout_ablation.jsonl dosyalarina DOKUNMADAN, SHA-256 muhurlu H01-H06 uzerinde
eksik kollari tek sabit kod hash'i (ff7cee75...) ile olcer:
  1. baseline_think       : Duz statik JSON + think=True (4 katman YOK) — H01..H06
  2. verified_fast        : 4 katmanli motor + think=False (arayuz varsayilani) — H01..H06
  3. verified_deep_uniform: 4 katmanli motor + think=True + num_predict=None — H01..H03
                            (H04..H06 zaten num_predict=None ile calismisti; boylece 6 sektor esitlenir)

Ciktilar:
  - raw/heldout_2x2_validation.jsonl
  - results/heldout_2x2_auto.csv (tum 4 kol x 6 sektor = 24 satir birlesik otomatik metrik)
  - results/heldout_2x2_outputs/{H01..H06}_{arm}.md
"""
from __future__ import annotations

import csv
import datetime
import hashlib
import json
import re
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from app.core.models import (
    Checklist,
    EvidenceMatch,
    HiddenRequirement,
    PipelineTelemetry,
    ReportResult,
    UserStory,
)
from app.core.ollama_client import OllamaClient
from app.core.report_pipeline import (
    ReportPipeline,
    format_transcript,
    render_verified_markdown,
)
from app.core.text_utils import clean_story_fields, is_tautology, render_story_sentence, tr_ascii_fold

MODEL_TEST = ROOT / "model_test"
HELDOUT = MODEL_TEST / "testset_heldout"
MANIFEST = HELDOUT / "SEAL_MANIFEST.json"
ORIG_RAW = MODEL_TEST / "raw" / "heldout_ablation.jsonl"
VAL_RAW = MODEL_TEST / "raw" / "heldout_2x2_validation.jsonl"
RESULTS = MODEL_TEST / "results"
OUTDIR = RESULTS / "heldout_2x2_outputs"
OUTDIR.mkdir(parents=True, exist_ok=True)


def sha256_file(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def verify_seal() -> dict:
    if not MANIFEST.exists():
        sys.exit("HATA: SEAL_MANIFEST.json bulunamadi.")
    saved = json.loads(MANIFEST.read_text(encoding="utf-8"))
    for fname, info in saved["files"].items():
        fp = HELDOUT / fname
        if not fp.exists() or sha256_file(fp) != info["sha256"]:
            sys.exit(f"HATA: Muhurlu dosya degismis veya eksik: {fname}")
    print("SHA-256 muhur dogrulandi (6 dosya degistirilmemis).", flush=True)
    return saved


def read_jsonl(p: Path) -> list[dict]:
    if not p.exists():
        return []
    return [json.loads(ln) for ln in p.read_text(encoding="utf-8").splitlines() if ln.strip()]


def append_jsonl(p: Path, obj: dict) -> None:
    p.parent.mkdir(parents=True, exist_ok=True)
    with open(p, "a", encoding="utf-8") as f:
        f.write(json.dumps(obj, ensure_ascii=False) + "\n")


def generate_baseline_think_report(client: OllamaClient, model: str, sektor: str, turns: list[dict], num_ctx: int = 8192) -> tuple[ReportResult, bool]:
    """generate_baseline_report ile birebir ayni prompt ve sema, yalnizca think=True, num_predict=None."""
    t_start = time.perf_counter()
    conv_text = format_transcript(turns)
    base_schema = {
        "type": "object",
        "properties": {
            "user_stories": {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "aktor": {"type": "string"},
                        "amac": {"type": "string"},
                        "ozellik": {"type": "string"},
                        "kabul_kriterleri": {"type": "array", "items": {"type": "string"}},
                    },
                    "required": ["aktor", "amac", "ozellik", "kabul_kriterleri"],
                },
            },
            "gizli_gereksinimler": {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "baslik": {"type": "string"},
                        "aciklama": {"type": "string"},
                    },
                    "required": ["baslik", "aciklama"],
                },
            },
        },
        "required": ["user_stories", "gizli_gereksinimler"],
    }
    base_sys = (
        "Sen kıdemli bir Türk yazılım iş analistisin. Verilen görüşme transkriptini analiz edip yalnızca "
        "geçerli JSON üret.\n\n"
        "1. user_stories: Transkriptteki TÜM açık gereksinimleri (aktörler, iş akışları, veriler, iş kuralları, "
        "sayısal değerler, entegrasyonlar, mobil/eşzamanlı kullanım) kapsayan 8-12 user story yaz.\n"
        "   - 'aktor': Sadece insan/rol adı (ör. 'hasta', 'sekreter', 'öğretmen'). ASLA 'sistem' yazma.\n"
        "   - 'amac': 'için' kelimesi olmadan amaç ifadesi.\n"
        "   - 'ozellik': 'istiyorum' kelimesi olmadan istenen özellik.\n"
        "   - 'kabul_kriterleri': Transkriptteki kesin sayılara, kurallara ve entegrasyon adlarına sadık 2-3 somut madde.\n"
        "   - KESİN KURAL: Transkriptte olmayan sayı, özellik veya dış araç UYDURMA; mevcut eski araçları (WhatsApp/Excel) "
        "yeni özellik gibi yazma.\n"
        "2. gizli_gereksinimler: Müşterinin açıkça söylemediği ama bu sektör ve sistemde kritik olan 6 gizli gereksinim.\n"
        "Doğal ve hatasız Türkçe kullan."
    )
    base_few_shot = json.dumps(
        {
            "user_stories": [
                {
                    "aktor": "üye",
                    "amac": "ödünç aldığım kitabın iade tarihini kaçırmamak",
                    "ozellik": "iade tarihinden önce otomatik SMS hatırlatması almak",
                    "kabul_kriterleri": ["İade tarihinden 2 gün önce üyeye SMS gönderilir."],
                }
            ],
            "gizli_gereksinimler": [
                {
                    "baslik": "KVKK ve Kişisel Veri Güvenliği",
                    "aciklama": "Kişisel veriler KVKK'ya uygun şifrelenerek saklanmalıdır.",
                }
            ],
        },
        ensure_ascii=False,
        indent=2,
    )
    user_msg = (
        f"Aşağıda gerçek bir müşteri görüşmesinin tam transkripti var.\n"
        f"Sektör: {sektor}\n\n"
        f"Örnek JSON çıktısı:\n{base_few_shot}\n\n"
        f"---\nGörüşme Transkripti:\n{conv_text}\n---\n\n"
        f"Yukarıdaki görüşme için tüm açık gereksinimleri kapsayan user story'leri ve "
        f"6 gizli gereksinimi yalnızca geçerli JSON olarak üret:"
    )
    msgs = [
        {"role": "system", "content": base_sys},
        {"role": "user", "content": user_msg},
    ]
    fallback = False
    resp = client.chat(msgs, model=model, think=True, fmt=base_schema, num_ctx=num_ctx, num_predict=None)
    raw_content = (resp.get("message") or {}).get("content", "")
    try:
        parsed = json.loads(raw_content)
    except json.JSONDecodeError:
        fallback = True
        resp = client.chat(msgs, model=model, think=False, fmt=base_schema, num_ctx=num_ctx, num_predict=3072)
        parsed = json.loads((resp.get("message") or {}).get("content", "{}"))

    wall_s = round(time.perf_counter() - t_start, 2)
    load_s = round(float(resp.get("load_duration", 0)) / 1e9, 2)
    eval_toks = int(resp.get("eval_count") or 0)

    stories: list[UserStory] = []
    for idx, rs in enumerate(parsed.get("user_stories") or [], 1):
        a, m, o = clean_story_fields(rs.get("aktor", ""), rs.get("amac", ""), rs.get("ozellik", ""))
        acs = [str(x).strip() for x in (rs.get("kabul_kriterleri") or []) if str(x).strip()]
        stories.append(
            UserStory(
                id=f"US-{idx}",
                aktor=a,
                amac=m,
                ozellik=o,
                cumle=render_story_sentence(a, m, o),
                kabul_kriterleri=acs,
                kanit=EvidenceMatch(kanit="", dogrulandi=False, skor=0.0, eslesen_rol="none"),
            )
        )

    hidden = [
        HiddenRequirement(
            id=f"GR-{idx}",
            baslik=str(g.get("baslik") or "").strip(),
            aciklama=str(g.get("aciklama") or "").strip(),
            tetikleyici_kural="baseline_think_serbest",
        )
        for idx, g in enumerate(parsed.get("gizli_gereksinimler") or [], 1)
    ]

    md = render_verified_markdown(stories, hidden, include_evidence=False)
    tel = PipelineTelemetry(
        model=model,
        think=not fallback,
        total_wall_s=wall_s,
        initial_wall_s=wall_s,
        load_s=load_s,
        eval_tokens_total=eval_toks,
    )
    return ReportResult(user_stories=stories, gizli_gereksinimler=hidden, markdown=md, telemetry=tel), fallback


def auto_metrics(doc: dict, res: ReportResult) -> dict:
    stories_text = "\n".join(s.cumle + " " + " ".join(s.kabul_kriterleri) for s in res.user_stories)
    stories_fold = tr_ascii_fold(stories_text)
    full_md = res.markdown

    strict = re.findall(r"Bir\s+.+?\s+olarak\s*,\s*.+?\s+için\s+.+?\s+istiyorum\.?", full_md, flags=re.I)
    n_st = len(res.user_stories)
    bir_sistem = len(re.findall(r"bir\s+sistem\s+olarak", full_md, flags=re.I))
    taut_rem = sum(1 for s in res.user_stories if is_tautology(s.amac, s.ozellik)[0])
    stale_hits = [x for x in doc["tuzaklar"]["eski_gecersiz"] if tr_ascii_fold(x) in stories_fold]

    t = res.telemetry
    return {
        "n_stories": n_st,
        "n_hidden": len(res.gizli_gereksinimler),
        "strict_template_rate": round(len(strict) / n_st, 4) if n_st else 0.0,
        "bir_sistem_olarak": bir_sistem,
        "tautology_remaining": taut_rem,
        "tautology_fixes": t.tautology_fixes,
        "stale_rule_hits": "; ".join(stale_hits),
        "stale_rule_clean": len(stale_hits) == 0,
        "coverage_calls": t.coverage_calls,
        "coverage_added": t.coverage_added_stories,
        "initial_missing_n": len(t.initial_missing_items),
        "remaining_missing_n": len(t.remaining_missing_items),
        "verified_stories": t.verified_story_count,
        "unverified_stories": t.unverified_story_count,
        "fired_triggers_n": len(t.fired_hidden_triggers),
        "total_wall_s": t.total_wall_s,
        "initial_wall_s": t.initial_wall_s,
        "load_s": t.load_s,
        "eval_tokens_total": t.eval_tokens_total,
    }


def run() -> None:
    verify_seal()
    client = OllamaClient()
    if not client.is_alive():
        sys.exit("Ollama sunucusu (127.0.0.1:11434) calismiyor.")

    pipeline_sha = sha256_file(ROOT / "app" / "core" / "report_pipeline.py")
    print(f"Dondurulmus report_pipeline.py SHA-256: {pipeline_sha}", flush=True)
    pipe = ReportPipeline(client, max_coverage_calls=2)
    done = {(r["id"], r["arm"]) for r in read_jsonl(VAL_RAW)}

    # Sicak model on yuklemesi
    print("Model isitiliyor (gemma4:e4b-it-qat)...", flush=True)
    client.warmup(num_ctx=8192, keep_alive="30m")

    files = sorted(HELDOUT.glob("heldout_*.json"))
    for fp in files:
        doc = json.loads(fp.read_text(encoding="utf-8"))
        hid = doc["id"]
        sektor = doc["sektor"]
        turns = doc["turlar"]
        kl = Checklist.from_dict(doc["kontrol_listesi"])

        # 1. Baseline think=True (H01..H06)
        if (hid, "baseline_think") not in done:
            print(f"\n=== [{hid}] BASELINE think=True ({sektor}) ===", flush=True)
            res_bt, fb = generate_baseline_think_report(client, pipe.model, sektor, turns, num_ctx=pipe.num_ctx)
            m_bt = auto_metrics(doc, res_bt)
            rec = {
                "id": hid,
                "arm": "baseline_think",
                "sektor": sektor,
                "pipeline_sha256": pipeline_sha,
                "timestamp_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
                "think": True,
                "fallback_used": fb,
                **m_bt,
                "report": res_bt.to_dict(),
            }
            append_jsonl(VAL_RAW, rec)
            print(json.dumps({"id": hid, "arm": "baseline_think", "fb": fb, **m_bt}, ensure_ascii=False), flush=True)

        # 2. Verified Fast: think=False + 4 katman (H01..H06)
        if (hid, "verified_fast") not in done:
            print(f"\n=== [{hid}] VERIFIED_FAST think=False+4katman ({sektor}) ===", flush=True)
            res_vf = pipe.generate_verified_report(sektor, turns, kl, think=False)
            m_vf = auto_metrics(doc, res_vf)
            rec = {
                "id": hid,
                "arm": "verified_fast",
                "sektor": sektor,
                "pipeline_sha256": pipeline_sha,
                "timestamp_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
                "think": False,
                **m_vf,
                "report": res_vf.to_dict(),
            }
            append_jsonl(VAL_RAW, rec)
            print(json.dumps({"id": hid, "arm": "verified_fast", **m_vf}, ensure_ascii=False), flush=True)

        # 3. Verified Deep (num_predict=None esitleme) — yalnizca H01..H03 (H04..H06 zaten num_predict=None idi)
        if hid in ("H01", "H02", "H03") and (hid, "verified_deep_uniform") not in done:
            print(f"\n=== [{hid}] VERIFIED_DEEP uniform num_predict=None ({sektor}) ===", flush=True)
            res_vd = pipe.generate_verified_report(sektor, turns, kl, think=True)
            m_vd = auto_metrics(doc, res_vd)
            rec = {
                "id": hid,
                "arm": "verified_deep_uniform",
                "sektor": sektor,
                "pipeline_sha256": pipeline_sha,
                "timestamp_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
                "think": True,
                **m_vd,
                "report": res_vd.to_dict(),
            }
            append_jsonl(VAL_RAW, rec)
            print(json.dumps({"id": hid, "arm": "verified_deep_uniform", **m_vd}, ensure_ascii=False), flush=True)

    client.unload()
    export()


def export() -> None:
    orig = read_jsonl(ORIG_RAW)
    val = read_jsonl(VAL_RAW)

    # 4 kolu birlestir (H01-H03 icin uniform verified_deep varsa onu, H04-H06 icin mevcut a82e pipeline'i al)
    merged: dict[tuple[str, str], dict] = {}
    for r in orig:
        arm_norm = "baseline_nothink" if r["arm"] == "baseline" else "verified_deep"
        c = dict(r)
        c["arm"] = arm_norm
        merged[(r["id"], arm_norm)] = c

    for r in val:
        c = dict(r)
        if r["arm"] == "verified_deep_uniform":
            c["arm"] = "verified_deep"
        merged[(r["id"], c["arm"])] = c

    arm_order = ["baseline_nothink", "baseline_think", "verified_fast", "verified_deep"]
    fields = [
        "id", "arm", "sektor", "pipeline_sha256", "total_wall_s", "initial_wall_s", "load_s",
        "eval_tokens_total", "n_stories", "n_hidden", "strict_template_rate", "bir_sistem_olarak",
        "tautology_remaining", "tautology_fixes", "stale_rule_clean", "stale_rule_hits",
        "coverage_calls", "coverage_added", "initial_missing_n", "remaining_missing_n",
        "verified_stories", "unverified_stories", "fired_triggers_n",
    ]
    rows = []
    for hid in [f"H0{i}" for i in range(1, 7)]:
        for arm in arm_order:
            r = merged.get((hid, arm))
            if not r:
                continue
            row = {k: r.get(k) for k in fields}
            row["pipeline_sha256"] = str(r.get("pipeline_sha256") or "")[:12]
            rows.append(row)

            md = r["report"]["markdown"]
            header = (
                f"# {r['id']} — {arm.upper()} ({r['sektor']}) | {r['total_wall_s']}s\n\n"
                f"- SHA-256: `{row['pipeline_sha256']}` | Story: {r['n_stories']} | Gizli: {r['n_hidden']} "
                f"| Bir Sistem Olarak: {r['bir_sistem_olarak']} | Kalan Totoloji: {r['tautology_remaining']} "
                f"| Eski Kural Temiz: {r['stale_rule_clean']}\n"
            )
            if arm.startswith("verified_"):
                tel = r["report"]["telemetry"]
                header += (
                    f"- Doğrulanan Kanıt: {r['verified_stories']}/{r['n_stories']} | "
                    f"Kapsama: {r['initial_missing_n']} → {r['remaining_missing_n']} (+{r['coverage_added']} story) | "
                    f"Tetikleyiciler: {', '.join(tel.get('fired_hidden_triggers', []))}\n"
                )
            (OUTDIR / f"{r['id']}_{arm}.md").write_text(header + "\n" + md, encoding="utf-8")

    with open(RESULTS / "heldout_2x2_auto.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)
    print(f"\nYazildi: results/heldout_2x2_auto.csv ({len(rows)} satir) ve results/heldout_2x2_outputs/*.md", flush=True)


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "run"
    if cmd == "run":
        run()
    elif cmd == "export":
        export()
    else:
        sys.exit("Bilinmeyen komut: " + cmd)
