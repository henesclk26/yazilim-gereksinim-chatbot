"""Canli Turkce gereksinim toplama gorusmesi orkestratoru.

Sorumluluklar:
  1. 6 kategorili kontrol listesi durumunu yonetmek.
  2. Her musteri cevabindan daginik Turkceyi anlayip listeyi guncellemek
     (fikir degistirmede eski gecersiz bilgiyi siler, eski manuel araclari
      entegrasyon olarak eklemez, fiyat/sure meta sorularini gereksinim saymaz).
  3. Kod tarafinda eksik/yetersiz kategoriyi secip hedef alan icin tek, jargonsuz,
     'siz' hitapli dogal Turkce soru uretmek (senkron + streaming).
"""
from __future__ import annotations

import json
import re
from typing import Any, Iterator

from .models import (
    CATEGORIES,
    CATEGORY_PROMPT_DESCRIPTIONS,
    CATEGORY_SCHEMA,
    DEFAULT_MODEL,
    LEGACY_MANUAL_TERMS,
    Checklist,
    InterviewSession,
    Turn,
)
from .ollama_client import OllamaClient
from .text_utils import token_coverage_ratio, tr_ascii_fold, tr_lower, tr_tokens

DELTA_CATEGORY_SCHEMA: dict[str, Any] = {
    "type": "object",
    "properties": {
        "ekle": CATEGORY_SCHEMA,
        "cikar": CATEGORY_SCHEMA,
    },
    "required": ["ekle", "cikar"],
}

SYSTEM_EXTRACT_DELTA = (
    "Sen kıdemli bir Türk yazılım gereksinim analistisin. Sana mevcut 6 kategorili kontrol listesi ve "
    "müşterinin SON cevabı verilecek. Tüm listeyi baştan yazma; YALNIZCA bu son cevaptan çıkan "
    "değişiklikleri 'ekle' ve 'cikar' olarak döndür.\n"
    "Kesin kurallar:\n"
    "1. 'ekle': Müşterinin son cevabında geçen HER somut yeni bilgiyi (aktör, iş akışı, veri, "
    "kural/limit/oran, entegrasyon/kanal, eşzamanlı kullanım/cihaz/çevrimdışı/raporlama) HİÇBİRİNİ "
    "ATLAMADAN doğru kategorisine kısa ve net yaz; mevcut listede zaten olanları TEKRAR YAZMA.\n"
    "   - KATEGORİ SINIRLARI: Tüm sayısal kurallar, oranlar/indirimler ('%10 indirim', '30 gün', '1 hafta önce'), "
    "yetki/gizlilik kısıtları ('fiyat göremez', 'sadece patron onaylar') MUTLAKA 'is_kurallari' altına yazılır "
    "('is_akislari' içine gömülmez). Eşzamanlı kullanıcı sayısı ('aynı anda 4-5 kişi'), internet kesintisi, "
    "cihaz/mobil kullanım ve hız beklentileri 'fonksiyonel_olmayan' altına yazılır.\n"
    "2. 'cikar': YALNIZCA müşterinin son cevabında açıkça iptal ettiği veya sayı/kural değiştirdiği "
    "(ör. 'pardon 10 değil 3 dakika', 'artık nakit olmasın') geçersiz eski maddeyi mevcut listeden birebir yaz; "
    "müşterinin değiştirmediği başka kuralları (ör. ayrı bir hatırlatma kuralını) ASLA silme, silinecek yoksa [] bırak.\n"
    "3. Müşterinin şikâyet ettiği eski manuel araçları (defter, kâğıt makbuz, tahta pano, klasör, "
    "Excel, WhatsApp grubu/mesajları — ör. 'karışıyor, kayboluyor') HİÇBİR kategoriye yeni özellik veya "
    "entegrasyon gibi ekleme. Müşterinin açıkça istediği kanal ve servisler (SMS, e-posta, kart/POS veya "
    "online ödeme) marka adı geçmese de MUTLAKA 'entegrasyonlar' listesine eklenir; hiç bahsedilmeyen cihaz/yazılım "
    "eklenmez, sistem içi rapor/ekran özellikleri entegrasyon değildir.\n"
    "4. Fiyat, teslim süresi veya 'ortağımla konuşayım' gibi meta ifadeleri gereksinim sayma.\n"
    "5. 'aktorler' listesine yalnızca sade insan/rol adları yaz (parantezli açıklama ekleme: 'Tezgahtar (Şube Bazlı)' "
    "değil 'Tezgahtar'); ASLA 'sistem', 'yazılım', 'uygulama' veya 'tablet/mobil kullanıcısı' gibi uydurma cihaz "
    "rolleri ekleme. Aynı roldeki kişileri 'Veteriner 1, Veteriner 2' diye numaralama (tek rol adı 'Veteriner' yaz), "
    "'kız/arkadaş' gibi günlük ekleri at, aynı kişiyi iki farklı adla ('Müşteri' ve 'Hayvan Sahibi') tekrarlama. "
    "Tek başına belirsiz kalan 'Sahip' kısaltmasını bağlama göre tam adlandır ('Hayvan Sahibi' / 'İşletme Sahibi' gibi).\n"
    "6. Yalnızca {\"ekle\": {...}, \"cikar\": {...}} biçiminde geçerli JSON döndür."
)

