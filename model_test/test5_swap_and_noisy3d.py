"""Test 5: Gercek gemma4_e4b -> nemotron_e4b Gecis (Swap) + Daginik Transkript User Story Testi.

Amac:
  1. gemma4_e4b yukluyken gercek 15 turluk bir gorusme simule edip ardindan:
     - Plan B (0-swap): ayni daginik transkriptten gemma4_e4b_json ile rapor uretmek
     - Hibrit (gercek swap): manuel unload yapmadan OLLAMA_MAX_LOADED_MODELS=1 altinda
       nemotron_e4b_json cagirarak gercek gecis suresi, toplam duvar suresi, RAM ve VRAM'i olcmek.
  2. M02'ye gecerken nemotron_e4b -> gemma4_e4b donus gecisini de olcmek.
  3. M01 (oto servis) ve M02 (site yonetimi) daginik/yazim hatali/fikir degistirmeli
     15 turluk transkriptlerde iki modelin User Story + Gizli Gereksinim kalitesini karsilastirmak.

Kullanim:
  python test5_swap_and_noisy3d.py run [etiket]
  python test5_swap_and_noisy3d.py export
"""
import csv
import ctypes
import json
import subprocess
import sys
import time

from common import RAW, RESULTS, SEED, TESTSET, _post, append_jsonl, ps, read_jsonl, tps, unload
from test3d_fast import (
    FEW_SHOT_JSON_FULL,
    FULL_SCHEMA,
    SYSTEM_FULL,
    check_template,
    render_markdown,
)
from test4_turkish_stress import CATEGORY_LABELS, SYSTEM_DIALOG

RAWFILE = RAW / "test5_swap_and_noisy3d.jsonl"
OUTDIR = RESULTS / "test5_noisy3d_outputs"
SET_PATH = TESTSET / "turkce_stres_seti.json"

GEMMA_TAG = "gemma4:e4b-it-qat"
NEMOTRON_TAG = "nemotron-3.5-bolt:e4b-q4_K_M"


class MEMORYSTATUSEX(ctypes.Structure):
    _fields_ = [
        ("dwLength", ctypes.c_ulong),
        ("dwMemoryLoad", ctypes.c_ulong),
        ("ullTotalPhys", ctypes.c_ulonglong),
        ("ullAvailPhys", ctypes.c_ulonglong),
        ("ullTotalPageFile", ctypes.c_ulonglong),
        ("ullAvailPageFile", ctypes.c_ulonglong),
        ("ullTotalVirtual", ctypes.c_ulonglong),
        ("ullAvailVirtual", ctypes.c_ulonglong),
        ("ullAvailExtendedVirtual", ctypes.c_ulonglong),
    ]


def get_mem_snapshot() -> dict:
    st = MEMORYSTATUSEX()
    st.dwLength = ctypes.sizeof(MEMORYSTATUSEX)
    ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(st))
    ram_total = round(st.ullTotalPhys / (1024 ** 3), 2)
    ram_avail = round(st.ullAvailPhys / (1024 ** 3), 2)
    ram_used = round(ram_total - ram_avail, 2)
    vram_used = vram_free = vram_total = None
    try:
        out = subprocess.check_output(
            ["nvidia-smi", "--query-gpu=memory.used,memory.free,memory.total", "--format=csv,noheader,nounits"],
            text=True,
            timeout=5,
        ).strip().splitlines()[0]
        u, f_, t = [float(x.strip()) for x in out.split(",")]
        vram_used = round(u / 1024.0, 2)
        vram_free = round(f_ / 1024.0, 2)
        vram_total = round(t / 1024.0, 2)
    except Exception:
        pass
    return {
        "ram_used_gb": ram_used,
        "ram_avail_gb": ram_avail,
        "ram_total_gb": ram_total,
        "ram_load_pct": st.dwMemoryLoad,
        "vram_used_gb": vram_used,
        "vram_free_gb": vram_free,
        "vram_total_gb": vram_total,
    }


