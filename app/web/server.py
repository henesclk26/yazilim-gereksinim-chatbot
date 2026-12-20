"""FastAPI tabanli tamamen lokal Gereksinim Toplama ve Analiz Chatbotu sunucusu."""
from __future__ import annotations

import contextlib
import hashlib
import json
import re
import threading
import uuid
from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import FileResponse, JSONResponse, PlainTextResponse, StreamingResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from app.core.interviewer import (
    InterviewEngine,
    choose_next_target,
    choose_next_target_streaming,
    repair_turkish_morphology,
)
from app.core.customer_summary import SUMMARY_SECTIONS, stream_customer_summary
from app.core.models import CATEGORIES, CATEGORY_LABELS, DEFAULT_MODEL, Checklist, Turn
from app.core.ollama_client import OllamaClient
from app.core.report_pipeline import ReportPipeline
from app.core.text_utils import tr_ascii_fold, tr_tokens, verify_quote_in_turns
from app.web.storage import SessionStore

STATIC_DIR = Path(__file__).resolve().parent / "static"
ROOT_DIR = Path(__file__).resolve().parent.parent.parent

store = SessionStore()
ollama_client = OllamaClient(default_model=DEFAULT_MODEL)
interviewer = InterviewEngine(ollama_client, model=DEFAULT_MODEL)
pipeline = ReportPipeline(ollama_client, model=DEFAULT_MODEL, max_coverage_calls=2)

# Ayni anda tek lokal GPU uzerinde catisan Ollama cagrilarini siraya koyan kilitler
_active_report_threads: set[str] = set()
_running_checklist_sig: dict[str, str] = {}
_threads_lock = threading.Lock()
_ollama_lock = threading.Lock()


def _checklist_sig(kl: Checklist) -> str:
    raw = json.dumps(kl.to_dict(), ensure_ascii=False, sort_keys=True)
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()[:16]


def _is_report_stale(rec: dict[str, Any]) -> bool:
    cur_sig = _checklist_sig(rec["session"].kontrol_listesi)
    sid = rec["session_id"]
    with _threads_lock:
        run_sig = _running_checklist_sig.get(sid)
    if rec["report_status"] == "running" and run_sig is not None:
        return run_sig != cur_sig
    rep = rec.get("report")
    if rec["report_status"] == "done" and isinstance(rep, dict):
        saved_sig = rep.get("_checklist_sig")
        if saved_sig:
            return saved_sig != cur_sig
    return False


def _bg_warmup() -> None:
    if ollama_client.is_alive() and ollama_client.has_model(DEFAULT_MODEL):
        with _ollama_lock:
            ollama_client.warmup(DEFAULT_MODEL, num_ctx=8192, keep_alive="30m")


@contextlib.asynccontextmanager
async def _lifespan(_app: FastAPI):
    threading.Thread(target=_bg_warmup, daemon=True).start()
    yield


app = FastAPI(title="Yazılım Gereksinim Toplama Görüşmecisi", version="1.0.0", lifespan=_lifespan)
app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")


@app.middleware("http")
async def _no_cache_static(request: Request, call_next):
    resp = await call_next(request)
    if request.url.path == "/" or request.url.path.startswith("/static/"):
        resp.headers["Cache-Control"] = "no-cache, must-revalidate"
    return resp


class CreateSessionReq(BaseModel):
    proje_adi: str = Field(default="", max_length=120)
    sektor: str = Field(default="genel yazılım projesi", max_length=120)


class MessageReq(BaseModel):
    metin: str = Field(min_length=1, max_length=4000)


class ChecklistUpdateReq(BaseModel):
    aktorler: list[str] = Field(default_factory=list)
    is_akislari: list[str] = Field(default_factory=list)
    veriler: list[str] = Field(default_factory=list)
    is_kurallari: list[str] = Field(default_factory=list)
    entegrasyonlar: list[str] = Field(default_factory=list)
    fonksiyonel_olmayan: list[str] = Field(default_factory=list)


class StartReportReq(BaseModel):
    mode: str = Field(default="verified_fast")  # verified_fast | verified_deep | quick
    force: bool = False


class SummaryReq(BaseModel):
    force: bool = False


class ConfirmReq(BaseModel):
    musteri_adi: str = Field(default="", max_length=100)
    oncelik: str = Field(default="Normal", max_length=40)
    ek_not: str = Field(default="", max_length=1000)
    onaylandi: bool = True


