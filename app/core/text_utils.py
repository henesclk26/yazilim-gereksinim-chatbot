"""Turkce metin normalizasyonu, bulanik kanit dogrulama ve totoloji tespiti."""
from __future__ import annotations

import re
from difflib import SequenceMatcher
from typing import Iterable

TR_ASCII_MAP = str.maketrans("çğıöşüâîû", "cgiosuaiu")

TR_STOPWORDS = {
    "ve", "veya", "ya", "da", "de", "ile", "icin", "olarak", "bir", "bu", "su", "o",
    "ama", "fakat", "ancak", "gibi", "kadar", "gore", "sonra", "once", "uzerinden",
    "uzerinde", "icinde", "disinda", "daha", "cok", "az", "en", "her", "tum", "butun",
    "ise", "ki", "mi", "mu", "mı", "mü", "var", "yok", "olsun", "olmalı", "olmali",
    "istiyorum", "edilir", "edilmeli", "yapilir", "yapilmali", "yapabilmeli",
    "sistem", "sistemde", "sistemin", "uygulama", "uygulamadan", "bilgi", "bilgileri",
    "bilgisi", "kayit", "kaydi", "kayitlari", "islem", "islemleri", "surec", "sureci",
    "durum", "durumunda", "sekilde", "olarak", "gerekmektedir", "gerekiyor", "lazim",
    "yani", "mesela", "ornegin", "bi", "bide", "falan", "filan", "iste", "artik",
    "zaten", "hemen", "sadece", "yalnizca", "ayrica", "hem", "bunun", "onun", "bizim",
    "ben", "biz", "siz", "sen", "onlar", "kendi", "ilgili", "ayri", "farkli",
}

# Buyuk harfi korunacak bilinen ozel isim/kisaltma deseni (virgul sonrasi kucultmede korunur)
PRESERVE_UPPER_PREFIXES = (
    "SMS", "KVKK", "MEB", "MEBBİS", "SGK", "TC", "PD", "PDF", "QR", "POS", "GPS",
    "API", "RBAC", "2FA", "OTP", "TL", "VUK", "MB", "GB", "B2B", "B2C", "IBAN",
    "Android", "iOS", "iPad", "iPhone", "WhatsApp", "Excel", "Mikro", "Logo",
    "Paraşüt", "Dia", "Mobiliz", "Dentsoft", "Arvento", "Medula", "Bluetooth",
    "Yurtiçi", "Param", "Sahibinden", "Hepsiemlak", "Yemeksepeti",
    "Ingenico", "Verifone", "Beko", "Hugin", "PayTR", "Stripe", "Google",
    "Instagram", "Trendyol", "Hepsiburada", "Getir",
)


def tr_lower(text: str) -> str:
    """Turkce I/İ uyumlu kucuk harf donusumu."""
    return text.replace("İ", "i").replace("I", "ı").lower()


def tr_ascii_fold(text: str) -> str:
    """Karsilastirma icin Turkce kucuk harf + aksan/diyakritik katlama."""
    return tr_lower(text).translate(TR_ASCII_MAP)


TR_WORD_NUMBERS: list[tuple[str, str]] = [
    (r"\byuzde\s+(\d+)\b", r"%\1"),
    (r"\byuzde\s+on\b", "%10"),
    (r"\byuzde\s+yirmi\b", "%20"),
    (r"\byuzde\s+yirmi\s+bes\b", "%25"),
    (r"\byuzde\s+otuz\b", "%30"),
    (r"\byuzde\s+kirk\b", "%40"),
    (r"\byuzde\s+elli\b", "%50"),
    (r"\byuzde\s+bes\b", "%5"),
    (r"\b(\d+)\s+bin\b", lambda m: str(int(m.group(1)) * 1000)),
    (r"\bon\s+bes\b", "15"),
    (r"\byirmi\s+dort\b", "24"),
    (r"\byirmi\s+bes\b", "25"),
    (r"\bkirk\s+sekiz\b", "48"),
    (r"\biki\b", "2"),
    (r"\buc\b", "3"),
    (r"\bdort\b", "4"),
    (r"\bbes\b", "5"),
    (r"\balti\b", "6"),
    (r"\byedi\b", "7"),
    (r"\bsekiz\b", "8"),
    (r"\bdokuz\b", "9"),
    (r"\bon\b", "10"),
    (r"\byirmi\b", "20"),
    (r"\botuz\b", "30"),
    (r"\bkirk\b", "40"),
    (r"\belli\b", "50"),
    (r"\baltmis\b", "60"),
    (r"\byuz\b", "100"),
]