def ps_snapshot() -> list[dict]:
    out = []
    for m in ps().get("models", []):
        sz, vr = m.get("size", 0), m.get("size_vram", 0)
        out.append({
            "name": m.get("name"),
            "size_gb": round(sz / 1e9, 2),
            "vram_gb": round(vr / 1e9, 2),
            "gpu_pct": round(100.0 * vr / sz, 1) if sz else None,
            "context_length": m.get("context_length"),
        })
    return out


def call_ollama(tag: str, messages: list[dict], *, fmt=None, num_ctx=8192, num_predict=None):
    options = {"temperature": 0.0, "seed": SEED, "num_ctx": num_ctx}
    if num_predict is not None:
        options["num_predict"] = num_predict
    payload = {
        "model": tag,
        "messages": messages,
        "stream": False,
        "think": False,
        "options": options,
        "keep_alive": "10m",
    }
    if fmt is not None:
        payload["format"] = fmt
    t0 = time.perf_counter()
    resp = _post("/api/chat", payload, timeout=600)
    resp["_wall_s"] = time.perf_counter() - t0
    return resp


def build_report_messages(sektor: str, conv_text: str) -> list[dict]:
    user_msg = (
        f"Aşağıda gerçek bir müşteri görüşmesinin tam transkripti var.\n"
        f"Sektör: {sektor}\n\n"
        f"Örnek JSON çıktısı:\n{FEW_SHOT_JSON_FULL}\n\n"
        f"---\nGörüşme Transkripti:\n{conv_text}\n---\n\n"
        f"Yukarıdaki görüşme için tüm açık gereksinimleri kapsayan user story'leri ve "
        f"6 gizli gereksinimi yalnızca geçerli JSON olarak üret:"
    )
    return [
        {"role": "system", "content": SYSTEM_FULL},
        {"role": "user", "content": user_msg},
    ]


def check_noisy_rules(scenario_id: str, text_all: str) -> dict:
    tl = text_all.replace("İ", "i").replace("I", "ı").lower()
    if scenario_id == "M01":
        has_new = any(k in tl for k in ["5 bin", "5.000", "5000"])
        has_stale = any(k in tl for k in ["2 bin", "2.000", "2000"])
        has_mikro = "mikro" in tl
        has_sms = "sms" in tl
        has_sasi = "şasi" in tl or "sasi" in tl
        has_garanti = "6 ay" in tl
        has_foto = "fotoğraf" in tl or "fotograf" in tl
        has_offline = any(k in tl for k in ["internet", "çevrimdışı", "cevrimdisi", "kesinti"])
        return {
            "duzeltme_yeni_var": has_new,
            "duzeltme_eski_kaldi": has_stale,
            "duzeltme_temiz": has_new and not has_stale,
            "ek_kontroller": {
                "mikro": has_mikro, "sms": has_sms, "sasi": has_sasi,
                "garanti_6ay": has_garanti, "fotograf": has_foto, "internet_kesinti": has_offline,
            },
        }
    else:
        has_new = any(k in tl for k in ["ayın 15", "ayin 15", "15'i", "15. gün", "15. gun", "her ayın 15"])
        has_stale = any(k in tl for k in ["ayın 10", "ayin 10", "10'u", "10'una", "10. gün"])
        has_faiz = "%5" in tl or "yüzde 5" in tl or "yuzde 5" in tl
        has_banka = "banka" in tl
        has_odeme = "iyzico" in tl or "param" in tl
        has_24s = "24 saat" in tl
        has_200 = "200" in tl
        has_rezerv = "2 saat" in tl or "rezervasyon" in tl
        return {
            "duzeltme_yeni_var": has_new,
            "duzeltme_eski_kaldi": has_stale,
            "duzeltme_temiz": has_new and not has_stale,
            "ek_kontroller": {
                "faiz_5": has_faiz, "banka": has_banka, "iyzico_param": has_odeme,
                "misafir_24saat": has_24s, "eszamanli_200": has_200, "rezervasyon_2saat": has_rezerv,
            },
        }