AUDIT_GRAMMAR_STOPWORDS = {
    "ve", "veya", "ya", "da", "de", "ile", "icin", "olarak", "bir", "bu", "su", "o",
    "ama", "fakat", "ancak", "gibi", "kadar", "gore", "sonra", "once", "uzerinden",
    "uzerinde", "icinde", "disinda", "daha", "cok", "az", "en", "her", "tum", "butun",
    "ise", "ki", "mi", "mu", "var", "yok", "olsun", "olmali", "durum", "durumunda",
    "sekilde", "gerekiyor", "lazim", "sadece", "yalnizca", "ayrica", "hem", "kendi",
    "ilgili", "ayri", "farkli", "yapilir", "yapilmali", "edilir", "edilmeli",
    "servis", "servisi", "sistem", "sistemi", "yazilim", "yazilimi", "program",
    "programi", "entegrasyon", "entegrasyonu", "cihaz", "cihazi", "altyapi", "altyapisi",
}

# Gunluk Turkce <-> teknik terim koprusu (yalnizca A1 teyit rozetinde kullanilir)
AUDIT_SPOKEN_EQUIV: dict[str, tuple[str, ...]] = {
    "kesin": ("gidiyo", "gidiyor", "kesil", "kopuy", "cekmi", "yokken", "offline"),
    "cevri": ("gidiyo", "gidiyor", "kesil", "kopuy", "cekmi", "yokken", "offline"),
    "giris": ("gireb", "giril", "girmek", "giriy", "girec", "kayde"),
    "senkr": ("gelince", "atsin", "yuklesin", "aktar"),
}


def _tr_soft_stem(tok: str) -> str:
    """Turkce unsuz yumusamasi (p/b, t/d, k/g) ve ek varyasyonlari icin 5-harfli kok normalizasyonu."""
    s = tok[:5] if len(tok) > 5 else tok
    if len(s) >= 4:
        if s.endswith("b"):
            s = s[:-1] + "p"
        elif s.endswith("d"):
            s = s[:-1] + "t"
        elif s.endswith("g"):
            s = s[:-1] + "k"
    return s


def _score_item_against_customer(item: str, cust_text: str, cust_tokens: list[str], cust_soft5: set[str]) -> float:
    """Kontrol listesi maddesini tum musteri sozlerine karsi kok-duyarli olarak puanlar (0..1)."""
    q_fold = " ".join(tr_ascii_fold(item).split())
    if not q_fold:
        return 1.0
    if len(q_fold) >= 4 and q_fold in cust_text:
        return 1.0
    # 'kayit', 'bilgi', 'islem' gibi anlamli alan kelimelerini dusurme; yalnizca dilbilgisi edatlarini at
    n_toks = [t for t in tr_tokens(item, drop_stopwords=False) if t not in AUDIT_GRAMMAR_STOPWORDS]
    if not n_toks:
        return 1.0
    cust_set = set(cust_tokens)
    matched = 0.0
    for tok in n_toks:
        if tok in cust_set:
            matched += 1.0
            continue
        if tok.isdigit() or tok.startswith("%"):
            continue
        # 3 harfli kelimelerde yalnizca tam eslesme veya 'asi/sms/gun/fis' + kisa Turkce ek (asla 'pos' -> 'postasi'!)
        if len(tok) == 3:
            if tok != "pos" and any(ht.startswith(tok) and len(ht) <= 6 for ht in cust_tokens):
                matched += 0.90
            continue
        # 4+ harfli koklerde onek eslesmesi (en az 4 harf sarti -> 'pos' ile 'postasi' cakismaz!)
        if len(tok) >= 4 and any(
            (len(ht) >= 4 and (ht.startswith(tok) or tok.startswith(ht)))
            for ht in cust_tokens
        ):
            matched += 0.95
            continue
        # 4+ harfli kelimelerde yumusamis 5-harf koku ('sahip' <-> 'sahibinin', 'takip' <-> 'takibi')
        soft5 = _tr_soft_stem(tok)
        if len(tok) >= 4 and soft5 in cust_soft5:
            matched += 0.90
            continue
        # Gunluk konusma Turkcesi koprusu ('kesintisi' <-> 'gidiyo', 'girisi' <-> 'girebilmemiz')
        if soft5 in AUDIT_SPOKEN_EQUIV and any(cue in cust_text for cue in AUDIT_SPOKEN_EQUIV[soft5]):
            matched += 0.85
            continue
    return round(min(1.0, matched / len(n_toks)), 3)


