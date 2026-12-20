"""Gorusme sonunda musteriye gosterilen sade dilli 'hazirlayacagimiz sistem' ozeti.

Teknik rapordan (User Story) bagimsizdir ve dondurulmus rapor pipeline'ina dokunmaz.
Guvenlik ilkesi: musteriye soz verilen metin oldugu icin model serbest yazi YAZMAZ.
- Her cumle kontrol listesindeki numarali maddelere ([I2, V1]) baglanmak zorundadir; baglanamayan satir atilir.
- Kaynak maddelerde olmayan sayi veya kanal/marka adi iceren cumle, kaynak maddenin kendi metniyle degistirilir.
- Cumle bagli oldugu maddenin sayisini (veya bilgi adini) dusurduyse o madde kapsanmamis sayilir.
- Daha once anlatilmis bir maddeye donen satir atilir (tekrar / yanlis eslestirme).
- Modelin atladigi her madde kendi metniyle eklenir (eksiksizlik).
- Musterinin sozlerinde gecmeyen (rozet: ⚠) maddeler ayri 'teyit' listesinde gosterilir.
- Kisiler (aktorler) modele yazdirilmaz; listeden aynen gosterilir.
"""
from __future__ import annotations

import re
import time
from typing import Any, Iterator

from .interviewer import repair_turkish_morphology
from .models import Checklist
from .text_utils import extract_numbers, tr_ascii_fold, tr_tokens

SUMMARY_INTRO = "Anlattıklarınıza göre işletmeniz için hazırlayacağımız sistem şöyle olacak:"

# Kategori -> (madde numarasi oneki, musteriye gosterilecek bolum basligi, modele verilen kisa ipucu)
SUMMARY_SECTIONS: list[tuple[str, str, str, str]] = [
    ("aktorler", "A", "Sistemde yer alacak kişiler", "kişi"),
    ("is_akislari", "I", "Neler yapılabilecek", "yapılacak iş"),
    ("veriler", "V", "Sistemde tutulacak bilgiler", "tutulacak bilgi"),
    ("is_kurallari", "K", "Sistemin uyacağı kurallar", "kural"),
    ("entegrasyonlar", "E", "Bağlantılar ve bildirimler", "bağlantı / bildirim kanalı"),
    ("fonksiyonel_olmayan", "N", "Nasıl çalışacak", "hız / cihaz / kullanım şartı"),
]
_PREFIX_TO_CAT = {p: c for c, p, _, _ in SUMMARY_SECTIONS}

# Kaynak maddede yoksa cumleye eklenmesine izin verilmeyen kanal / marka / program adlari
CHANNEL_WORDS = (
    "whatsapp", "watsap", "sms", "e-posta", "eposta", "e posta", "mail", "email", "e-mail",
    "yemeksepeti", "getir", "trendyol", "hepsiburada", "ingenico", "pos", "e-fatura", "efatura",
    "e fatura", "mikro", "excel", "iyzico", "paytr", "netgsm", "logo", "parasut", "instagram",
    "facebook", "telegram", "google",
)

SYSTEM_CUSTOMER_SUMMARY = (
    "Sen teknik bilgisi olmayan bir esnafa, onunla yapılan görüşmeden çıkan yazılımı anlatan nazik bir "
    "Türk iş analistisin. Sana numaralı maddeler verilecek. Her maddeyi (ya da aynı konudaki birkaç maddeyi "
    "birlikte) tek, kısa ve sade bir Türkçe cümleye çevir.\n"
    "Kesin kurallar:\n"
    "1. Her satır şu biçimde olsun: [madde numaraları] cümle\n"
    "   Örnek: [K1] Siparişler en az 1 gün önceden alınacak.\n"
    "   Örnek: [V2, V3] Her siparişte alıcının adı ve adresi kaydedilecek.\n"
    "2. YALNIZCA maddelerde yazanı anlat; maddede olmayan özellik, kanal, program, sayı veya süre EKLEME.\n"
    "3. İşletmenin sahibine 'siz', onun müşterilerine 'müşterileriniz' de. Gelecek zaman kullan "
    "('...gidecek', '...görebileceksiniz', '...kaydedilecek').\n"
    "4. Teknik kelime kullanma: aktör, entegrasyon, veri, veritabanı, API, modül, fonksiyonel, senkronizasyon, "
    "performans gibi kelimeler yerine günlük Türkçe kullan.\n"
    "5. Her maddeyi en az bir kez kullan; aynı türden bilgileri (ad, telefon, adres gibi) tek cümlede birleştir "
    "ama birleştirirken hiçbir sayıyı, süreyi veya bilgi adını düşürme ('tüm bilgiler' gibi genel söz yazma).\n"
    "6. Maddede ne için kullanılacağı yazmayan kanal veya programın (ör. yalnızca 'SMS') amacını tahmin etme; "
    "sadece adını söyle.\n"
    "7. Cümle en fazla 20 kelime olsun. Başlık, açıklama veya madde işareti yazma; yalnızca satırları yaz."
)