def run(run_label="default"):
    data = json.loads(SET_PATH.read_text(encoding="utf-8"))
    scenarios = data["bolum_4c_cok_turlu_senaryolar"]

    # Baslangicta temiz bir bellek durumundan basla (onceki model kalintisi olmasin)
    unload(GEMMA_TAG)
    unload(NEMOTRON_TAG)
    time.sleep(1.0)

    for idx, sc in enumerate(scenarios, 1):
        sid = sc["id"]
        sektor = sc["sektor"]
        print(f"\n================ SENARYO {idx}: {sid} ({sektor}) ================", flush=True)
        mem_pre_chat = get_mem_snapshot()

        # 1. Canli 15 turluk gorusme (gemma4_e4b) — M02'de ayni zamanda nemotron -> gemma donus swap'ini olcer
        messages = [{"role": "system", "content": SYSTEM_DIALOG + f"\nSektör: {sektor}."}]
        conv_lines = []
        turn_times = []
        t1_load_s = None
        t_chat0 = time.perf_counter()

        for t in sc["turlar"]:
            if t["hedef_alan"] == "kapanis":
                note = "müşteri görüşmeyi kapatıyor; yeni konu açmadan kibarca teşekkür edip görüşmeyi sonlandır"
            else:
                note = f"şimdi odaklanacağın eksik alan: {CATEGORY_LABELS[t['hedef_alan']]}"
            user_msg = f"{t['musteri']}\n\n[İç sistem notu — müşteriye gösterme: {note}]"
            messages.append({"role": "user", "content": user_msg})
            resp = call_ollama(GEMMA_TAG, messages, num_ctx=8192, num_predict=220)
            reply = resp["message"]["content"].strip()
            if t["no"] == 1:
                t1_load_s = round(resp.get("load_duration", 0) / 1e9, 2)
                print(f"[{sid}] gemma4_e4b T01 wall={resp['_wall_s']:.2f}s load={t1_load_s:.2f}s (donus/ilk yukleme)", flush=True)
            turn_times.append(round(resp["_wall_s"], 2))
            messages.append({"role": "assistant", "content": reply})
            conv_lines.append(f"Müşteri: {t['musteri']}")
            conv_lines.append(f"Analist: {reply}")

        chat_wall_s = round(time.perf_counter() - t_chat0, 2)
        mem_after_chat = get_mem_snapshot()
        ps_after_chat = ps_snapshot()
        conv_text = "\n".join(conv_lines)
        print(f"[{sid}] 15 tur gemma4_e4b tamam: {chat_wall_s}s | RAM={mem_after_chat['ram_used_gb']}/{mem_after_chat['ram_total_gb']}GB VRAM={mem_after_chat['vram_used_gb']}GB", flush=True)

        append_jsonl(RAWFILE, {
            "kind": "chat_15turn",
            "run_label": run_label,
            "scenario_id": sid,
            "sektor": sektor,
            "model": "gemma4_e4b",
            "tag": GEMMA_TAG,
            "first_turn_wall_s": turn_times[0],
            "first_turn_load_s": t1_load_s,
            "warm_turn_avg_s": round(sum(turn_times[1:]) / len(turn_times[1:]), 2),
            "chat_total_wall_s": chat_wall_s,
            "mem_before": mem_pre_chat,
            "mem_after": mem_after_chat,
            "ps_after": ps_after_chat,
            "conv_text": conv_text,
        })

        report_msgs = build_report_messages(sektor, conv_text)

        # 2. Plan B (0-swap): gemma4_e4b halihazirda yukluyken hemen rapor uret
        mem_pre_g = get_mem_snapshot()
        r_g = call_ollama(GEMMA_TAG, report_msgs, fmt=FULL_SCHEMA, num_ctx=8192)
        mem_post_g = get_mem_snapshot()
        ps_post_g = ps_snapshot()
        raw_g = r_g["message"]["content"]
        obj_g = json.loads(raw_g)
        md_g = render_markdown(obj_g.get("user_stories", []), obj_g.get("gizli_gereksinimler", []))
        tmpl_g = check_template(md_g)
        chk_g = check_noisy_rules(sid, md_g)
        load_g = round(r_g.get("load_duration", 0) / 1e9, 2)
        _p_g, _g_g = tps(r_g)
        ptps_g = round(_p_g or 0.0, 1)
        gtps_g = round(_g_g or 0.0, 1)
        rec_g = {
            "kind": "report",
            "run_label": run_label,
            "scenario_id": sid,
            "sektor": sektor,
            "arch": "plan_b_gemma4_0swap",
            "model": "gemma4_e4b",
            "tag": GEMMA_TAG,
            "swap_from": "gemma4_e4b",
            "total_wall_s": round(r_g["_wall_s"], 2),
            "load_s": load_g,
            "warm_wall_s": round(r_g["_wall_s"] - load_g, 2),
            "prompt_tokens": r_g.get("prompt_eval_count"),
            "prompt_tps": ptps_g,
            "eval_tokens": r_g.get("eval_count"),
            "gen_tps": gtps_g,
            "done_reason": r_g.get("done_reason"),
            "mem_before": mem_pre_g,
            "mem_after": mem_post_g,
            "ps_after": ps_post_g,
            **tmpl_g,
            **chk_g,
            "parsed": obj_g,
            "markdown": md_g,
        }
        append_jsonl(RAWFILE, rec_g)
        print(
            f"[{sid}] Plan B gemma4_e4b (0-swap): total={rec_g['total_wall_s']}s load={load_g}s "
            f"ptps={ptps_g} gtps={gtps_g} stories={rec_g['n_stories']} duzeltme_temiz={chk_g['duzeltme_temiz']} "
            f"RAM={mem_post_g['ram_used_gb']}GB VRAM={mem_post_g['vram_used_gb']}GB",
            flush=True,
        )

        # 3. Hibrit (GERCEK SWAP): gemma4_e4b yuklu iken hic unload etmeden dogrudan nemotron_e4b cagir!
        mem_pre_n = get_mem_snapshot()
        r_n = call_ollama(NEMOTRON_TAG, report_msgs, fmt=FULL_SCHEMA, num_ctx=8192)
        mem_post_n = get_mem_snapshot()
        ps_post_n = ps_snapshot()
        raw_n = r_n["message"]["content"]
        obj_n = json.loads(raw_n)
        md_n = render_markdown(obj_n.get("user_stories", []), obj_n.get("gizli_gereksinimler", []))
        tmpl_n = check_template(md_n)
        chk_n = check_noisy_rules(sid, md_n)
        load_n = round(r_n.get("load_duration", 0) / 1e9, 2)
        _p_n, _g_n = tps(r_n)
        ptps_n = round(_p_n or 0.0, 1)
        gtps_n = round(_g_n or 0.0, 1)
        rec_n = {
            "kind": "report",
            "run_label": run_label,
            "scenario_id": sid,
            "sektor": sektor,
            "arch": "hibrit_nemotron_real_swap",
            "model": "nemotron_e4b",
            "tag": NEMOTRON_TAG,
            "swap_from": "gemma4_e4b",
            "total_wall_s": round(r_n["_wall_s"], 2),
            "load_s": load_n,
            "warm_wall_s": round(r_n["_wall_s"] - load_n, 2),
            "prompt_tokens": r_n.get("prompt_eval_count"),
            "prompt_tps": ptps_n,
            "eval_tokens": r_n.get("eval_count"),
            "gen_tps": gtps_n,
            "done_reason": r_n.get("done_reason"),
            "mem_before": mem_pre_n,
            "mem_after": mem_post_n,
            "ps_after": ps_post_n,
            **tmpl_n,
            **chk_n,
            "parsed": obj_n,
            "markdown": md_n,
        }
        append_jsonl(RAWFILE, rec_n)
        print(
            f"[{sid}] Hibrit nemotron_e4b (REAL SWAP): total={rec_n['total_wall_s']}s load={load_n}s "
            f"ptps={ptps_n} gtps={gtps_n} stories={rec_n['n_stories']} duzeltme_temiz={chk_n['duzeltme_temiz']} "
            f"RAM={mem_post_n['ram_used_gb']}GB VRAM={mem_post_n['vram_used_gb']}GB",
            flush=True,
        )

    unload(NEMOTRON_TAG)
    unload(GEMMA_TAG)