# Musterinin kisa onay cevaplari ('evet', 'olur'): cevaplanan analist sorusu musteri onayi sayilir
AUDIT_AFFIRM_RE = re.compile(
    r"^(evet|evt|olur|aynen|tabi|tabii|tabiki|elbette|kesinlikle|isterim|istiyorum|onemli|lazim|gerekli|"
    r"dogru|tamam|uygun|he|hi hi)\b"
)
AUDIT_NEGATION_RE = re.compile(r"\b(hayir|yok|istemem|istemiyorum|olmasin|degil|gerekmez|gerek yok)\b")


def _affirmed_bot_questions(turns_dict: list[dict[str, Any]]) -> list[str]:
    """Musterinin kisa ve olumsuzluk icermeyen onayla cevapladigi analist sorulari."""
    out: list[str] = []
    for i, t in enumerate(turns_dict):
        if t.get("rol") != "musteri":
            continue
        f = " ".join(re.sub(r"[^\w\s]", " ", tr_ascii_fold(t.get("metin", ""))).split())
        if not f or len(f.split()) > 6 or not AUDIT_AFFIRM_RE.match(f) or AUDIT_NEGATION_RE.search(f):
            continue
        for j in range(i - 1, -1, -1):
            if turns_dict[j].get("rol") == "bot":
                out.append(turns_dict[j].get("metin", ""))
                break
    return out


def _audit_checklist_grounding(sess) -> dict[str, list[dict[str, Any]]]:
    """A1: Kontrol listesindeki her maddeyi tum musteri sozleriyle kok-duyarli karsilastirir (0 LLM, <5ms)."""
    turns_dict = [t.to_dict() for t in sess.turlar]
    cust_turns = [t["metin"] for t in turns_dict if t.get("rol") == "musteri"]
    # 'evet' ile onaylanan soru metni musteri sozu gibi sayilir (onaylanan madde yanlis '⚠ Teyit' almasin)
    affirmed_qs = _affirmed_bot_questions(turns_dict)
    if affirmed_qs:
        cust_turns = cust_turns + affirmed_qs
        turns_dict = turns_dict + [{"no": -1, "rol": "musteri", "metin": q} for q in affirmed_qs]
    has_customer = bool(cust_turns)
    all_cust_fold = " ".join(" ".join(tr_ascii_fold(m).split()) for m in cust_turns)
    all_cust_tokens = tr_tokens(" ".join(cust_turns), drop_stopwords=False) if has_customer else []
    all_cust_soft5 = {_tr_soft_stem(t) for t in all_cust_tokens if len(t) >= 4}

    out: dict[str, list[dict[str, Any]]] = {}
    for cat in CATEGORIES:
        # Kisa ozel ad/kanal kategorilerinde (aktorler, entegrasyonlar) uydurma 'e-posta/yazici' yakalamak icin
        # daha siki esik (0.75); uzun aciklama kategorilerinde 0.58 kullan.
        min_thresh = 0.75 if cat in ("aktorler", "entegrasyonlar") else 0.58
        items_res = []
        for item in getattr(sess.kontrol_listesi, cat):
            if not has_customer:
                items_res.append({"text": item, "grounded": True, "score": 1.0})
            else:
                # Kisa ozel kategorilerde yalnizca kok-duyarli skoru kullan (3-harf 'pos'->'postasi' sizmasin)
                stem_score = _score_item_against_customer(item, all_cust_fold, all_cust_tokens, all_cust_soft5)
                if cat == "aktorler" and any(
                    w in tr_ascii_fold(item) for w in ("tablet kullanic", "mobil kullanic", "telefon kullanic", "bilgisayar kullanic", "web kullanic")
                ):
                    stem_score = 0.0
                if cat in ("aktorler", "entegrasyonlar"):
                    best = stem_score
                else:
                    res = verify_quote_in_turns(item, turns_dict, role_filter="musteri", min_score=min_thresh)
                    best = max(stem_score, float(res["score"]))
                items_res.append({
                    "text": item,
                    "grounded": best >= min_thresh,
                    "score": round(best, 3),
                })
        out[cat] = items_res
    return out