SYSTEM_DIALOG_ANALYST = (
    "Sen müşteriden yazılım gereksinimi toplayan nazik, sabırlı ve deneyimli bir Türk iş analistisin.\n"
    "Kesin kurallar:\n"
    "1. Her zaman doğal, akıcı ve kusursuz Türkçe konuş; İngilizce kelime kullanma.\n"
    "2. Müşteri 'sen/kardeşim' dese bile her zaman saygılı ve sıcak 'siz' hitabını koru.\n"
    "3. Teknik jargon kullanma (API, veritabanı, SLA, uptime, offline cache, bulut sunucu, aktör, "
    "fonksiyonel olmayan, RBAC gibi terimler kullanma).\n"
    "4. Müşterinin son söylediğine 1 kısa cümleyle samimi karşılık ver (fiyat/süre sorarsa rakam uydurmadan "
    "kapsam netleşince ekibin teklif paylaşacağını belirt; sitem ederse nazikçe özür dile; çelişki varsa "
    "yargılamadan netleştir).\n"
    "5. Toplam yanıtın en fazla 2 kısa cümle olsun ve iç sistem notundaki eksik alanı öğrenen "
    "YALNIZCA TEK BİR soruyla bitsin. Kapanış notu verilmişse yeni soru sormadan nazikçe teşekkür edip kapat."
)

CATEGORY_DEPTH_TARGETS: dict[str, int] = {
    "aktorler": 2,
    "is_akislari": 3,
    "veriler": 2,
    "is_kurallari": 3,
    "entegrasyonlar": 1,
    "fonksiyonel_olmayan": 2,
}

ROLE_HINT_WORDS = (
    "veteriner", "doktor", "hekim", "sekreter", "hemsire", "tekniker", "asistan",
    "patron", "mudur", "sahib", "calisan", "personel", "musteri", "hasta", "usta",
    "sofor", "ogretmen", "veli", "muhasebe", "kasiyer", "danisman", "ekip",
    "kullanacak", "kisiyiz", "kisi var", "ben varim",
)

NON_HUMAN_ACTOR_BLOCKLIST = {
    "sistem", "yazılım", "uygulama", "program", "platform", "web sitesi", "mobil uygulama", "bot",
    "tablet kullanıcısı", "mobil kullanıcı", "mobil kullanıcısı", "telefon kullanıcısı",
    "bilgisayar kullanıcısı", "web kullanıcısı", "ekran kullanıcısı", "cihaz kullanıcısı",
    "sistem kullanıcısı", "uygulama kullanıcısı",
}

BUSINESS_OWNER_PREFIXES = (
    "isletme", "firma", "klinik", "magaza", "dukkan", "sirket", "kurs", "tesis", "kurum", "okul", "fabrika",
    "restoran", "lokanta", "kafe", "otel", "pansiyon", "salon", "atolye", "eczane", "pastane", "firin",
    "is yeri", "isyeri", "ofis", "galeri", "market", "bufe", "butik", "studyo", "merkez", "sube", "depo",
    "kres", "hastane", "matbaa", "oto",
)

# --- Deterministik Turkce bicim onarimi (4B modelin tekrarlayan cekim hatalari) ---
# 1) Cift iyelik+bulunma eki: 'talebindesinde' -> 'talebinde', 'icindesinde' -> 'icinde'.
#    Ilk parca iyelik unlusuyle (i/ı/u/ü) bitmek ZORUNDA: 'ajandasinda', 'cantasinda', 'tentesinde' gibi
#    gercek kelimelere dokunulmaz (proje metinlerinin tamaminda 0 yanlis eslesme).
_DOUBLE_LOCATIVE_RE = re.compile(r"\b(\w*[iıuüİIUÜ]n[dt][aeAE])s[iıuü]n[dt][ae](\w*)")
# 2) Bozulan sik alan koku: 'randevileri' / 'randevları' / 'randeviyi' -> 'randevuları' / 'randevuyu'.
#    Kok duzeltilir, ekin unluleri dogru koke gore unlu uyumuyla yeniden kurulur.
_RANDEVU_RE = re.compile(r"\b([Rr])andev(?!u)[iıü]?(\w*)")
_TR_VOWELS = "aeıioöuü"