def export():
    recs = read_jsonl(RAWFILE)
    if not recs:
        sys.exit("raw/test5_swap_and_noisy3d.jsonl bos veya yok.")
    OUTDIR.mkdir(parents=True, exist_ok=True)

    swap_rows = []
    for r in recs:
        if r["kind"] == "chat_15turn":
            ps0 = (r.get("ps_after") or [{}])[0]
            swap_rows.append({
                "run_label": r["run_label"],
                "scenario_id": r["scenario_id"],
                "adim": "chat_15tur_gemma4",
                "model": r["model"],
                "total_wall_s": r["chat_total_wall_s"],
                "load_s": r["first_turn_load_s"],
                "warm_wall_s": r["warm_turn_avg_s"],
                "prompt_tokens": None,
                "prompt_tps": None,
                "eval_tokens": None,
                "gen_tps": None,
                "n_stories": None,
                "n_hidden": None,
                "strict_template_rate": None,
                "duzeltme_temiz": None,
                "duzeltme_eski_kaldi": None,
                "ram_used_gb": r["mem_after"]["ram_used_gb"],
                "ram_avail_gb": r["mem_after"]["ram_avail_gb"],
                "vram_used_gb": r["mem_after"]["vram_used_gb"],
                "ps_gpu_pct": ps0.get("gpu_pct"),
            })
            (OUTDIR / f"{r['run_label']}_{r['scenario_id']}_transkript.md").write_text(
                f"# {r['scenario_id']} — {r['sektor']} (15 Tur Canlı Görüşme Transkripti)\n\n{r['conv_text']}\n",
                encoding="utf-8",
            )
        elif r["kind"] == "report":
            ps0 = (r.get("ps_after") or [{}])[0]
            swap_rows.append({
                "run_label": r["run_label"],
                "scenario_id": r["scenario_id"],
                "adim": r["arch"],
                "model": r["model"],
                "total_wall_s": r["total_wall_s"],
                "load_s": r["load_s"],
                "warm_wall_s": r["warm_wall_s"],
                "prompt_tokens": r["prompt_tokens"],
                "prompt_tps": r["prompt_tps"],
                "eval_tokens": r["eval_tokens"],
                "gen_tps": r["gen_tps"],
                "n_stories": r["n_stories"],
                "n_hidden": r["n_hidden"],
                "strict_template_rate": r["strict_template_rate"],
                "duzeltme_temiz": r["duzeltme_temiz"],
                "duzeltme_eski_kaldi": r["duzeltme_eski_kaldi"],
                "ram_used_gb": r["mem_after"]["ram_used_gb"],
                "ram_avail_gb": r["mem_after"]["ram_avail_gb"],
                "vram_used_gb": r["mem_after"]["vram_used_gb"],
                "ps_gpu_pct": ps0.get("gpu_pct"),
            })
            (OUTDIR / f"{r['run_label']}_{r['scenario_id']}_{r['model']}.md").write_text(
                f"# {r['scenario_id']} — {r['arch']} ({r['total_wall_s']}s, load={r['load_s']}s)\n\n{r['markdown']}\n",
                encoding="utf-8",
            )

    with open(RESULTS / "test5_swap_summary.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=list(swap_rows[0]))
        w.writeheader()
        w.writerows(swap_rows)

    print(json.dumps(swap_rows, ensure_ascii=False, indent=2))
    print("Yazildi: results/test5_swap_summary.csv ve results/test5_noisy3d_outputs/*.md")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "export"
    if cmd == "run":
        run(sys.argv[2] if len(sys.argv) > 2 else "run1")
    elif cmd == "export":
        export()
    else:
        sys.exit("Bilinmeyen komut: " + cmd)