_REPORT_REPAIR_SKIP_KEYS = {"telemetry", "id", "tetikleyici_kural", "eslesen_rol", "_checklist_sig"}


def _repair_report_dict(rep: dict[str, Any]) -> dict[str, Any]:
    """Dondurulmus pipeline ciktisina dokunmadan, kaydetmeden once bilinen Turkce cekim hatalarini onarir.

    Musteri alintilari (kanit.kanit) transkriptle birebir kalsin diye hem alanin kendisi hem de
    markdown/not metinlerindeki ayni alinti onarimin disinda tutulur.
    """
    quotes: list[str] = []
    for sec in ("user_stories", "gizli_gereksinimler"):
        for it in rep.get(sec) or []:
            ev = it.get("kanit") if isinstance(it, dict) else None
            q = ev.get("kanit") if isinstance(ev, dict) else None
            if isinstance(q, str) and q.strip() and q not in quotes:
                quotes.append(q)
    quotes.sort(key=len, reverse=True)

    def fix(text: str) -> str:
        holders: dict[str, str] = {}
        for i, q in enumerate(quotes):
            if q in text:
                ph = f"\ue000{i}\ue001"
                text = text.replace(q, ph)
                holders[ph] = q
        text = repair_turkish_morphology(text)
        for ph, q in holders.items():
            text = text.replace(ph, q)
        return text

    def walk(obj: Any, parent: str = "") -> Any:
        if isinstance(obj, str):
            return fix(obj)
        if isinstance(obj, list):
            return [walk(x, parent) for x in obj]
        if isinstance(obj, dict):
            return {
                k: (v if (k in _REPORT_REPAIR_SKIP_KEYS or (parent == "kanit" and k == "kanit")) else walk(v, k))
                for k, v in obj.items()
            }
        return obj

    return walk(rep)


def _is_summary_stale(rec: dict[str, Any]) -> bool:
    summ = rec.get("summary")
    if not isinstance(summ, dict):
        return False
    return summ.get("_checklist_sig") != _checklist_sig(rec["session"].kontrol_listesi)


def _ungrounded_item_ids(sess) -> set[str]:
    """Rozette '⚠ Teyit' alan maddelerin ozet numaralari (I2, V5 ...)."""
    audit = _audit_checklist_grounding(sess)
    out: set[str] = set()
    for cat, prefix, _, _ in SUMMARY_SECTIONS:
        for i, r in enumerate(audit.get(cat, [])):
            if not r.get("grounded", True):
                out.add(f"{prefix}{i + 1}")
    return out


def _serialize_record(rec: dict[str, Any]) -> dict[str, Any]:
    s = rec["session"]
    mode = rec["report_mode"] if rec["report_mode"] in ("verified_fast", "verified_deep", "quick") else "verified_fast"
    return {
        "session_id": rec["session_id"],
        "proje_adi": rec["proje_adi"],
        "sektor": rec["sektor"],
        "created_at": rec["created_at"],
        "updated_at": rec["updated_at"],
        "turlar": [t.to_dict() for t in s.turlar],
        "kontrol_listesi": s.kontrol_listesi.to_dict(),
        "checklist_audit": _audit_checklist_grounding(s),
        "completion_ratio": s.kontrol_listesi.completion_ratio(),
        "filled_categories": s.kontrol_listesi.filled_categories(),
        "tamamlandi": s.tamamlandi,
        "confirmation": rec["confirmation"],
        "report_status": rec["report_status"],
        "report_stage": rec["report_stage"],
        "report_mode": mode,
        "report_stale": _is_report_stale(rec),
        "report": rec["report"],
        "report_error": rec["report_error"],
        "customer_summary": rec.get("summary"),
        "summary_stale": _is_summary_stale(rec),
    }


@app.get("/")
def index():
    return FileResponse(str(STATIC_DIR / "index.html"))


@app.get("/api/health")
def health():
    alive = ollama_client.is_alive()
    models = ollama_client.list_models() if alive else []
    return {
        "ollama_alive": alive,
        "default_model": DEFAULT_MODEL,
        "model_ready": DEFAULT_MODEL in models,
        "installed_models": models,
        "categories": [{"key": c, "label": CATEGORY_LABELS[c]} for c in CATEGORIES],
    }