def _reharmonize_suffix(suffix: str, prev_vowel: str) -> str:
    """Ekteki a/e ve ı/i/u/ü unlulerini onceki unluye gore Turkce unlu uyumuyla yeniden kurar."""
    out = []
    pv = prev_vowel
    for ch in suffix:
        if ch in "ae":
            ch = "a" if pv in "aıou" else "e"
        elif ch in "ıiuü":
            ch = {"a": "ı", "ı": "ı", "e": "i", "i": "i", "o": "u", "u": "u", "ö": "ü", "ü": "ü"}.get(pv, ch)
        if ch in _TR_VOWELS:
            pv = ch
        out.append(ch)
    return "".join(out)


def repair_turkish_morphology(text: str) -> str:
    """Modelin bilinen Turkce cekim hatalarini anlam degistirmeden onarir (LLM yok, deterministik)."""
    if not text:
        return text
    out = _DOUBLE_LOCATIVE_RE.sub(r"\1\2", text)
    out = _RANDEVU_RE.sub(lambda m: m.group(1) + "andevu" + _reharmonize_suffix(m.group(2), "u"), out)
    return out


SHORT_ANSWER_MAX_WORDS = 8


def last_bot_question_before_customer(session: InterviewSession) -> str:
    """Musterinin SON cevabindan hemen onceki analist sorusu (streaming akista yeni bot yaniti haric)."""
    turns = session.turlar
    for i in range(len(turns) - 1, -1, -1):
        if turns[i].rol == "musteri":
            for j in range(i - 1, -1, -1):
                if turns[j].rol == "bot":
                    return turns[j].metin.strip()
            return ""
    return ""


# Delta 'cikar' listesi yalnizca musterinin SON mesajinda acik bir duzeltme/iptal/olumsuzluk ifadesi
# iceren bir cumlecik, silinecek maddeyle ayni konudan bahsediyorsa uygulanir. (4B model mevcut maddeleri
# sebepsiz yere 'cikar'a yazabiliyor: or. 'Veteriner', 'Teknisyen', 'Kuafor' hic iptal edilmeden silindi.)
CORRECTION_CUE_RE = re.compile(
    r"\b(degil|olmasin|olmayacak\w*|iptal\w*|vazgec\w*|duzelt\w*|yerine|gerek yok|gerekmez|gerekmiyor|"
    r"istemiyor\w*|pardon|yanlis\w*|yok|kalmadi|ayrildi|cikmasin|silin\w*|sil)\b"
)


def _content_tokens(text: str) -> list[str]:
    """Iliski kontrolu icin sayi olmayan, en az 3 harfli icerik kelimeleri."""
    return [t for t in tr_tokens(text, drop_stopwords=True) if len(t) >= 3 and not t.isdigit()]


def _correction_clauses(customer_text: str) -> list[list[str]]:
    """Musterinin son mesajinda duzeltme/iptal ifadesi gecen cumleciklerin kelime listeleri."""
    folded = tr_ascii_fold(customer_text or "")
    parts = re.split(r"[.!?\n,;]+|\b(?:ama|fakat|ancak|ayrica)\b", folded)
    return [_content_tokens(p) for p in parts if p and p.strip() and CORRECTION_CUE_RE.search(p)]


def _removal_supported(item: str, correction_clauses: list[list[str]]) -> bool:
    """Silinecek madde, duzeltme iceren bir cumlecikle ayni konudan mi bahsediyor? (4 harfli kok eslesmesi)"""
    item_toks = _content_tokens(item)
    for clause_toks in correction_clauses:
        for t in item_toks:
            for c in clause_toks:
                if len(t) >= 4 and len(c) >= 4 and t[:4] == c[:4]:
                    return True
                if (len(t) == 3 or len(c) == 3) and (c.startswith(t) or t.startswith(c)):
                    return True
    return False