def normalize_turkish_numbers(folded_text: str) -> str:
    """B6: Yaziyla yazilan Turkce sayilari ('uc' -> '3', 'yuzde 10' -> '%10') tek bicime cevirir."""
    out = re.sub(r"(\d)\.(\d{3})\b", r"\1\2", folded_text)
    for pat, repl in TR_WORD_NUMBERS:
        out = re.sub(pat, repl, out)
    return out


def tr_tokens(text: str, *, drop_stopwords: bool = True, min_len: int = 2) -> list[str]:
    """Turkce metni normalize edilmis kelime listesine cevirir."""
    folded = normalize_turkish_numbers(tr_ascii_fold(text))
    raw = re.findall(r"[a-z0-9%]+", folded)
    out = []
    for tok in raw:
        if len(tok) < min_len and not tok.isdigit():
            continue
        if drop_stopwords and tok in TR_STOPWORDS:
            continue
        out.append(tok)
    return out


def stem_like(tok: str) -> str:
    """Ekli Turkce kelimelerde kaba govde eslestirmesi icin ilk 5 karakter yaklasimi."""
    if tok.isdigit() or len(tok) <= 5:
        return tok
    return tok[:5]


def extract_numbers(text: str) -> set[str]:
    """Metindeki anlamli sayisal ifadeleri (5000, 3, %10, 24 vb.) cikarir."""
    folded = normalize_turkish_numbers(tr_ascii_fold(text))
    raw_nums = set(re.findall(r"%?\d+", folded))
    nums = set(raw_nums)
    for n in raw_nums:
        if n.startswith("%"):
            nums.add(n.lstrip("%"))
    return nums


def token_coverage_ratio(needle_text: str, haystack_text: str) -> float:
    """needle_text icindeki icerik kelimelerinin haystack_text'te kapsanma orani (0..1)."""
    n_toks = tr_tokens(needle_text, drop_stopwords=True)
    if not n_toks:
        return 1.0
    h_toks = tr_tokens(haystack_text, drop_stopwords=False)
    h_set = set(h_toks)
    h_stems = {stem_like(t) for t in h_toks}

    matched = 0.0
    for tok in n_toks:
        if tok in h_set:
            matched += 1.0
        elif not tok.isdigit() and len(tok) >= 4 and stem_like(tok) in h_stems:
            matched += 0.85
    return min(1.0, matched / len(n_toks))