@app.get("/api/sessions")
def list_sessions():
    return {"sessions": store.list_sessions()}


@app.post("/api/sessions")
def create_session(req: CreateSessionReq):
    sid = uuid.uuid4().hex[:10]
    sektor = req.sektor.strip() or "genel yazılım projesi"
    proje_adi = req.proje_adi.strip() or f"{sektor.capitalize()} Projesi"
    sess = interviewer.start_session(sid, sektor=sektor)
    store.save_session(sess, proje_adi=proje_adi)
    rec = store.get_record(sid)
    return _serialize_record(rec)


@app.post("/api/sessions/demo")
def create_demo_session():
    """Canli sunum/demo icin hazir 15 turluk oto servis gorusmesi yukler."""
    sid = f"demo-{uuid.uuid4().hex[:6]}"
    sektor = "oto servis (özel bakım ve onarım atölyesi)"
    sess = interviewer.start_session(sid, sektor=sektor)
    sess.turlar = []

    demo_tp = ROOT_DIR / "model_test" / "results" / "test5_noisy3d_outputs" / "run1_M01_transkript.md"
    if demo_tp.exists():
        no = 0
        for ln in demo_tp.read_text(encoding="utf-8").splitlines():
            ln = ln.strip()
            if ln.startswith("Müşteri:"):
                no += 1
                sess.turlar.append(Turn(no=no, rol="musteri", metin=ln[len("Müşteri:"):].strip()))
            elif ln.startswith("Analist:"):
                no += 1
                sess.turlar.append(Turn(no=no, rol="bot", metin=ln[len("Analist:"):].strip()))
    else:
        sess.turlar = [
            Turn(no=1, rol="musteri", metin="20 liftli özel oto servisimiz var; kabulde 2 danışman, 8 usta, parçacı, muhasebeci ve patron var."),
            Turn(no=2, rol="bot", metin="Sürecinizi kısaca anlatır mısınız?"),
            Turn(no=3, rol="musteri", metin="Plaka ve şasi no ile iş emri açılıyor, 5 bin TL üstü parça için müşteri onayı şart, faturalar Mikro'ya gitsin ve araç hazır olunca SMS gitsin."),
        ]

    sess.kontrol_listesi = Checklist(
        aktorler=["danışman", "usta", "yedek parçacı", "muhasebeci", "patron", "müşteri"],
        is_akislari=[
            "danışmanın araç kabulde iş emri açması ve giriş anında 4-5 fotoğraf çekmesi",
            "ustanın arıza tespiti yapıp müşteri fiyat onayı sonrası tamire geçmesi",
            "parça depoda yoksa parçacının dışarıdan sipariş edip takılan araca bağlaması",
            "araç hazır olunca müşteriye otomatik SMS ve girişsiz durum takip linki gönderilmesi",
            "faturaların Mikro muhasebe yazılımına aktarılması",
        ],
        veriler=[
            "plaka, şasi no (zorunlu), kilometre, marka/model, müşteri adı/telefonu",
            "yapılan işlemler, değişen parçalar ve 4-5 adet araç giriş fotoğrafı",
        ],
        is_kurallari=[
            "müşteri onayı olmadan 5.000 TL üzerinde parça takılamaz",
            "yapılan işçiliğe 6 ay garanti verilir; aynı arızayla gelirse sistem uyarır",
            "şasi numarası zorunlu alandır",
            "ustalar fiyat ve fatura tutarlarını göremez, yalnızca kendi iş emrini görür",
            "indirim yetkisi yalnızca patrona aittir",
        ],
        entegrasyonlar=["Mikro muhasebe", "SMS servisi"],
        fonksiyonel_olmayan=[
            "ustaların atölyede büyük ekranlı tabletten kolayca işaretleme yapabilmesi",
            "atölyede internet kesintilerinde işlerin durmaması",
            "geçen yıllardaki müşteri kayıtlarının silinmemesi",
        ],
    )
    sess.tamamlandi = True
    store.save_session(sess, proje_adi="Demo — Özel Oto Servis Otomasyonu")
    rec = store.get_record(sid)
    return _serialize_record(rec)


@app.get("/api/sessions/{session_id}")
def get_session(session_id: str):
    rec = store.get_record(session_id)
    if not rec:
        raise HTTPException(status_code=404, detail="Oturum bulunamadı")
    return _serialize_record(rec)