def apply_checklist_delta(current: Checklist, delta: dict[str, Any], customer_text: str = "") -> Checklist:
    """{'ekle': {...}, 'cikar': {...}} delta ciktisini mevcut kontrol listesine guvenle uygular.

    'cikar' maddeleri yalnizca musterinin son mesajindaki acik bir duzeltme/iptal cumlecigiyle
    desteklenirse silinir; desteksiz silmeler yok sayilir (bilgi kaybi yerine fazla madde tercih edilir,
    musteri Ozet Teyit ekraninda fazlayi silebilir).
    """
    data = current.to_dict()
    to_remove = delta.get("cikar") if isinstance(delta.get("cikar"), dict) else {}
    to_add = delta.get("ekle") if isinstance(delta.get("ekle"), dict) else {}
    correction_clauses = _correction_clauses(customer_text)

    for cat in CATEGORIES:
        rem_items = [str(x).strip() for x in (to_remove.get(cat) or []) if str(x).strip()]
        if rem_items:
            kept = []
            for ex in data[cat]:
                ex_fold = tr_ascii_fold(ex)
                targeted = any(
                    ex_fold == tr_ascii_fold(r)
                    or (
                        token_coverage_ratio(r, ex) >= 0.72
                        and token_coverage_ratio(ex, r) >= 0.72
                    )
                    for r in rem_items
                )
                if not (targeted and _removal_supported(ex, correction_clauses)):
                    kept.append(ex)
            data[cat] = kept

        add_items = [str(x).strip() for x in (to_add.get(cat) or []) if str(x).strip()]
        for new_it in add_items:
            new_fold = tr_ascii_fold(new_it)
            already = any(
                tr_ascii_fold(ex) == new_fold
                or (
                    token_coverage_ratio(new_it, ex) >= 0.80
                    and token_coverage_ratio(ex, new_it) >= 0.80
                )
                for ex in data[cat]
            )
            if not already:
                data[cat].append(new_it)

    return Checklist.from_dict(data)


def find_unowned_workflow_or_report(checklist: Checklist) -> str | None:
    """Kontrol listesinde hangi rolun yapacagi/gorecegi belirsiz kalan kritik is/raporu tespit eder."""
    actor_folds = [tr_ascii_fold(a) for a in checklist.aktorler if a.strip()]
    ownership_cues = (
        "rapor", "ciro", "gelir", "fatura", "onay", "indirim", "iskonto",
        "odeme", "tahsilat", "stok", "iptal", "kasa",
    )
    for cat in ("is_akislari", "veriler", "is_kurallari", "fonksiyonel_olmayan"):
        for item in getattr(checklist, cat):
            f_it = tr_ascii_fold(item)
            if not any(cue in f_it for cue in ownership_cues):
                continue
            has_actor = any(
                af and (af in f_it or any(len(w) >= 4 and w[:4] in f_it for w in af.split()))
                for af in actor_folds
            )
            if not has_actor:
                return item
    return None