def verify_quote_in_turns(
    quote: str,
    turns: Iterable[dict],
    *,
    role_filter: str | None = "musteri",
    min_score: float = 0.52,
) -> dict:
    """Verilen kanit alintisinin belirtilen roldeki turlarda gecip gecmedigini dogrular.

    Donus:
      verified (bool), score (float), source_turns (list[int]),
      best_snippet (str), matched_role (str)
    """
    q_clean = (quote or "").strip().strip("\"'«»“”")
    if len(q_clean) < 3:
        return {
            "verified": False,
            "score": 0.0,
            "source_turns": [],
            "best_snippet": "",
            "matched_role": "none",
        }

    q_fold = re.sub(r"\s+", " ", tr_ascii_fold(q_clean)).strip()
    q_toks = tr_tokens(q_clean, drop_stopwords=True)

    best_score = 0.0
    best_turn = None
    best_snippet = ""
    best_role = "none"
    matching_turns: list[int] = []

    for t in turns:
        rol = t.get("rol", "")
        if role_filter is not None and rol != role_filter:
            continue
        t_text = t.get("metin", "")
        t_fold = re.sub(r"\s+", " ", tr_ascii_fold(t_text)).strip()
        if not t_fold:
            continue

        # 1. Tam alt-dize eslesmesi (3 harfli kisaltmalarda kelime siniri ile)
        if (len(q_fold) >= 4 and q_fold in t_fold) or (
            len(q_fold) == 3 and re.search(rf"\b{re.escape(q_fold)}\b", t_fold)
        ):
            score = 1.0
        else:
            # 2. Icerik kelimesi + govde kapsama orani
            cov = token_coverage_ratio(q_clean, t_text) if q_toks else 0.0
            # 3. Kayan pencere karakter benzerligi (kisa alintilar uzun tur icinde aranir)
            win_len = max(len(q_fold), 12)
            seq_best = 0.0
            if len(t_fold) <= win_len + 20:
                seq_best = SequenceMatcher(None, q_fold, t_fold).ratio()
            else:
                step = max(6, win_len // 4)
                for pos in range(0, max(1, len(t_fold) - win_len + 1), step):
                    chunk = t_fold[pos : pos + win_len + 12]
                    r = SequenceMatcher(None, q_fold, chunk).ratio()
                    if r > seq_best:
                        seq_best = r
            score = max(cov * 0.92, seq_best, 0.6 * cov + 0.4 * seq_best)

        if score >= min_score:
            matching_turns.append(int(t["no"]))
        if score > best_score:
            best_score = score
            best_turn = int(t["no"])
            best_snippet = t_text.strip()
            best_role = rol

    verified = best_score >= min_score
    if verified and best_turn is not None and best_turn not in matching_turns:
        matching_turns.insert(0, best_turn)

    return {
        "verified": verified,
        "score": round(best_score, 3),
        "source_turns": sorted(set(matching_turns)),
        "best_snippet": best_snippet[:240],
        "matched_role": best_role if verified else "none",
    }


def is_tautology(amac: str, ozellik: str, threshold: float = 0.66) -> tuple[bool, float]:
    """Amac ve ozellik ifadelerinin neredeyse ayni/totolojik olup olmadigini olcer."""
    a_fold = re.sub(r"\s+", " ", tr_ascii_fold(amac)).strip()
    o_fold = re.sub(r"\s+", " ", tr_ascii_fold(ozellik)).strip()
    if not a_fold or not o_fold:
        return True, 1.0

    seq_sim = SequenceMatcher(None, a_fold, o_fold).ratio()

    a_toks = {stem_like(t) for t in tr_tokens(amac, drop_stopwords=True)}
    o_toks = {stem_like(t) for t in tr_tokens(ozellik, drop_stopwords=True)}
    if a_toks and o_toks:
        jacc = len(a_toks & o_toks) / len(a_toks | o_toks)
        overlap_min = len(a_toks & o_toks) / min(len(a_toks), len(o_toks))
    else:
        jacc = seq_sim
        overlap_min = seq_sim

    score = max(seq_sim, jacc, 0.5 * jacc + 0.5 * overlap_min if len(a_toks & o_toks) >= 2 else 0.0)
    is_dup = (score >= threshold) or (a_fold == o_fold)
    return is_dup, round(score, 3)


def tr_lower_leading(text: str) -> str:
    """Virgulden sonra gelen yan cumleciklerde ozel isim degilse ilk harfi kucultur."""
    s = text.strip()
    if not s:
        return s
    for pref in PRESERVE_UPPER_PREFIXES:
        if s.startswith(pref) and (len(s) == len(pref) or not s[len(pref)].isalpha()):
            return s
    first_word = re.split(r"[\s/'-]", s, maxsplit=1)[0]
    # Tamami buyuk kisaltma (or. SMS, TC, PD, POS, IBAN)
    if len(first_word) >= 2 and first_word.isupper():
        return s
    # Karma buyuk-kucuk harfli marka (or. PayTR, WhatsApp, MacOS, eFatura) veya yabanci harf (q/w/x)
    if any(ch.isupper() for ch in first_word[1:]) or any(ch in "qwxQWX" for ch in first_word):
        return s
    # ASCII 'I' ile baslayan kelimeler:
    # 1. Yerli 'ı-' kokleri ('Isı', 'Işık', 'Islak', 'Irmak', 'Izgara' vb.) -> 'ı'
    # 2. Noktasi unutulmus Turkce 'İ-' kelimeleri ('Imza', 'Iptal', 'Islem', 'Indirim' vb.) -> 'i'
    # 3. Digerleri (yabanci marka/ozel ad: 'Ingenico', 'Instagram', 'Ininal' vb.) -> buyuk 'I' korunur
    first = s[0]
    if first == "I" and len(first_word) >= 2:
        rest_low = first_word[1:].lower()
        # 1. Gercek yerli noktasiz 'ı-' kokleri ('Isı', 'Işık', 'Islak', 'Irmak', 'Izgara' vb.)
        if any(rest_low.startswith(p) for p in ("sı", "şı", "sla", "sma", "rma", "zga", "ssız", "spa", "hla", "lgı", "stı")):
            return "ı" + s[1:]
        # 2. Noktasi unutulmus Turkce 'İ-' kelimeleri ('Imza', 'Iptal', 'Islem', 'Indirim', 'Izin' vb.)
        ascii_dotted_i_prefixes = (
            "mza", "ptal", "ndirim", "zin", "lac", "laç", "rsaliye", "skonto", "slem", "şlem",
            "slet", "şlet", "sci", "şçi", "syeri", "şyeri", "letisim", "letişim", "ade", "cra",
            "dari", "hale", "ki", "kinci", "lan", "lgili", "lk", "lce", "lçe", "mkan", "ncele",
            "nsan", "sim", "stek", "stisna", "tiraz", "yile", "cerik", "çerik", "htiyac",
            "htiyaç", "leri", "statistik",
        )
        if rest_low in ("s", "ş") or any(rest_low.startswith(p) for p in ascii_dotted_i_prefixes):
            return "i" + s[1:]
        return s
    lowered = "i" if first == "İ" else ("ı" if first == "I" else first.lower())
    return lowered + s[1:]


def clean_story_fields(aktor: str, amac: str, ozellik: str) -> tuple[str, str, str]:
    """User Story alanlarindaki kalip kirliligini ve ek pürüzlerini deterministik temizler."""
    a = re.sub(r"^bir\s+", "", (aktor or "").strip(), flags=re.I)
    a = re.sub(r"\s+olarak\s*,?$", "", a, flags=re.I).strip(" ,.")

    m = re.sub(r"^için\s+", "", (amac or "").strip(), flags=re.I)
    m = re.sub(r"\s+için\s*,?$", "", m, flags=re.I).strip(" ,.")
    m = tr_lower_leading(m)

    o = re.sub(r"\s+istiyorum\.?$", "", (ozellik or "").strip(), flags=re.I).strip(" ,.")
    # Nadiren 3. sahis tam cumle ('sistem ... -melidir') gelirse mastara yaklastir
    o = re.sub(r"^sistem\s*,?\s+", "", o, flags=re.I)
    o = re.sub(r"(abil|ebil)melidir$", r"\1mek", o, flags=re.I)
    o = re.sub(r"(mal|mel)ıdır$", lambda match: "mak" if "a" in match.group(1).lower() else "mek", o, flags=re.I)
    o = re.sub(r"(abil|ebil)meli$", r"\1mek", o, flags=re.I)
    o = re.sub(r"(mal|mel)ıyım$", lambda match: "mak" if "a" in match.group(1).lower() else "mek", o, flags=re.I)
    o = tr_lower_leading(o)
    return a, m, o


RECIPIENT_ACTOR_KEYWORDS = (
    "musteri", "veli", "hasta", "kursiyer", "uye", "sakin", "hayvan sahibi", "arac sahibi", "alici",
)


def fix_recipient_notification_direction(aktor: str, ozellik: str) -> str:
    """B5: Musteri/veli/hasta gibi dis alici rollerinde 'bildirim/SMS gondermek' yonunu 'almak' yapar."""
    a_fold = tr_ascii_fold(aktor)
    if not any(rk in a_fold for rk in RECIPIENT_ACTOR_KEYWORDS):
        return ozellik
    if "temsilci" in a_fold or "danisman" in a_fold or "hizmet" in a_fold:
        return ozellik
    # Or: "WhatsApp üzerinden bildirim göndermek" -> "WhatsApp üzerinden bildirim almak"
    fixed = re.sub(
        r"\b(otomatik\s+)?(SMS|sms|bildirim|bilgilendirme|hatırlatma|mesaj|uyarı|bilgi)"
        r"([ıiuü]|s[ıiuü]|lar[ıi]|ler[i]|'i|'ı)?\s+(göndermek|iletmek|atmak|yollamak|bildirmek)$",
        lambda m: f"{m.group(1) or ''}{m.group(2)}{m.group(3) or ''} almak",
        ozellik.strip(),
        flags=re.I,
    )
    if fixed == ozellik.strip():
        fixed = re.sub(
            r"(üzerinden|ile|olarak)\s+bildirmek$",
            r"\1 bildirim almak",
            ozellik.strip(),
            flags=re.I,
        )
    return fixed


def render_story_sentence(aktor: str, amac: str, ozellik: str) -> str:
    a, m, o = clean_story_fields(aktor, amac, ozellik)
    return f"Bir {a} olarak, {m} için {o} istiyorum."