@app.delete("/api/sessions/{session_id}")
def delete_session(session_id: str):
    if not store.delete_session(session_id):
        raise HTTPException(status_code=404, detail="Oturum bulunamadı")
    return {"deleted": True}


@app.put("/api/sessions/{session_id}/checklist")
def update_checklist_manual(session_id: str, req: ChecklistUpdateReq):
    rec = store.get_record(session_id)
    if not rec:
        raise HTTPException(status_code=404, detail="Oturum bulunamadı")
    sess = rec["session"]
    sess.kontrol_listesi = Checklist.from_dict(req.model_dump())
    store.save_session(sess)
    fresh = store.get_record(session_id)
    return {
        "kontrol_listesi": sess.kontrol_listesi.to_dict(),
        "checklist_audit": _audit_checklist_grounding(sess),
        "completion_ratio": sess.kontrol_listesi.completion_ratio(),
        "filled_categories": sess.kontrol_listesi.filled_categories(),
        "report_stale": _is_report_stale(fresh) if fresh else False,
        "summary_stale": _is_summary_stale(fresh) if fresh else False,
    }


@app.post("/api/sessions/{session_id}/message/stream")
def send_message_stream(session_id: str, req: MessageReq):
    """Streaming-first sohbet akisi:
    1. Once <1 sn icinde dogal Turkce yanit token token akar (musteri beklemez).
    2. Hemen ardindan kontrol listesi guncellenip SSE ile sag panele itilir.
    """
    rec = store.get_record(session_id)
    if not rec:
        raise HTTPException(status_code=404, detail="Oturum bulunamadı")
    if not ollama_client.is_alive():
        raise HTTPException(status_code=503, detail="Yerel Ollama sunucusu çalışmıyor (localhost:11434).")

    sess = rec["session"]
    customer_text = req.metin.strip()
    c_turn = Turn(no=sess.next_turn_no(), rol="musteri", metin=customer_text)
    sess.turlar.append(c_turn)

    # Hedef alani hizlica belirle (musterinin son mesajinda zaten saydigi rolleri tekrar sormaz)
    target = choose_next_target_streaming(sess, customer_text)
    if target in CATEGORIES:
        sess.sorulma_sayisi[target] = sess.sorulma_sayisi.get(target, 0) + 1
    elif target == "kapanis":
        sess.tamamlandi = True

    def sse(event: str, data: dict[str, Any]) -> str:
        return f"event: {event}\ndata: {json.dumps(data, ensure_ascii=False)}\n\n"

    def event_stream():
        yield sse("user_turn", c_turn.to_dict())
        chunks: list[str] = []
        try:
            with _ollama_lock:
                for token in interviewer.generate_reply_stream(sess, target):
                    chunks.append(token)
                    yield sse("token", {"text": token})
        except Exception as e:
            yield sse("error", {"message": f"Model yanıtı alınamadı: {e}"})
            return

        # Ekrana akan metin bittiginde bilinen Turkce cekim hatalari onarilip kaydedilir (UI bot_turn ile degistirir)
        reply = repair_turkish_morphology("".join(chunks).strip())
        b_turn = Turn(no=sess.next_turn_no(), rol="bot", metin=reply, hedef_alan=target)
        sess.turlar.append(b_turn)
        store.save_session(sess)
        yield sse("bot_turn", {
            "turn": b_turn.to_dict(),
            "target_category": target,
            "tamamlandi": sess.tamamlandi,
        })

        # Sag panel kontrol listesini hemen guncelle (kullanici botun cevabini okurken)
        yield sse("checklist_updating", {"updating": True})
        try:
            with _ollama_lock:
                updated_kl, extract_s = interviewer.update_checklist(sess, customer_text)
            # Liste dolduysa tamamlanmaya hazir isaretle
            next_t = choose_next_target(sess)
            ready = next_t == "kapanis" or updated_kl.filled_categories() == len(CATEGORIES)
            store.save_session(sess)
            yield sse("checklist", {
                "kontrol_listesi": updated_kl.to_dict(),
                "checklist_audit": _audit_checklist_grounding(sess),
                "completion_ratio": updated_kl.completion_ratio(),
                "filled_categories": updated_kl.filled_categories(),
                "ready_for_report": ready,
                "tamamlandi": sess.tamamlandi,
                "extract_s": extract_s,
            })
        except Exception as e:
            yield sse("checklist_error", {"message": str(e)})

        yield sse("done", {"ok": True})

    return StreamingResponse(
        event_stream(),
        media_type="text/event-stream",
        headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"},
    )