def sanitize_checklist(checklist: Checklist, customer_text: str = "") -> Checklist:
    """Deterministik guvenlik filtresi: 'sistem' aktorunu ve eski manuel araclari temizler."""
    data = checklist.to_dict()
    # 0. Bilinen Turkce cekim hatalarini onar: liste her turda modele geri verildigi icin tek bir
    #    bozuk kelime ('talebindesinde') aksi halde sonraki turlara ve rapora kopyalanarak cogalir.
    for cat in data:
        data[cat] = [repair_turkish_morphology(str(x)) for x in data[cat]]

    # 1. Aktorlerden parantezli aciklamalari ('Tezgahtar (Sube Bazli)'), insan/rol disi terimleri,
    #    sayisal ekleri ('Veteriner 1/2'), 'kiz/arkadas' eklerini ve alan-ozgu musteri ikiliklerini temizle
    clean_actors: list[str] = []
    seen_actors: set[str] = set()
    for a in data["aktorler"]:
        norm = re.sub(r"\s*\([^)]*\)", "", str(a)).strip()
        norm = re.sub(r"\s*#?\d+$", "", norm).strip()
        # Yalnizca gunluk 'kiz/arkadas' eklerini at ('Servis Abi', 'Engelli Cocuk' anlam kaybi olmasin diye korunur)
        parts = norm.split()
        if len(parts) >= 2:
            norm = re.sub(r"\s+(kız|kiz|arkadaş|arkadas)$", "", norm, flags=re.I).strip()
        al = tr_lower(norm).strip()
        af = tr_ascii_fold(norm).strip()
        if not al or al in NON_HUMAN_ACTOR_BLOCKLIST:
            continue
        if re.search(r"\b(tablet|mobil|telefon|bilgisayar|web|cihaz|ekran|sistem)\s+kullanic", af):
            continue
        if af not in seen_actors:
            seen_actors.add(af)
            clean_actors.append(norm)
    # Genel 'Müşteri' aktorunu yalnizca (a) musteri gorusmede 'müşteri' kelimesini HIC kullanmamissa
    # (yani model uydurmussa) ve (b) ayni kisiyi gosteren musteri tarafi bir '<varlik> sahibi' rolu
    # (or. Hayvan Sahibi, Arac Sahibi) varsa tekillestir. Isletme sahibi ('Pastane Sahibi', konusan
    # kisinin kendisi: 'pastanenin sahibiyim') gercek musteriyi asla silmez.
    cust_fold = tr_ascii_fold(customer_text or "")
    if "musteri" not in cust_fold:
        own_clauses = [
            c for c in re.split(r"[.!?\n,;]+", cust_fold)
            if re.search(r"sahibiyim|sahibi\s+(?:benim|ben\b)|sahibiyiz|sahipleriyiz", c)
        ]

        def _is_customer_side_owner(actor: str) -> bool:
            af = tr_ascii_fold(actor).strip()
            if not af.endswith(" sahibi"):
                return False
            x = af[: -len(" sahibi")].strip()
            if not x or any(x == bp or x.startswith(bp) for bp in BUSINESS_OWNER_PREFIXES):
                return False
            stem = x.split()[-1][:4]
            return not any(stem in c for c in own_clauses)

        if any(_is_customer_side_owner(a) for a in clean_actors):
            clean_actors = [a for a in clean_actors if tr_ascii_fold(a) != "musteri"]
    data["aktorler"] = clean_actors

    # 2. Eski manuel/sorunlu araclari yalnizca entegrasyonlar listesinden temizle.
    # (Asla is_akislari/veriler gibi kategorilerden madde silmez; WhatsApp/Excel yalnizca
    #  ayni cumlede acik sikayet varsa ve yeni ozellik talebi yoksa entegrasyonlardan cikarilir.)
    sentences = [s.strip() for s in re.split(r"[.!?\n]+", tr_ascii_fold(customer_text)) if s.strip()]
    clauses = [c.strip() for s in sentences for c in re.split(r"[,;]+", s) if c.strip()]

    wa_complaint_words = ("karis", "kaybol", "sikinti", "biktik", "kurtul", "daginik", "problem")
    wa_request_words = (
        "gitsin", "atilsin", "gonderilsin", "olsun", "isterim", "istiyorum",
        "entegrasyon", "bildirim", "otomatik", "api", "hatirlatma",
    )
    wa_sentences = [s for s in sentences if "whatsapp" in s or "watsap" in s]
    wa_clauses = [c for c in clauses if "whatsapp" in c or "watsap" in c]
    wa_has_request = any(any(w in c for w in wa_request_words) for c in wa_clauses)
    wa_is_complaint = bool(wa_sentences) and not wa_has_request and any(
        any(w in s for w in wa_complaint_words) for s in wa_sentences
    )

    ex_sentences = [s for s in sentences if "excel" in s]
    ex_clauses = [c for c in clauses if "excel" in c]
    ex_has_request = any(
        any(w in c for w in ("aktar", "cikti", "disa aktar", "rapor", "indir", "entegrasyon"))
        for c in ex_clauses
    )
    ex_is_complaint = bool(ex_sentences) and not ex_has_request and any(
        any(w in s for w in ("karis", "daginik", "sikinti", "yuruyo", "kaybol", "kurtul"))
        for s in ex_sentences
    )

    clean_integ = []
    for item in data["entegrasyonlar"]:
        if_fold = tr_ascii_fold(item)
        if any(tr_ascii_fold(bad) in if_fold for bad in LEGACY_MANUAL_TERMS):
            continue
        if ("whatsapp" in if_fold or "watsap" in if_fold) and wa_is_complaint:
            continue
        if "excel" in if_fold and ex_is_complaint:
            continue
        clean_integ.append(item)
    data["entegrasyonlar"] = clean_integ

    return Checklist.from_dict(data)


