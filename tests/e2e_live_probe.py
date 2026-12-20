"""Uctan uca canli FastAPI + Ollama + SSE Streaming + Arka Plan Rapor entegrasyon testi."""
from __future__ import annotations

import json
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = "http://127.0.0.1:8011"


def get_json(path: str) -> dict:
    with urllib.request.urlopen(BASE + path, timeout=30) as r:
        return json.loads(r.read().decode("utf-8"))


def post_json(path: str, payload: dict | None = None) -> dict:
    data = json.dumps(payload or {}).encode("utf-8")
    req = urllib.request.Request(BASE + path, data=data, headers={"Content-Type": "application/json"}, method="POST")
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read().decode("utf-8"))


def delete_json(path: str) -> dict:
    req = urllib.request.Request(BASE + path, method="DELETE")
    with urllib.request.urlopen(req, timeout=15) as r:
        return json.loads(r.read().decode("utf-8"))


def main():
    # Gecici portta gercek uvicorn sunucusunu baslat
    proc = subprocess.Popen(
        [sys.executable, "-m", "uvicorn", "app.web.server:app", "--host", "127.0.0.1", "--port", "8011", "--log-level", "warning"],
        cwd=str(ROOT),
    )
    created_ids = []
    try:
        # Sunucunun ayaga kalkmasini bekle
        for _ in range(30):
            try:
                h = get_json("/api/health")
                break
            except Exception:
                time.sleep(0.4)
        else:
            sys.exit("FastAPI sunucusu baslatilamadi.")

        print("1. Health:", json.dumps(h, ensure_ascii=False), flush=True)
        assert h["ollama_alive"] and h["model_ready"], "Ollama veya gemma4_e4b hazir degil"

        # 2. Ana sayfa HTML + statik dosyalar
        for p in ["/", "/static/styles.css", "/static/app.js"]:
            with urllib.request.urlopen(BASE + p, timeout=10) as r:
                assert r.status == 200 and len(r.read()) > 500
        print("2. Ana sayfa ve statik dosyalar: 200 OK", flush=True)

        # 3. Yeni gorusme olustur + 2 canli SSE streaming turu (sicak TTFT + tekrar sormama testi)
        sess = post_json("/api/sessions", {"proje_adi": "E2E Test Klinik", "sektor": "diş kliniği"})
        sid = sess["session_id"]
        created_ids.append(sid)

        def run_sse_turn(msg: str) -> dict:
            t0 = time.perf_counter()
            ttft = None
            token_count = 0
            bot_text = ""
            kl_data = {}
            kl_audit = {}
            extract_s = None
            req = urllib.request.Request(
                f"{BASE}/api/sessions/{sid}/message/stream",
                data=json.dumps({"metin": msg}).encode("utf-8"),
                headers={"Content-Type": "application/json"},
                method="POST",
            )
            with urllib.request.urlopen(req, timeout=120) as r:
                cur_ev = ""
                for raw in r:
                    ln = raw.decode("utf-8", "replace").strip()
                    if ln.startswith("event:"):
                        cur_ev = ln[6:].strip()
                    elif ln.startswith("data:"):
                        d = json.loads(ln[5:].strip())
                        if cur_ev == "token":
                            if ttft is None:
                                ttft = round(time.perf_counter() - t0, 2)
                            token_count += 1
                        elif cur_ev == "bot_turn":
                            bot_text = d["turn"]["metin"]
                        elif cur_ev == "checklist":
                            kl_data = d["kontrol_listesi"]
                            extract_s = d.get("extract_s")
                            kl_audit = d.get("checklist_audit") or {}
            return {
                "ttft": ttft,
                "tokens": token_count,
                "bot_text": bot_text,
                "kl": kl_data,
                "audit": kl_audit,
                "extract_s": extract_s,
                "total_s": round(time.perf_counter() - t0, 2),
            }

        t1 = run_sse_turn(
            "İki şubeli diş kliniğimiz var, sekreter ve 5 doktor kullanacak. "
            "Hastalar web'den randevu alsın, 1 gün önce SMS gitsin."
        )
        print(
            f"3a. Tur 1 SSE OK: TTFT={t1['ttft']}s, tokens={t1['tokens']}, extract_s={t1['extract_s']}s, total={t1['total_s']}s",
            flush=True,
        )
        print(f"    Bot 1: {t1['bot_text']}", flush=True)
        print(f"    Liste 1 -> aktorler={t1['kl'].get('aktorler')}, entegrasyonlar={t1['kl'].get('entegrasyonlar')}", flush=True)
        assert t1["bot_text"] and t1["kl"] and t1["tokens"] >= 5

        t2 = run_sse_turn(
            "Hastanın TC kimlik no, telefon ve alerji geçmişi tutulmalı. "
            "Muayene ücretini sadece sekreter ve klinik yöneticisi görsün, doktorlar tutar görmesin."
        )
        print(
            f"3b. Tur 2 SSE OK (sicak): TTFT={t2['ttft']}s, tokens={t2['tokens']}, extract_s={t2['extract_s']}s, total={t2['total_s']}s",
            flush=True,
        )
        print(f"    Bot 2: {t2['bot_text']}", flush=True)
        print(f"    Liste 2 -> veriler={t2['kl'].get('veriler')}, kurallar={t2['kl'].get('is_kurallari')}", flush=True)
        assert t2["bot_text"] and t2["kl"] and t2["tokens"] >= 5 and t2["ttft"] is not None and t2["ttft"] < 3.0

        # 4. Demo oturum yukle + 0. saniye arka plan rapor + teyit + export
        demo = post_json("/api/sessions/demo")
        did = demo["session_id"]
        created_ids.append(did)

        t_rep0 = time.perf_counter()
        st = post_json(f"/api/sessions/{did}/report/start", {"mode": "verified_fast", "force": True})
        assert st["status"] == "running"

        # Kullanici teyit formunu doldururken rapor arka planda ilerliyor
        conf = post_json(
            f"/api/sessions/{did}/confirm",
            {"musteri_adi": "Test Kullanıcı", "oncelik": "Acil", "ek_not": "Mikro entegrasyonu kritik.", "onaylandi": True},
        )
        assert conf["ok"] is True

        stages_seen = []
        while True:
            rp = get_json(f"/api/sessions/{did}/report")
            if rp["stage"] and (not stages_seen or stages_seen[-1] != rp["stage"]):
                stages_seen.append(rp["stage"])
            if rp["status"] == "done":
                break
            if rp["status"] == "error":
                raise RuntimeError(f"Rapor hatasi: {rp['error']}")
            time.sleep(1.5)

        rep_wall = round(time.perf_counter() - t_rep0, 2)
        rep = rp["report"]
        stories = rep["user_stories"]
        hidden = rep["gizli_gereksinimler"]
        verified = sum(1 for s in stories if s["kanit"]["dogrulandi"])
        unverified_flagged = all(s["teyit_gerekli"] for s in stories if not s["kanit"]["dogrulandi"])
        tel = rep.get("telemetry") or {}
        print(
            f"4. Arka Plan Rapor OK ({rep_wall}s): stories={len(stories)}, verified={verified}/{len(stories)}, "
            f"hidden={len(hidden)}, actor_fixes={tel.get('actor_reclassifications', 0)}, semantic_flags={tel.get('semantic_flags', 0)}",
            flush=True,
        )
        print(f"   Gozlenen canli asamalar: {stages_seen}", flush=True)
        assert len(stories) >= 8 and verified >= len(stories) - 2 and unverified_flagged and len(hidden) >= 6 and t2["audit"]

        # 5. Markdown ve JSON export kontrolu
        with urllib.request.urlopen(f"{BASE}/api/sessions/{did}/report/export?fmt=md", timeout=15) as r:
            md_txt = r.read().decode("utf-8")
            assert r.status == 200 and "## User Story Listesi" in md_txt and "Test Kullanıcı" in md_txt
        with urllib.request.urlopen(f"{BASE}/api/sessions/{did}/report/export?fmt=json", timeout=15) as r:
            js_obj = json.loads(r.read().decode("utf-8"))
            assert r.status == 200 and len(js_obj["user_stories"]) == len(stories)
        print("5. Markdown ve JSON indirme uclari: 200 OK", flush=True)

        # Gecici test oturumlarini temizle
        for cid in created_ids:
            delete_json(f"/api/sessions/{cid}")
        print("\nTUM UCTAN UCA WEB ENTEGRASYON TESTLERI GECTI!", flush=True)
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=5)
        except Exception:
            proc.kill()


if __name__ == "__main__":
    main()