def _run_report_job(session_id: str, mode: str) -> None:
    try:
        # En fazla 1 kez otomatik yeniden uretim (sinirsiz donguyu engelle; ek degisiklikte report_stale uyarisi gosterilir)
        for attempt in range(2):
            rec = store.get_record(session_id)
            if not rec:
                return
            sess = rec["session"]
            turns = [t.to_dict() for t in sess.turlar]
            kl = sess.kontrol_listesi
            kl_sig = _checklist_sig(kl)
            with _threads_lock:
                _running_checklist_sig[session_id] = kl_sig

            def on_stage(msg: str) -> None:
                store.update_report_state(session_id, status="running", stage=msg, mode=mode)

            store.update_report_state(
                session_id,
                status="running",
                stage="Rapor motoru başlatılıyor...",
                mode=mode,
                error=None,
            )
            with _ollama_lock:
                if mode == "quick":
                    on_stage("Hızlı rapor üretiliyor (tek geçiş)...")
                    res = pipeline.generate_baseline_report(sess.sektor, turns)
                elif mode == "verified_deep":
                    res = pipeline.generate_verified_report(
                        sess.sektor, turns, kl, think=True, on_stage=on_stage
                    )
                else:
                    # verified_fast: think=False + 4 katman (hizli + dogrulamali)
                    res = pipeline.generate_verified_report(
                        sess.sektor, turns, kl, think=False, on_stage=on_stage
                    )

            rep_dict = _repair_report_dict(res.to_dict())
            rep_dict["_checklist_sig"] = kl_sig

            # Rapor uretilirken kullanici teyit ekraninda listeyi degistirdiyse yalnizca 1 kez otomatik yenile
            latest = store.get_record(session_id)
            if attempt == 0 and latest and _checklist_sig(latest["session"].kontrol_listesi) != kl_sig:
                store.update_report_state(
                    session_id,
                    status="running",
                    stage="Güncellenen kontrol listesine göre rapor yenileniyor...",
                    mode=mode,
                    report_dict=rep_dict,
                    error=None,
                )
                continue

            store.update_report_state(
                session_id,
                status="done",
                stage="Tamamlandı",
                mode=mode,
                report_dict=rep_dict,
                error=None,
            )
            break
    except Exception as e:
        store.update_report_state(
            session_id,
            status="error",
            stage="Hata oluştu",
            mode=mode,
            error=str(e),
        )
    finally:
        with _threads_lock:
            _active_report_threads.discard(session_id)
            _running_checklist_sig.pop(session_id, None)


def _sse(event: str, data: dict[str, Any]) -> str:
    return f"event: {event}\ndata: {json.dumps(data, ensure_ascii=False)}\n\n"


def _summary_event_stream(rec: dict[str, Any], force: bool = False):
    """Musteri ozeti SSE olaylari: (waiting) -> started -> madde* -> done. Guncel ozet varsa yalnizca done."""
    session_id = rec["session_id"]
    sess = rec["session"]
    kl = sess.kontrol_listesi
    sig = _checklist_sig(kl)
    cached = rec.get("summary")
    if isinstance(cached, dict) and cached.get("_checklist_sig") == sig and not force:
        yield _sse("done", {"summary": cached, "cached": True})
        return
    ungrounded = _ungrounded_item_ids(sess)
    if not _ollama_lock.acquire(blocking=False):
        yield _sse("waiting", {"message": "Model başka bir işi bitiriyor, özet sırada bekliyor..."})
        _ollama_lock.acquire()
    try:
        yield _sse("started", {})
        for ev in stream_customer_summary(
            ollama_client, model=DEFAULT_MODEL, sektor=sess.sektor, checklist=kl, ungrounded_ids=ungrounded
        ):
            if ev["type"] == "madde":
                yield _sse("madde", ev["madde"])
            else:
                summary = ev["summary"]
                summary["_checklist_sig"] = sig
                store.update_summary(session_id, summary)
                yield _sse("done", {"summary": summary, "cached": False})
    finally:
        _ollama_lock.release()