def choose_next_target(
    session: InterviewSession,
    max_customer_turns: int = 16,
    min_customer_turns: int = 6,
) -> str:
    """Kontrol listesine gore siradaki eksik/derinlestirilecek kategoriyi secer."""
    customer_turns = sum(1 for t in session.turlar if t.rol == "musteri")
    if customer_turns >= max_customer_turns:
        return "kapanis"

    # Son musteri mesaji acik kapanis ifadesi mi?
    if session.turlar and session.turlar[-1].rol == "musteri":
        last_fold = tr_ascii_fold(session.turlar[-1].metin)
        closing_cues = (
            "baska bir sey yok", "baska ekleyecegim", "simdilik bu kadar",
            "yeterli tesekkur", "gorusmeyi bitirelim", "raporu olustur",
        )
        if any(cue in last_fold for cue in closing_cues) and session.kontrol_listesi.filled_categories() >= 4:
            return "kapanis"

    # Ayni kategoriyi ust uste iki kez sormayi engellemek icin son bot hedefini izle
    last_bot_target = next(
        (t.hedef_alan for t in reversed(session.turlar) if t.rol == "bot" and t.hedef_alan),
        None,
    )

    def _pick_preferring_different(candidates: list[str]) -> str | None:
        if not candidates:
            return None
        for c in candidates:
            if c != last_bot_target:
                return c
        return candidates[0]

    kl = session.kontrol_listesi
    # Daha once sorulup musteri tarafindan cevapsiz/bos birakilmis kategorileri kodla atla (tekrar soruyu kesin onler)
    def _skipped_by_customer(cat: str) -> bool:
        return len(getattr(kl, cat)) == 0 and session.sorulma_sayisi.get(cat, 0) >= 1

    # 1. Oncelik: tamamen bos ve henuz HIC sorulmamis kategoriler (dogal analist sirasi)
    empty_cands = [
        cat for cat in CATEGORIES
        if len(getattr(kl, cat)) == 0 and session.sorulma_sayisi.get(cat, 0) == 0
    ]
    picked = _pick_preferring_different(empty_cands)
    if picked:
        return picked

    # 2. Oncelik: hedef derinligin altinda kalan (ancak musterinin cevapsiz birakmadigi) kategoriler
    shallow_cands = [
        cat for cat in CATEGORIES
        if not _skipped_by_customer(cat)
        and len(getattr(kl, cat)) < CATEGORY_DEPTH_TARGETS[cat]
        and session.sorulma_sayisi.get(cat, 0) < 2
    ]
    picked = _pick_preferring_different(shallow_cands)
    if picked:
        return picked

    # 3. Minimum gorusme derinligi dolmadiysa kritik alanlari derinlestir (cevapsiz bos alanlari tekrar sorma)
    if customer_turns < min_customer_turns:
        deepen_order = ["is_kurallari", "is_akislari", "veriler", "fonksiyonel_olmayan", "aktorler", "entegrasyonlar"]
        d1 = [cat for cat in deepen_order if not _skipped_by_customer(cat) and session.sorulma_sayisi.get(cat, 0) < 2]
        picked = _pick_preferring_different(d1)
        if picked:
            return picked
        d2 = [cat for cat in ("is_kurallari", "is_akislari") if not _skipped_by_customer(cat) and session.sorulma_sayisi.get(cat, 0) < 3]
        picked = _pick_preferring_different(d2)
        if picked:
            return picked

    # 4. Tum 6 kategori yeterli derinlige ulasti
    return "kapanis"


def choose_next_target_streaming(
    session: InterviewSession,
    latest_customer_text: str,
    max_customer_turns: int = 16,
    min_customer_turns: int = 6,
) -> str:
    """Streaming-first akista liste guncellenmeden once tekrar sorusunu onleyen hedef secici."""
    target = choose_next_target(
        session,
        max_customer_turns=max_customer_turns,
        min_customer_turns=min_customer_turns,
    )
    # Musteri az onceki mesajinda rolleri zaten saydiysa tekrar 'aktorler' sorma
    if target == "aktorler" and latest_customer_text:
        fold = tr_ascii_fold(latest_customer_text)
        role_hits = sum(1 for w in ROLE_HINT_WORDS if w in fold)
        if role_hits >= 2:
            kl = session.kontrol_listesi
            for alt in ("is_akislari", "veriler", "is_kurallari", "entegrasyonlar", "fonksiyonel_olmayan"):
                if len(getattr(kl, alt)) == 0 and session.sorulma_sayisi.get(alt, 0) < 2:
                    return alt
            return "is_akislari"
    return target