_LINE_RE = re.compile(r"^\s*(?:[-*•]\s*)?\[\s*([A-Za-z]\d+(?:\s*[,;]\s*[A-Za-z]\d+)*)\s*\]\s*[:\-–]?\s*(.+?)\s*$")


def section_title(cat: str) -> str:
    for c, _, title, _ in SUMMARY_SECTIONS:
        if c == cat:
            return title
    return cat


def checklist_items(checklist: Checklist) -> list[dict[str, str]]:
    """Kontrol listesini numarali maddelere cevirir: [{'id': 'I1', 'kategori': 'is_akislari', 'metin': ...}]."""
    items: list[dict[str, str]] = []
    for cat, prefix, _, _ in SUMMARY_SECTIONS:
        for i, txt in enumerate(getattr(checklist, cat)):
            if str(txt).strip():
                items.append({"id": f"{prefix}{i + 1}", "kategori": cat, "metin": str(txt).strip()})
    return items


def build_summary_prompt(sektor: str, checklist: Checklist, ungrounded_ids: set[str] | None = None) -> str:
    """Musterinin acikca soylemedigi (rozet ⚠) maddeler ayri blokta verilir; boylece model onlari musterinin
    soyledikleriyle ayni cumlede birlestirmez ve soylenen bilgi 'teyit' kutusuna kaymaz."""
    ungrounded = ungrounded_ids or set()
    items = [it for it in checklist_items(checklist) if it["kategori"] != "aktorler"]
    hint = {c: h for c, _, _, h in SUMMARY_SECTIONS}
    actors = ", ".join(a for a in checklist.aktorler if a.strip()) or "-"

    def fmt(group):
        return "\n".join(f"{it['id']} ({hint[it['kategori']]}): {it['metin']}" for it in group)

    said = [it for it in items if it["id"] not in ungrounded]
    unsure = [it for it in items if it["id"] in ungrounded]
    body = "Maddeler:\n" + (fmt(said) or "-")
    if unsure:
        body += (
            "\n\nMüşteriye ayrıca teyit ettirilecek maddeler (bunları yukarıdaki maddelerle aynı cümlede "
            "birleştirme, kendi aralarında birleştirebilirsin):\n" + fmt(unsure)
        )
    return (
        f"Sektör: {sektor}\n"
        f"Sistemi kullanacak kişiler (yalnızca bağlam): {actors}\n\n"
        + body + "\n\n"
        "Bu maddeleri kurallara göre sade cümlelere çevir; her satır [madde numaraları] ile başlasın:"
    )


def _mentions(word: str, folded: str) -> bool:
    return re.search(r"(?<![a-z0-9])" + re.escape(word) + r"(?![a-z0-9])", folded) is not None


# Cumlede yaziyla gecen sayilar ('bir hafta', 'ucten fazla'); yalnizca 'kaynak sayisi dusmus mu' kontrolunde
# kullanilir, bu yuzden bilerek hosgorulu (onek eslesmesi). 'on'/'yuz' gibi kisa kokler yalnizca tam kelimeyle.
_WORD_NUMBERS = {
    "bir": "1", "iki": "2", "uc": "3", "dort": "4", "bes": "5", "alti": "6", "yedi": "7", "sekiz": "8",
    "dokuz": "9", "yirmi": "20", "otuz": "30", "kirk": "40", "elli": "50", "altmis": "60", "yetmis": "70",
    "seksen": "80", "doksan": "90",
}
_EXACT_WORD_NUMBERS = {"on": "10", "yuz": "100", "bin": "1000"}