@app.post("/api/sessions/{session_id}/summary/stream")
def customer_summary_stream(session_id: str, req: SummaryReq | None = None):
    """Musteriye sade dille 'hazirlayacagimiz sistem' ozetini satir satir akitir (rapordan once calisir)."""
    rec = store.get_record(session_id)
    if not rec:
        raise HTTPException(status_code=404, detail="Oturum bulunamadı")
    return StreamingResponse(
        _summary_event_stream(rec, bool(req and req.force)), media_type="text/event-stream"
    )


@app.post("/api/sessions/{session_id}/report/start")
def start_report(session_id: str, req: StartReportReq):
    """Teyit ekrani acildigi anda 0. saniyede arka planda raporu baslatir."""
    rec = store.get_record(session_id)
    if not rec:
        raise HTTPException(status_code=404, detail="Oturum bulunamadı")
    if not ollama_client.is_alive():
        raise HTTPException(status_code=503, detail="Yerel Ollama sunucusu çalışmıyor.")

    mode = req.mode if req.mode in ("verified_fast", "verified_deep", "quick") else "verified_fast"
    stale = _is_report_stale(rec)
    with _threads_lock:
        if session_id in _active_report_threads:
            return {"status": "running", "stage": rec["report_stage"], "mode": rec["report_mode"], "report_stale": stale}
        if rec["report_status"] == "done" and rec["report_mode"] == mode and not req.force and not stale:
            return {"status": "done", "stage": "Tamamlandı", "mode": mode, "report_stale": False}
        _active_report_threads.add(session_id)

    store.update_report_state(
        session_id,
        status="running",
        stage="Arka planda rapor başlatıldı...",
        mode=mode,
        error=None,
    )
    th = threading.Thread(target=_run_report_job, args=(session_id, mode), daemon=True)
    th.start()
    return {"status": "running", "stage": "Arka planda rapor başlatıldı...", "mode": mode, "report_stale": False}


@app.get("/api/sessions/{session_id}/report")
def get_report(session_id: str):
    rec = store.get_record(session_id)
    if not rec:
        raise HTTPException(status_code=404, detail="Oturum bulunamadı")
    mode = rec["report_mode"] if rec["report_mode"] in ("verified_fast", "verified_deep", "quick") else "verified_fast"
    return {
        "session_id": session_id,
        "status": rec["report_status"],
        "stage": rec["report_stage"],
        "mode": mode,
        "report_stale": _is_report_stale(rec),
        "report": rec["report"],
        "error": rec["report_error"],
    }


@app.post("/api/sessions/{session_id}/confirm")
def save_confirmation(session_id: str, req: ConfirmReq):
    rec = store.get_record(session_id)
    if not rec:
        raise HTTPException(status_code=404, detail="Oturum bulunamadı")
    sess = rec["session"]
    sess.tamamlandi = True
    store.save_session(sess, confirmation=req.model_dump())
    return {
        "ok": True,
        "confirmation": req.model_dump(),
        "report_status": rec["report_status"],
        "report_stage": rec["report_stage"],
    }


@app.get("/api/sessions/{session_id}/report/export")
def export_report(session_id: str, fmt: str = "md"):
    rec = store.get_record(session_id)
    if not rec or not rec["report"]:
        raise HTTPException(status_code=404, detail="Hazır rapor bulunamadı")
    if fmt == "json":
        return JSONResponse(
            content=rec["report"],
            headers={"Content-Disposition": f'attachment; filename="rapor_{session_id}.json"'},
        )
    header = f"# {rec['proje_adi']} — Gereksinim ve User Story Raporu\n\n"
    header += f"- **Sektör:** {rec['sektor']}\n"
    if rec.get("confirmation"):
        c = rec["confirmation"]
        if c.get("musteri_adi"):
            header += f"- **Görüşülen Kişi:** {c['musteri_adi']}\n"
        if c.get("oncelik"):
            header += f"- **Öncelik:** {c['oncelik']}\n"
        if c.get("ek_not"):
            header += f"- **Müşteri Teyit Notu:** {c['ek_not']}\n"
    header += "\n---\n\n"
    return PlainTextResponse(
        content=header + rec["report"]["markdown"],
        media_type="text/markdown; charset=utf-8",
        headers={"Content-Disposition": f'attachment; filename="rapor_{session_id}.md"'},
    )