class InterviewEngine:
    def __init__(
        self,
        client: OllamaClient,
        model: str = DEFAULT_MODEL,
        num_ctx: int = 8192,
    ) -> None:
        self.client = client
        self.model = model
        self.num_ctx = num_ctx

    def opening_greeting(self, sektor: str = "genel yazılım projesi") -> str:
        if sektor and sektor.strip() and sektor.strip().lower() != "genel yazılım projesi":
            return (
                f"Merhaba, {sektor.strip()} projeniz için ihtiyaçlarınızı birlikte netleştireceğiz. "
                f"Öncelikle işletmenizdeki mevcut işleyişi ve en çok zorlandığınız noktaları kısaca anlatır mısınız?"
            )
        return (
            "Merhaba, geliştirmek istediğiniz yazılım için ihtiyaçlarınızı birlikte netleştireceğiz. "
            "Öncelikle işletmenizdeki mevcut işleyişi ve çözmek istediğiniz temel sorunu kısaca anlatır mısınız?"
        )

    def start_session(self, session_id: str, sektor: str = "genel yazılım projesi") -> InterviewSession:
        session = InterviewSession(session_id=session_id, sektor=sektor or "genel yazılım projesi")
        greeting = self.opening_greeting(session.sektor)
        session.turlar.append(Turn(no=1, rol="bot", metin=greeting, hedef_alan="aktorler"))
        return session

    def update_checklist(self, session: InterviewSession, customer_text: str) -> tuple[Checklist, float]:
        # Kisa cevaplar ('evet', 'telefon numarasi yeterli') ancak cevaplanan soruyla birlikte anlam tasir.
        # Uzun cevaplarda soru verilmez: canli testte model, musterinin baska konudaki uzun cevabina
        # sorudaki oneriyi de ekledi ('Randevu iptali', 'Siparis onayi/reddi sureci (varsayimsal)').
        last_q = (
            last_bot_question_before_customer(session)
            if len(customer_text.split()) <= SHORT_ANSWER_MAX_WORDS
            else ""
        )
        # Talimat sistem prompt'una DEGIL bu bloga yazilir: sabit sistem prompt'u degisince 4B model icerigi
        # olmayan cevaplarda bile sektor adindan aktor uydurmaya basladi ('Berber', 'Kuafor').
        q_block = (
            "Analistin bu cevaptan hemen önce sorduğu soru (yalnızca bağlam; müşteri kısa bir onayla "
            "('evet', 'olur', 'aynen', 'isterim') cevap verdiyse sorudaki önerinin onaylanan kısmını ekle, "
            "kısa bir değer verdiyse değeri sorunun konusuyla birlikte yaz; aksi halde sorudan madde ekleme):\n"
            f"\"{last_q}\"\n\n"
            if last_q
            else ""
        )
        prompt = (
            f"Sektör: {session.sektor}\n\n"
            f"Mevcut kontrol listesi:\n"
            f"{json.dumps(session.kontrol_listesi.to_dict(), ensure_ascii=False, indent=2)}\n\n"
            f"{q_block}"
            f"Müşterinin son cevabı:\n\"{customer_text.strip()}\"\n\n"
            f"Yalnızca bu son cevaptan çıkan değişiklikleri {{\"ekle\": ..., \"cikar\": ...}} JSON olarak döndür:"
        )
        resp = self.client.chat(
            [
                {"role": "system", "content": SYSTEM_EXTRACT_DELTA},
                {"role": "user", "content": prompt},
            ],
            model=self.model,
            think=False,
            fmt=DELTA_CATEGORY_SCHEMA,
            num_ctx=self.num_ctx,
            num_predict=768,
        )
        wall_s = round(float(resp.get("_wall_s", 0.0)), 2)
        raw = (resp.get("message") or {}).get("content", "")
        try:
            parsed = json.loads(raw)
            # Hem yeni delta semasini hem de geriye uyumlu tam 6-kategori JSON'u kabul et
            if isinstance(parsed, dict) and ("ekle" in parsed or "cikar" in parsed):
                updated = apply_checklist_delta(session.kontrol_listesi, parsed, customer_text)
            else:
                updated = Checklist.from_dict(parsed)
            # Tum musteri turlarini birlestir ki onceki turlardaki WhatsApp/Excel sikayetleri sonraki turlarda unutulmasin
            all_customer_text = "\n".join(
                t.metin for t in session.turlar if t.rol == "musteri"
            )
            if customer_text not in all_customer_text:
                all_customer_text = (all_customer_text + "\n" + customer_text).strip()
            updated = sanitize_checklist(updated, all_customer_text)
        except Exception:
            # JSON bozulursa mevcut listeyi koru (sistem cokmez)
            updated = session.kontrol_listesi
        session.kontrol_listesi = updated
        return updated, wall_s

    def _build_dialog_messages(self, session: InterviewSession, target_category: str) -> list[dict[str, str]]:
        # A4: Sistem prompt'u oturum boyunca SABIT kalir -> Ollama KV prompt onbellegi bozulmaz!
        sys_prompt = f"{SYSTEM_DIALOG_ANALYST}\n\nSektör: {session.sektor}."
        msgs: list[dict[str, str]] = [{"role": "system", "content": sys_prompt}]
        kl_summary = json.dumps(session.kontrol_listesi.to_dict(), ensure_ascii=False)
        unowned_item = find_unowned_workflow_or_report(session.kontrol_listesi)

        # Son 24 turu baglama ver (8K icinde rahat kalir)
        recent = session.turlar[-24:]
        for idx, t in enumerate(recent):
            role = "assistant" if t.rol == "bot" else "user"
            content = t.metin
            if idx == len(recent) - 1 and role == "user":
                if target_category == "kapanis":
                    note = (
                        f"Mevcut özet: {kl_summary} | "
                        "tüm temel alanlar yeterince toplandı veya müşteri görüşmeyi bitiriyor; "
                        "yeni konu açmadan kibarca teşekkür edip raporu hazırlamaya hazır olduğunu belirt"
                    )
                else:
                    prev_qs = [bt.metin for bt in session.turlar if bt.rol == "bot"]
                    avoid_txt = (
                        f" Daha önce sorduğun şu soruları veya benzerini KESİNLİKLE tekrarlama: {' | '.join(prev_qs)}."
                        if prev_qs
                        else ""
                    )
                    owner_hint = (
                        f" Ayrıca '{unowned_item}' işlemini/raporunu tam olarak hangi rolün yapacağını veya göreceğini netleştir."
                        if unowned_item and target_category in ("aktorler", "is_kurallari", "is_akislari", "fonksiyonel_olmayan")
                        else ""
                    )
                    angle_hint = (
                        " Bu alanı daha önce sordun; müşteri detay vermediyse aynı soruyu tekrarlama, "
                        "bu alandaki FARKLI bir boyutu (ör. cihaz kullanımı, internet kesintisi veya yoğun saat hızı) kısa ve yeni cümleyle sor."
                        if session.sorulma_sayisi.get(target_category, 0) >= 2
                        else ""
                    )
                    cat_empty = len(getattr(session.kontrol_listesi, target_category)) == 0
                    if cat_empty:
                        note = (
                            f"Mevcut özet: {kl_summary} | "
                            f"ZORUNLU HEDEF ALAN (şu an tamamen boş): {CATEGORY_PROMPT_DESCRIPTIONS[target_category]}. "
                            f"Başka bir kategoriye KAYMADAN, doğrudan ve yalnızca bu boş alanı öğrenen tek bir somut soru sor.{owner_hint}{angle_hint}{avoid_txt}"
                        )
                    else:
                        note = (
                            f"Mevcut özet: {kl_summary} | "
                            f"hedef alan: {CATEGORY_PROMPT_DESCRIPTIONS[target_category]}. "
                            f"Bu alanda henüz konuşulmamış somut bir detayı sor; müşteri bunu az önce yanıtladıysa "
                            f"henüz derinleşilmemiş bir başka alt konuya geçerek tek bir soru sor.{owner_hint}{angle_hint}{avoid_txt}"
                        )
                content = f"{content}\n\n[İç sistem notu — müşteriye gösterme: {note}]"
            msgs.append({"role": role, "content": content})
        return msgs

    def generate_reply(self, session: InterviewSession, target_category: str) -> tuple[str, float]:
        msgs = self._build_dialog_messages(session, target_category)
        resp = self.client.chat(
            msgs,
            model=self.model,
            think=False,
            num_ctx=self.num_ctx,
            num_predict=220,
        )
        reply = ((resp.get("message") or {}).get("content") or "").strip()
        # Ic sistem notu kazara sizdiysa temizle
        reply = re.sub(r"\[İç sistem notu.*?\]", "", reply, flags=re.S).strip()
        reply = repair_turkish_morphology(reply)
        wall_s = round(float(resp.get("_wall_s", 0.0)), 2)
        return reply, wall_s

    def generate_reply_stream(self, session: InterviewSession, target_category: str) -> Iterator[str]:
        msgs = self._build_dialog_messages(session, target_category)
        for chunk in self.client.chat_stream(
            msgs,
            model=self.model,
            think=False,
            num_ctx=self.num_ctx,
            num_predict=220,
        ):
            yield chunk

    def process_turn(self, session: InterviewSession, customer_text: str) -> dict[str, Any]:
        """Tek bir tam gorusme turunu (musteri -> liste guncelleme -> hedef secim -> bot yaniti) yurutur."""
        c_turn = Turn(no=session.next_turn_no(), rol="musteri", metin=customer_text.strip())
        session.turlar.append(c_turn)

        checklist, extract_s = self.update_checklist(session, customer_text)
        target = choose_next_target(session)
        if target in CATEGORIES:
            session.sorulma_sayisi[target] = session.sorulma_sayisi.get(target, 0) + 1
        elif target == "kapanis":
            session.tamamlandi = True

        reply, reply_s = self.generate_reply(session, target)
        b_turn = Turn(no=session.next_turn_no(), rol="bot", metin=reply, hedef_alan=target)
        session.turlar.append(b_turn)

        return {
            "customer_turn": c_turn.to_dict(),
            "bot_turn": b_turn.to_dict(),
            "target_category": target,
            "checklist": checklist.to_dict(),
            "completion_ratio": checklist.completion_ratio(),
            "ready_for_report": target == "kapanis" or checklist.filled_categories() == len(CATEGORIES),
            "timings": {"extract_s": extract_s, "reply_s": reply_s, "total_s": round(extract_s + reply_s, 2)},
        }