def _sentence_numbers(sentence: str) -> set[str]:
    nums = {n.lstrip("%") for n in extract_numbers(sentence)}
    for w in re.findall(r"[a-z]+", tr_ascii_fold(sentence)):
        if w in _EXACT_WORD_NUMBERS:
            nums.add(_EXACT_WORD_NUMBERS[w])
        for stem, val in _WORD_NUMBERS.items():
            if w.startswith(stem):
                nums.add(val)
    return nums


def represents_source(sentence: str, source: str, kategori: str) -> bool:
    """Cumle kaynak maddeyi bilgi kaybetmeden yansitiyor mu? (sayilari korunmus; bilgi adlari gecmis)"""
    need = {n.lstrip("%") for n in extract_numbers(source)}
    if need and not need <= _sentence_numbers(sentence):
        return False
    if kategori == "veriler":
        toks = [t for t in tr_tokens(source, drop_stopwords=True) if len(t) >= 3 and not t.isdigit()]
        if toks:
            s_toks = tr_tokens(sentence, drop_stopwords=False)
            hit = sum(
                1 for t in toks
                if any((st[:4] == t[:4]) if len(t) >= 4 else st.startswith(t) for st in s_toks)
            )
            if hit / len(toks) <= 0.5:
                return False
    return True


def check_sentence(sentence: str, sources: list[str]) -> str | None:
    """Cumle kaynak maddelerde olmayan bir sayi veya kanal/marka adi iceriyorsa sebebini dondurur."""
    src = " ".join(sources)
    extra_nums = extract_numbers(sentence) - extract_numbers(src)
    if extra_nums:
        return "kaynakta olmayan sayı: " + ", ".join(sorted(extra_nums))
    s_fold, src_fold = tr_ascii_fold(sentence), tr_ascii_fold(src)
    extra_ch = [w for w in CHANNEL_WORDS if _mentions(w, s_fold) and not _mentions(w, src_fold)]
    if extra_ch:
        return "kaynakta olmayan kanal/program: " + ", ".join(extra_ch)
    return None


class _SummaryBuilder:
    def __init__(self, checklist: Checklist, ungrounded_ids: set[str]) -> None:
        self.items = checklist_items(checklist)
        self.by_id = {it["id"]: it for it in self.items}
        self.ungrounded = set(ungrounded_ids)
        self.covered: set[str] = set()
        self.seen_text: set[str] = set()
        self.maddeler: list[dict[str, Any]] = []
        self.stats = {
            "model_satir": 0, "gecersiz_satir": 0, "tekrar_satir": 0, "kaynakla_degisen": 0, "eksik_yansitilan": 0,
            "kapsanmayan_madde": 0,
        }

    def _make(self, ids: list[str], metin: str, kaynak_metin: bool, not_: str = "") -> dict[str, Any] | None:
        key = tr_ascii_fold(metin).strip(" .")
        if not key or key in self.seen_text:
            self.covered.update(ids)
            return None
        self.seen_text.add(key)
        self.covered.update(ids)
        madde = {
            "kategori": self.by_id[ids[0]]["kategori"],
            "metin": metin,
            "kaynaklar": ids,
            "teyit": any(i in self.ungrounded for i in ids),
            "kaynak_metin": kaynak_metin,
        }
        if not_:
            madde["not"] = not_
        self.maddeler.append(madde)
        return madde

    def actor_maddeler(self) -> list[dict[str, Any]]:
        out = []
        for it in self.items:
            if it["kategori"] == "aktorler":
                m = self._make([it["id"]], it["metin"], kaynak_metin=True)
                if m:
                    out.append(m)
        return out

    def from_line(self, line: str) -> dict[str, Any] | None:
        m = _LINE_RE.match(line)
        if not m:
            if line.strip():
                self.stats["gecersiz_satir"] += 1
            return None
        ids = []
        for raw in re.split(r"[,;]", m.group(1)):
            i = raw.strip().upper()
            if i in self.by_id and self.by_id[i]["kategori"] != "aktorler" and i not in ids:
                ids.append(i)
        sentence = repair_turkish_morphology(m.group(2).strip().strip('"').strip())
        if not ids or not sentence:
            self.stats["gecersiz_satir"] += 1
            return None
        self.stats["model_satir"] += 1
        # Daha once anlatilmis bir maddeye donen satir atilir: hem tekrar olur hem de model bu satirlarda maddeleri
        # yanlis eslestirmeye meyilli (ör. 'randevu talepleri mobil cihazdan görüntülenecek'). Satirin yeni
        # maddeleri varsa sonda kendi metinleriyle eklenir.
        if any(i in self.covered for i in ids):
            self.stats["tekrar_satir"] += 1
            return None
        sources = [self.by_id[i]["metin"] for i in ids]
        problem = check_sentence(sentence, sources)
        if problem:
            self.stats["kaynakla_degisen"] += 1
            return self._make(ids, "; ".join(sources), kaynak_metin=True, not_=problem)
        # Cumlenin sayisini/bilgi adini dusurdugu maddeler kapsanmis sayilmaz; sonda kendi metniyle eklenir
        kept = [i for i in ids if represents_source(sentence, self.by_id[i]["metin"], self.by_id[i]["kategori"])]
        if len(kept) < len(ids):
            self.stats["eksik_yansitilan"] += len(ids) - len(kept)
        if not kept:
            return None
        return self._make(kept, sentence, kaynak_metin=False)

    def uncovered(self) -> list[dict[str, Any]]:
        out = []
        for it in self.items:
            if it["id"] not in self.covered:
                self.stats["kapsanmayan_madde"] += 1
                m = self._make([it["id"]], repair_turkish_morphology(it["metin"]), kaynak_metin=True)
                if m:
                    out.append(m)
        return out

    def result(self, wall_s: float, error: str | None) -> dict[str, Any]:
        # Musteriye tek bir butun olarak gosterilir; teyitsiz maddeler kendi bolumunde, akis sirasiyla durur
        # (madde bazinda 'teyit' bayragi analist icin korunur). Sonda tumu icin tek bir 'dogru mu?' sorulur.
        bolumler = []
        for cat, _, title, _ in SUMMARY_SECTIONS:
            ms = [m for m in self.maddeler if m["kategori"] == cat]
            if ms:
                bolumler.append({"kategori": cat, "baslik": title, "maddeler": ms})
        return {
            "giris": SUMMARY_INTRO,
            "bolumler": bolumler,
            "teyit_sayisi": sum(1 for m in self.maddeler if m["teyit"]),
            "telemetry": {**self.stats, "wall_s": round(wall_s, 2), "hata": error},
        }


def stream_customer_summary(
    client: Any,
    *,
    model: str,
    sektor: str,
    checklist: Checklist,
    ungrounded_ids: set[str] | None = None,
    num_ctx: int = 8192,
) -> Iterator[dict[str, Any]]:
    """Ozeti satir satir uretir: her dogrulanan cumle icin {'type': 'madde'}, sonda {'type': 'done'}."""
    t0 = time.perf_counter()
    b = _SummaryBuilder(checklist, ungrounded_ids or set())
    for m in b.actor_maddeler():
        yield {"type": "madde", "madde": m}

    error: str | None = None
    if any(it["kategori"] != "aktorler" for it in b.items):
        buf = ""
        try:
            for chunk in client.chat_stream(
                [
                    {"role": "system", "content": SYSTEM_CUSTOMER_SUMMARY},
                    {"role": "user", "content": build_summary_prompt(sektor, checklist, ungrounded_ids)},
                ],
                model=model,
                think=False,
                num_ctx=num_ctx,
                num_predict=1400,
            ):
                buf += chunk
                while "\n" in buf:
                    line, buf = buf.split("\n", 1)
                    m = b.from_line(line)
                    if m:
                        yield {"type": "madde", "madde": m}
            if buf.strip():
                m = b.from_line(buf)
                if m:
                    yield {"type": "madde", "madde": m}
        except Exception as exc:  # model hatasinda kalan maddeler kaynak metinleriyle tamamlanir
            error = f"Model özeti tamamlanamadı: {exc}"

    for m in b.uncovered():
        yield {"type": "madde", "madde": m}
    yield {"type": "done", "summary": b.result(time.perf_counter() - t0, error)}
