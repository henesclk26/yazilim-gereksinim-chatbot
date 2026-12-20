"""4 Katmanli Dogrulamali User Story ve Gizli Gereksinim Rapor Motoru.

Katmanlar:
  1. Dinamik JSON Schema (aktor alani yalnizca kontrol listesindeki insan/rol aktorleri enum'u;
     'Bir sistem olarak' yapilandirilmis olarak imkansiz) + Totoloji yakalama & tekil onarim.
  2. Kanit (kanit) alani zorunlulugu + musteri turlari uzerinde bulanik transkript dogrulamasi
     (uydurma/analist-sorusu sizintisi tespiti + aciklanabilirlik).
  3. Kontrol listesine dayali kapsama dongusu (eksik kalan kontrol listesi maddeleri icin
     en fazla 2 hedefli mini cagri ile tam kapsama guvencesi).
  4. Kural tabanli deterministik gizli gereksinim tetikleyicileri (9 genel yazilim muhendisligi
     risk sinifi: KVKK, RBAC, Audit Log, Eszamanlilik, Cevrimdisi, Yasal Saklama, Yedekleme,
     Surumleme/Devir, Hesap/Link Guvenligi).
"""
from __future__ import annotations

import json
import re
import time
from typing import Any

from .interviewer import NON_HUMAN_ACTOR_BLOCKLIST
from .models import (
    CATEGORIES,
    DEFAULT_MODEL,
    Checklist,
    EvidenceMatch,
    HiddenRequirement,
    PipelineTelemetry,
    ReportResult,
    UserStory,
)
from .ollama_client import OllamaClient
from .text_utils import (
    clean_story_fields,
    extract_numbers,
    fix_recipient_notification_direction,
    is_tautology,
    render_story_sentence,
    token_coverage_ratio,
    tr_ascii_fold,
    tr_lower,
    tr_tokens,
    verify_quote_in_turns,
)

# Temiz, minimal few-shot: modelin baska ozellik uydurmasini (ornegin 'profilinden kapatma') onler
FEW_SHOT_VERIFIED = json.dumps(
    {
        "user_stories": [
            {
                "aktor": "üye",
                "amac": "ödünç aldığım kitabın iade tarihini kaçırmamak",
                "ozellik": "iade tarihinden önce otomatik SMS hatırlatması almak",
                "kanit": "İade tarihinden 2 gün önce üyeye otomatik SMS gitsin.",
                "kabul_kriterleri": [
                    "İade tarihinden 2 gün önce üyeye otomatik SMS gönderilir.",
                ],
            },
            {
                "aktor": "resepsiyon görevlisi",
                "amac": "misafir giriş işlemlerini hızlandırmak",
                "ozellik": "rezervasyonu kimlik numarasıyla bulup girişi onaylamak",
                "kanit": "Resepsiyon kimlik numarasıyla rezervasyonu bulup girişi onaylasın.",
                "kabul_kriterleri": [
                    "Rezervasyon kimlik numarası ile aranabilir.",
                    "Giriş onaylandığında oda durumu 'dolu' olarak güncellenir.",
                ],
            },
        ],
        "gizli_gereksinimler": [
            {
                "tetikleyici": "kvkk_hassas_veri",
                "baslik": "KVKK ve Kişisel Veri Güvenliği",
                "aciklama": "Kimlik numarası ve telefon gibi kişisel veriler KVKK kapsamında şifrelenerek saklanmalı ve yalnızca yetkili personele açılmalıdır.",
                "kanit_alintisi": "Resepsiyon kimlik numarasıyla rezervasyonu bulup girişi onaylasın.",
            },
            {
                "tetikleyici": "yedekleme_kurtarma",
                "baslik": "Düzenli Yedekleme ve Veri Kurtarma",
                "aciklama": "Ödünç ve rezervasyon kayıtları veri kaybına karşı düzenli ve otomatik olarak yedeklenmelidir.",
                "kanit_alintisi": "İade tarihinden 2 gün önce üyeye otomatik SMS gitsin.",
            },
        ],
    },
    ensure_ascii=False,
    indent=2,
)

# Genel yazilim muhendisligi risk siniflari (alan-bagimsiz soyut yonergeler — baska sektor ornekleri sizmasin)
HIDDEN_TRIGGER_RULES: list[dict[str, Any]] = [
    {
        "id": "kvkk_hassas_veri",
        "baslik": "KVKK ve Kişisel/Hassas Veri Güvenliği",
        "aciklama_yonerge": "Görüşmede geçen kişisel veya özel nitelikli verilerin KVKK uyarınca açık rıza, şifreli saklama ve sıkı erişim denetimiyle korunması.",
        "keywords": [
            "tc", "kimlik", "alerji", "kronik", "saglik", "recete", "rontgen", "tedavi",
            "cocuk", "ogrenci", "veli", "adli sicil", "biyometrik", "imza", "telefon",
            "adres", "plaka", "vergi no", "kan grubu", "fotograf",
        ],
        "priority": 1,
    },
    {
        "id": "rbac_yetkilendirme",
        "baslik": "Rol Bazlı Yetkilendirme (RBAC)",
        "aciklama_yonerge": "Yalnızca görüşmede tanımlanan kullanıcı rolleri arasında ekran ve veri erişim sınırlarının kesin olarak ayrıştırılması.",
        "keywords": [
            "sadece kendi", "gormesin", "goremez", "yetki", "sadece patron", "sadece mudur",
            "sadece satis", "gizli kalsin", "yalnizca kendi", "salt okunur",
        ],
        "min_actors": 3,
        "priority": 2,
    },
    {
        "id": "denetim_kaydi_audit",
        "baslik": "Denetim Kaydı (Audit Log)",
        "aciklama_yonerge": "Görüşmede geçen kritik değişiklik, onay, iptal veya hassas veri erişimlerinin kim/ne zaman/eski-yeni değer bazında değiştirilemez biçimde loglanması.",
        "keywords": [
            "onay", "indirim", "iskonto", "kilit", "duzelt", "iptal", "imza", "teslim",
            "borc dev", "fiyat", "ilac", "yetkili", "muhur", "hasar", "hakki yanar",
        ],
        "priority": 3,
    },
    {
        "id": "eszamanlilik_cakisma",
        "baslik": "Eşzamanlılık ve Çakışma Kontrolü",
        "aciklama_yonerge": "Görüşmedeki gerçek kullanıcıların paylaşımlı kayıt veya zaman aralıkları üzerinde eşzamanlı işlem yaparken veri çakışmasının veri tabanı kilitlemesiyle engellenmesi.",
        "keywords": [
            "ayni anda", "eszamanli", "cakisma", "cakismasin", "sube", "sekreter",
            "dispecer", "stok", "takvim", "rezervasyon", "kilitlenmesin", "cokmesin",
            "kasmasin", "ayni arac", "ayni kamyon", "ayni saat", "iki kisi", "operasyon",
        ],
        "priority": 4,
    },
    {
        "id": "cevrimdisi_senkronizasyon",
        "baslik": "Çevrimdışı Çalışma (Offline) ve Veri Senkronizasyonu",
        "aciklama_yonerge": "Bağlantının kesildiği ortamlarda girilen kayıtların cihazda yerel kuyrukta tutulup bağlantı geri geldiğinde veri kaybı olmadan çakışmasız senkronize edilmesi.",
        "keywords": [
            "cekmiyo", "cekmeyen", "internet kesil", "baglanti kesil", "kesinti", "gidip gel",
            "cevrimdisi", "offline", "internet yok", "internetsiz", "guzergah", "bodrum", "sehirler arasi",
        ],
        "priority": 5,
    },
    {
        "id": "yasal_saklama_arsiv",
        "baslik": "Yasal Belge Saklama ve Arşivleme",
        "aciklama_yonerge": "Görüşmede bahsedilen mali veya resmi kayıtların yürürlükteki mevzuatın gerektirdiği yasal saklama süresi boyunca silinemez biçimde arşivlenmesi.",
        "keywords": [
            "fatura", "e-arsiv", "e-fatura", "e-irsaliye", "irsaliye", "muhasebe",
            "kanun", "yasal", "yil sakla", "silinmesin", "arsiv", "recete",
            "sozlesme", "e-okul", "mebbis", "sgk", "medula", "bilanco",
        ],
        "priority": 6,
    },
    {
        "id": "yedekleme_kurtarma",
        "baslik": "Düzenli Yedekleme ve Felaket Kurtarma",
        "aciklama_yonerge": "Görüşmede belirtilen kritik kayıtların donanım arızası veya veri kaybına karşı düzenli ve otomatik olarak yedeklenmesi.",
        "keywords": [
            "kayit", "veriler", "dosya", "gecmis", "fotograf", "fatura", "aidat",
            "notlar", "pdf", "rapor", "stok", "musteri",
        ],
        "always_if_data": True,
        "priority": 7,
    },
    {
        "id": "surumleme_donem_devri",
        "baslik": "Sürümleme, Dönem Devri ve Geçmiş Koruması",
        "aciklama_yonerge": "Ücret tarifesi, dosya revizyonu veya dönem değişikliklerinde geçmiş kayıtların ve açık işlemlerin bozulmadan sürümlenmesi.",
        "keywords": [
            "fiyat listesi", "donem", "yil sonu", "yillik", "surum", "versiyon",
            "revize", "tasarim", "eski dosya", "otomatik yenilen", "borc dev", "kardes",
        ],
        "priority": 8,
    },
    {
        "id": "hesap_ve_link_guvenligi",
        "baslik": "Kimlik Doğrulama, Hesap ve Harici Link Güvenliği",
        "aciklama_yonerge": "Görüşmede yer alan dış kullanıcı erişimlerinin veya paylaşım bağlantılarının tahmin edilemez tekil belirteç, doğrulama kodu veya güvenli oturum politikasıyla korunması.",
        "keywords": [
            "link", "web sitesi", "web'e gir", "uygulamadan", "takip linki", "onay linki",
            "veli", "hasta", "kursiyer", "disaridan", "kendi randevu", "kendi sevkiyat",
            "kendi cocugu", "sisteme gir",
        ],
        "priority": 9,
    },
]


def extract_allowed_actors(checklist: Checklist) -> list[str]:
    """Kontrol listesinden temiz insan/rol aktor listesini cikarir ('sistem' yasak)."""
    actors: list[str] = []
    seen: set[str] = set()
    for raw in checklist.aktorler:
        s = re.sub(r"^bir\s+", "", raw.strip(), flags=re.I)
        s = re.sub(r"\s+olarak\s*,?$", "", s, flags=re.I).strip(" ,.")
        # Parantez ici aciklamalari sadeleştirme opsiyonel; sade isim + orijinal temiz kalsin
        sl = tr_lower(s)
        if not s or sl in NON_HUMAN_ACTOR_BLOCKLIST:
            continue
        if sl not in seen:
            seen.add(sl)
            actors.append(s)
    return actors


def build_dynamic_report_schema(allowed_actors: list[str], trigger_ids: list[str]) -> dict[str, Any]:
    """Katman 1: Kontrol listesindeki aktorlere ve tetikleyicilere gore dinamik JSON Schema."""
    actor_prop: dict[str, Any] = {"type": "string"}
    if allowed_actors:
        actor_prop["enum"] = allowed_actors

    trig_enum = list(dict.fromkeys(trigger_ids + ["genel_risk"]))

    story_schema = {
        "type": "object",
        "properties": {
            "aktor": actor_prop,
            "amac": {"type": "string"},
            "ozellik": {"type": "string"},
            "kanit": {"type": "string"},
            "kabul_kriterleri": {"type": "array", "items": {"type": "string"}},
        },
        "required": ["aktor", "amac", "ozellik", "kanit", "kabul_kriterleri"],
    }
    hidden_schema = {
        "type": "object",
        "properties": {
            "tetikleyici": {"type": "string", "enum": trig_enum},
            "baslik": {"type": "string"},
            "aciklama": {"type": "string"},
            "kanit_alintisi": {"type": "string"},
        },
        "required": ["tetikleyici", "baslik", "aciklama", "kanit_alintisi"],
    }
    return {
        "type": "object",
        "properties": {
            "user_stories": {"type": "array", "items": story_schema},
            "gizli_gereksinimler": {"type": "array", "items": hidden_schema},
        },
        "required": ["user_stories", "gizli_gereksinimler"],
    }


def build_stories_only_schema(allowed_actors: list[str]) -> dict[str, Any]:
    actor_prop: dict[str, Any] = {"type": "string"}
    if allowed_actors:
        actor_prop["enum"] = allowed_actors
    return {
        "type": "object",
        "properties": {
            "user_stories": {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "aktor": actor_prop,
                        "amac": {"type": "string"},
                        "ozellik": {"type": "string"},
                        "kanit": {"type": "string"},
                        "kabul_kriterleri": {"type": "array", "items": {"type": "string"}},
                    },
                    "required": ["aktor", "amac", "ozellik", "kanit", "kabul_kriterleri"],
                },
            }
        },
        "required": ["user_stories"],
    }


def detect_hidden_triggers(
    checklist: Checklist,
    turns: list[dict[str, Any]],
    max_triggers: int = 7,
) -> list[dict[str, Any]]:
    """Katman 4: Kontrol listesi ve musteri turlarindan deterministik gizli gereksinim tetikleyicileri."""
    customer_text = " ".join(t["metin"] for t in turns if t.get("rol") == "musteri")
    checklist_text = " ".join(
        item for c in CATEGORIES for item in getattr(checklist, c)
    )
    corpus_fold = tr_ascii_fold(checklist_text + " " + customer_text)

    fired: list[dict[str, Any]] = []
    for rule in HIDDEN_TRIGGER_RULES:
        hits = [kw for kw in rule["keywords"] if kw in corpus_fold]
        triggered = len(hits) > 0
        if not triggered and rule.get("min_actors") and len(checklist.aktorler) >= rule["min_actors"]:
            triggered = True
            hits.append(f"{len(checklist.aktorler)} farklı rol")
        if not triggered and rule.get("always_if_data") and len(checklist.veriler) >= 1:
            triggered = True
            hits.append("kalıcı iş verileri")

        # Ozel hassasiyet: cevrimdisi tetikleyicisi yalnizca gercek kesinti/cekmeme sinyali varsa tetiklensin
        if rule["id"] == "cevrimdisi_senkronizasyon":
            strong_outage = any(
                k in corpus_fold
                for k in (
                    "cekmiyo", "cekmeyen", "internet kesil", "baglanti kesil", "kesinti",
                    "gidip gel", "cevrimdisi", "offline", "internet yok", "internetsiz",
                )
            )
            triggered = strong_outage
            if not triggered:
                hits = []

        if triggered:
            fired.append({
                "id": rule["id"],
                "baslik": rule["baslik"],
                "aciklama_yonerge": rule["aciklama_yonerge"],
                "eslesen_sinyaller": hits[:5],
                "priority": rule["priority"],
            })

    fired.sort(key=lambda x: (x["priority"], -len(x["eslesen_sinyaller"])))
    return fired[:max_triggers]


def find_uncovered_checklist_items(
    checklist: Checklist,
    stories: list[UserStory],
) -> list[dict[str, str]]:
    """Katman 3: Kontrol listesindeki hangi maddelerin uretilen story'lerde atlandigini bulur."""
    blob = "\n".join(
        f"{s.aktor} {s.cumle} " + " ".join(s.kabul_kriterleri)
        for s in stories
    )
    blob_fold = tr_ascii_fold(blob)
    blob_nums = extract_numbers(blob)

    uncovered: list[dict[str, str]] = []
    # Oncelik sirasi: en cok atlanan somut alanlar once
    check_order = ["entegrasyonlar", "is_kurallari", "fonksiyonel_olmayan", "is_akislari", "veriler"]
    for cat in check_order:
        for item in getattr(checklist, cat):
            cov = token_coverage_ratio(item, blob)
            item_nums = extract_numbers(item)
            nums_ok = True
            if item_nums:
                # Sayilarin en az yarisi (tek sayiysa kendisi) raporda gecmeli
                matched_nums = sum(1 for n in item_nums if n in blob_nums or n.lstrip("%") in blob_nums)
                nums_ok = matched_nums >= max(1, (len(item_nums) + 1) // 2)

            if cat == "entegrasyonlar":
                # Entegrasyon adindaki ozel marka/servis isimleri (or. Mobiliz, Mikro, SMS, iyzico, MEBBIS, SGK)
                # jenerik kelimeler ('arac', 'konumu', 'servisi') disarida birakilarak zorunlu kontrol edilir
                generic_integ = {
                    "servisi", "sistemi", "yazilimi", "muhasebe", "aktarim", "aktarimi",
                    "entegrasyon", "entegrasyonu", "baglantisi", "altyapisi", "odeme",
                    "arac", "araci", "konum", "konumu", "takip", "takibi", "online",
                    "otomatik", "mobil", "bildirim", "uyumlu", "fatura", "hesap", "hareketleri",
                    "tasinabilir", "ici", "kredi", "karti", "optik", "not", "recete", "provizyon",
                }
                toks = [t for t in tr_tokens(item, drop_stopwords=True) if len(t) >= 3]
                key_toks = [t for t in toks if t not in generic_integ] or toks[:1]
                # Tum ayirt edici anahtar kelimelerin en az %70'i (tek anahtar varsa kendisi) raporda gecmeli
                hits = sum(
                    1 for t in key_toks
                    if t in blob_fold or (len(t) >= 5 and t[:5] in blob_fold)
                )
                covered = (hits >= max(1, int(len(key_toks) * 0.7 + 0.5))) and cov >= 0.35
            elif cat in ("is_kurallari", "fonksiyonel_olmayan"):
                covered = (cov >= 0.48) and nums_ok
            else:
                covered = (cov >= 0.48) and nums_ok

            if not covered:
                # Ayni gereksinim iki farkli kategoride (or. is_akislari + fonksiyonel_olmayan) yer aliyorsa
                # tekrar story uretmemek icin tekillestir
                is_dup_missing = any(
                    token_coverage_ratio(item, prev["madde"]) >= 0.65
                    and token_coverage_ratio(prev["madde"], item) >= 0.65
                    for prev in uncovered
                )
                if not is_dup_missing:
                    uncovered.append({
                        "kategori": cat,
                        "madde": item,
                        "mevcut_kapsama": str(round(cov, 2)),
                    })
    return uncovered


def _is_duplicate_story(candidate: UserStory, existing: list[UserStory]) -> bool:
    """B6: Metin benzerligi ve sayisal olgu (or. '%10' + '3') eslesmesiyle mukerrer story'leri yakalar."""
    cand_text = f"{candidate.ozellik} " + " ".join(candidate.kabul_kriterleri)
    cand_nums = extract_numbers(cand_text)
    for ex in existing:
        ex_text = f"{ex.ozellik} " + " ".join(ex.kabul_kriterleri)
        cov_ab = token_coverage_ratio(candidate.ozellik, ex_text)
        cov_ba = token_coverage_ratio(ex.ozellik, cand_text)
        full_ab = token_coverage_ratio(cand_text, ex_text)
        full_ba = token_coverage_ratio(ex_text, cand_text)
        if (cov_ab >= 0.66 and cov_ba >= 0.66) or (full_ab >= 0.68 and full_ba >= 0.60):
            return True
        # Ayni somut sayisal olguyu (or. '%10' + '3' parca) tasiyan mukerrer kural story'leri
        ex_nums = extract_numbers(ex_text)
        shared_nums = cand_nums & ex_nums
        shared_pct_or_big = {n for n in shared_nums if n.startswith("%") or (n.isdigit() and int(n) >= 10)}
        if (len(shared_nums) >= 2 and min(full_ab, full_ba) >= 0.38) or (
            shared_pct_or_big and max(cov_ab, cov_ba) >= 0.50 and min(full_ab, full_ba) >= 0.42
        ):
            return True
    return False


def deduplicate_stories(stories: list[UserStory]) -> list[UserStory]:
    """Ilk uretim veya kapsama sonrasindaki mukerrer story'leri ayiklayip US-1..N yeniden numaralar."""
    kept: list[UserStory] = []
    for st in stories:
        if not _is_duplicate_story(st, kept):
            st.id = f"US-{len(kept) + 1}"
            kept.append(st)
    return kept


def build_actor_responsibility_hints(checklist: Checklist, turns: list[dict[str, Any]]) -> str:
    """B5: Musteri turlarindan ve kontrol listesinden aktor -> gorev/yetki ipuclari cikarir (0 LLM)."""
    actors = extract_allowed_actors(checklist)
    customer_sents: list[str] = []
    for t in turns:
        if t.get("rol") == "musteri":
            for s in re.split(r"[.!?\n]+", t.get("metin", "")):
                s = s.strip()
                if len(s) >= 8:
                    customer_sents.append(s)

    lines: list[str] = []
    for actor in actors:
        af = tr_ascii_fold(actor)
        a_parts = [w for w in af.split() if len(w) >= 3]
        matched = [
            s for s in customer_sents
            if af in tr_ascii_fold(s) or any(w[:4] in tr_ascii_fold(s) for w in a_parts if len(w) >= 4)
        ]
        if matched:
            lines.append(f"- `{actor}`: " + " / ".join(matched[:2]))
    return "\n".join(lines)


def verify_story_evidence(
    story_raw: dict[str, Any],
    turns: list[dict[str, Any]],
) -> tuple[EvidenceMatch, bool]:
    """Katman 2: Story kanit alintisinin gercekten musteri turlarinda gectigini dogrular.

    Not: Bu katman alintinin musteri sozlerinde gecisini (lexical grounding) dogrular;
    story iceriginin alintiya anlamsal sadakati ardil _audit_actors_and_semantics adiminda denetlenir.
    """
    kanit_txt = (story_raw.get("kanit") or "").strip()
    m_res = verify_quote_in_turns(kanit_txt, turns, role_filter="musteri", min_score=0.50)
    if m_res["verified"]:
        return (
            EvidenceMatch(
                kanit=kanit_txt,
                dogrulandi=True,
                skor=m_res["score"],
                kaynak_turlar=m_res["source_turns"],
                eslesen_rol="musteri",
                not_bilgisi="Müşteri sözünden doğrudan doğrulandı",
            ),
            False,
        )

    # Kanit birebir eslesmediyse, story icerigini musteri turlariyla karsilastir
    content_probe = f"{story_raw.get('ozellik', '')} " + " ".join(story_raw.get("kabul_kriterleri") or [])
    c_res = verify_quote_in_turns(content_probe, turns, role_filter="musteri", min_score=0.45)

    # Yalnizca analist sorusundan kopyalanmis mi kontrol et
    b_res = verify_quote_in_turns(kanit_txt, turns, role_filter="bot", min_score=0.60)
    if b_res["verified"] and c_res["score"] < 0.50:
        return (
            EvidenceMatch(
                kanit=kanit_txt,
                dogrulandi=False,
                skor=c_res["score"],
                kaynak_turlar=b_res["source_turns"],
                eslesen_rol="bot",
                not_bilgisi="Uyarı: Alıntı yalnızca analist sorusunda bulundu, müşteri onayı teyit edilmeli",
            ),
            True,
        )

    if c_res["verified"] and c_res["score"] >= 0.48:
        return (
            EvidenceMatch(
                kanit=kanit_txt or c_res["best_snippet"],
                dogrulandi=True,
                skor=c_res["score"],
                kaynak_turlar=c_res["source_turns"],
                eslesen_rol="musteri",
                not_bilgisi="İçerik müşteri turlarıyla eşleşti (alıntı parafraz)",
            ),
            False,
        )

    return (
        EvidenceMatch(
            kanit=kanit_txt,
            dogrulandi=False,
            skor=max(m_res["score"], c_res["score"]),
            kaynak_turlar=c_res["source_turns"],
            eslesen_rol="none",
            not_bilgisi="Uyarı: Transkriptteki müşteri sözleriyle eşleştirilemedi, analist teyidi gerekli",
        ),
        True,
    )


def format_transcript(turns: list[dict[str, Any]]) -> str:
    lines = []
    for t in turns:
        label = "Analist" if t.get("rol") == "bot" else "Müşteri"
        lines.append(f"Tur {t['no']} ({label}): {t['metin']}")
    return "\n".join(lines)


def render_verified_markdown(
    stories: list[UserStory],
    hidden: list[HiddenRequirement],
    *,
    include_evidence: bool = True,
) -> str:
    lines = ["## User Story Listesi"]
    for s in stories:
        tag = " `[TEYİT GEREKLİ]`" if s.teyit_gerekli else ""
        lines.append(f"\n### {s.id}{tag}")
        lines.append(s.cumle)
        lines.append("Kabul Kriterleri:")
        for ac in s.kabul_kriterleri:
            lines.append(f"- {ac.strip()}")
        if include_evidence:
            t_str = ", ".join(f"Tur {n}" for n in s.kanit.kaynak_turlar) if s.kanit.kaynak_turlar else "eşleşmedi"
            durum = (
                "Anlamsal teyit gerekli"
                if (s.kanit.dogrulandi and s.teyit_gerekli)
                else ("Doğrulandı" if s.kanit.dogrulandi else "Teyit gerekli")
            )
            lines.append(f"> **Kanıt ({durum} — {t_str}):** \"{s.kanit.kanit}\"")
            if s.teyit_gerekli and s.kanit.not_bilgisi:
                lines.append(f"> *{s.kanit.not_bilgisi}*")

    lines.append("\n## Gizli Gereksinimler")
    for g in hidden:
        lines.append(f"- **{g.baslik}:** {g.aciklama} *(Kural: `{g.tetikleyici_kural}`)*")
    return "\n".join(lines) + "\n"


SYSTEM_VERIFIED_REPORT = (
    "Sen kıdemli bir Türk yazılım iş analistisin. Sana bir müşteri görüşmesinin tam transkripti, "
    "görüşmede çıkarılmış 6 kategorili güncel kontrol listesi ve kodun tespit ettiği gizli gereksinim "
    "risk sinyalleri verilecek. Yalnızca geçerli JSON üret.\n\n"
    "KESİN KURALLAR:\n"
    "1. user_stories: Kontrol listesindeki TÜM güncel açık gereksinimleri (aktörler, iş akışları, "
    "veriler, iş kuralları, kesin sayılar, entegrasyon adları, mobil/çevrimdışı/eşzamanlı kullanım) "
    "kapsayan 8-12 adet özlü ve somut user story yaz.\n"
    "   - 'aktor': Şemadaki izinli aktör listesinden İŞİ GERÇEKTEN YAPAN (veya otomatik bildirimde faydalanan) rolü seç. "
    "ASLA 'sistem' yazma; iş kuralı/yetki kısıtı olan bir role (ör. fiyat göremez denen role) o yasaklı işlemi ASLA verme.\n"
    "   - 'amac': İş değerini/nedenini mastar ('-mek/-mak') ile anlat ('için' yazma). 'ozellik' ile aynı kelimeleri tekrarlama (totoloji yapma)!\n"
    "   - 'ozellik': Kullanıcının sistemde yapacağı somut eylemi 1. tekil bakışla '-mek/-mak' mastarıyla bitir ('istiyorum' yazma; ASLA 'sistem ... -melidir' şeklinde tam cümle yazma). "
    "Sistemin otomatik gönderdiği SMS/bildirimlerde müşteri/veli/hasta ağzından '... almak' yaz, ASLA 'bildirim göndermek' yazma.\n"
    "   - 'kanit': YALNIZCA 'Müşteri' satırlarından bu story'yi doğrudan destekleyen kısa (en az 4 kelimelik) ve birebir alıntı yaz. "
    "Müşteri bir kuralı görüşme içinde düzelttiyse 'kanit' alanına GÜNCEL düzeltme cümlesini alıntıla. "
    "Analistin sorduğu ama müşterinin onaylamadığı önerileri kesinlikle gereksinim olarak yazma.\n"
    "   - 'kabul_kriterleri': Transkriptteki güncel sayılara, kurallara ve entegrasyon adlarına birebir sadık 2-3 madde. "
    "Müşteri bir sayıyı/kuralı görüşme içinde düzelttiyse (ör. 'pardon 10 değil 15 olsun'), ESKİ geçersiz değeri ASLA yazma, "
    "yalnızca güncel kuralı doğru yönde yaz.\n"
    "   - Müşterinin şikâyet ettiği eski manuel araçları (defter, Excel, WhatsApp grubu/mesajları, kâğıt makbuz, pano) "
    "yeni özellik gibi yazma; transkriptte olmayan özellik, sayı veya dış araç UYDURMA; müşterinin birbirine bağlamadığı "
    "iki ayrı kavramı (ör. POS cihazıyla ciro raporunu) uydurma bir entegrasyon gibi birleştirme.\n"
    "2. gizli_gereksinimler: Sana verilen tetiklenmiş risk sinyallerinin her birini (tam 6 madde) "
    "YALNIZCA transkriptte gerçekten geçen rollere, verilere ve süreçlere bağlayarak yaz; müşterinin 'yok' dediği "
    "veya hiç bahsetmediği rol/kavramları (ör. olmayan şube, sekreter, stok) açıklamaya ASLA ekleme. Her maddede "
    "uygun 'tetikleyici' kodunu ve ilgili müşteri sözünden kısa 'kanit_alintisi' ekle.\n"
    "Doğal, akıcı ve hatasız Türkçe kullan."
)

SYSTEM_COVERAGE_PATCH = (
    "Sen kıdemli bir Türk yazılım iş analistisin. Mevcut User Story raporunda kontrol listesinden "
    "atlanmış birkaç somut gereksinim maddesi tespit edildi. Yalnızca bu eksik maddeleri kapsayan "
    "1-3 adet kısa, somut ve kanıtlı ek user story'yi geçerli JSON olarak üret.\n"
    "Kesin biçim kuralları:\n"
    "- 'aktor': Yalnızca izinli enum listesinden seçilmelidir.\n"
    "- 'amac': 'için' kelimesi olmadan kısa mastar amaç ifadesi (ör. 'faturaları tekrar girmemek').\n"
    "- 'ozellik': 'istiyorum' kelimesi olmadan, 1. tekil mastar ('-mek/-mak') ile biten somut eylem "
    "(ör. 'kesilen faturaları Mikro muhasebe yazılımına aktarmak'). ASLA 'sistem ... -melidir' şeklinde tam cümle yazma!\n"
    "- 'amac' ve 'ozellik' birbirini tekrar etmemelidir.\n"
    "- 'kanit': YALNIZCA Müşteri satırlarından en az 4 kelimelik birebir alıntı.\n"
    "- 'kabul_kriterleri': Eksik maddedeki TÜM özel isimleri (Mobiliz, SMS, Android vb.) ve TÜM kesin sayıları "
    "(15 ofis, 60 şoför, 200 kullanıcı vb.) birebir içeren 1-2 somut madde. Olmayan sayı/özellik uydurma."
)

SYSTEM_TAUTOLOGY_FIX = (
    "Aşağıdaki User Story'de 'amac' ve 'ozellik' ifadeleri birbirinin aynısı (totoloji). "
    "Aynı aktörü, kanıtı ve kabul kriterlerini koruyarak yalnızca 'amac' (iş faydası/nedeni, 'için' olmadan) "
    "ve 'ozellik' (somut sistem eylemi, '-mek/-mak' mastarıyla, 'istiyorum' olmadan) alanlarını birbirinden "
    "belirgin şekilde farklı ve doğal Türkçe olarak yeniden yaz. Yalnızca JSON döndür."
)


class ReportPipeline:
    def __init__(
        self,
        client: OllamaClient,
        model: str = DEFAULT_MODEL,
        num_ctx: int = 8192,
        max_coverage_calls: int = 2,
    ) -> None:
        self.client = client
        self.model = model
        self.num_ctx = num_ctx
        self.max_coverage_calls = max_coverage_calls

    def _repair_tautology(
        self,
        raw_story: dict[str, Any],
        allowed_actors: list[str],
    ) -> tuple[dict[str, Any], int]:
        schema = {
            "type": "object",
            "properties": {
                "amac": {"type": "string"},
                "ozellik": {"type": "string"},
            },
            "required": ["amac", "ozellik"],
        }
        prompt = (
            f"Aktör: {raw_story['aktor']}\n"
            f"Mevcut amaç (bozuk): {raw_story['amac']}\n"
            f"Mevcut özellik (bozuk): {raw_story['ozellik']}\n"
            f"Müşteri kanıtı: {raw_story.get('kanit', '')}\n"
            f"Kabul kriterleri: {json.dumps(raw_story.get('kabul_kriterleri', []), ensure_ascii=False)}\n\n"
            f"Farklı ve anlamlı yeni 'amac' ile 'ozellik' alanlarını JSON olarak döndür:"
        )
        try:
            resp = self.client.chat(
                [
                    {"role": "system", "content": SYSTEM_TAUTOLOGY_FIX},
                    {"role": "user", "content": prompt},
                ],
                model=self.model,
                think=False,
                fmt=schema,
                num_ctx=self.num_ctx,
                num_predict=256,
            )
            toks = int(resp.get("eval_count") or 0)
            fixed = json.loads((resp.get("message") or {}).get("content", ""))
            out = dict(raw_story)
            if fixed.get("amac"):
                out["amac"] = fixed["amac"]
            if fixed.get("ozellik"):
                out["ozellik"] = fixed["ozellik"]
            return out, toks
        except Exception:
            return raw_story, 0

    def _build_story_objects(
        self,
        raw_stories: list[dict[str, Any]],
        turns: list[dict[str, Any]],
        allowed_actors: list[str],
        *,
        start_index: int = 1,
        from_coverage: bool = False,
        repair_tautologies: bool = True,
    ) -> tuple[list[UserStory], int, int]:
        out: list[UserStory] = []
        taut_fixes = 0
        extra_tokens = 0

        for idx, rs in enumerate(raw_stories, start=start_index):
            a, m, o = clean_story_fields(rs.get("aktor", ""), rs.get("amac", ""), rs.get("ozellik", ""))
            # Totoloji kontrolu + tekil onarim (en fazla 3 story/rapor ile sinirli)
            repaired = False
            is_dup, _ = is_tautology(m, o)
            if repair_tautologies and is_dup and taut_fixes < 3:
                fixed_rs, toks = self._repair_tautology(rs, allowed_actors)
                extra_tokens += toks
                a2, m2, o2 = clean_story_fields(
                    fixed_rs.get("aktor", a), fixed_rs.get("amac", m), fixed_rs.get("ozellik", o)
                )
                is_dup2, _ = is_tautology(m2, o2)
                if not is_dup2 or (m2 != m or o2 != o):
                    a, m, o = a2, m2, o2
                    repaired = True
                    taut_fixes += 1

            ev, needs_confirm = verify_story_evidence(rs, turns)
            o = fix_recipient_notification_direction(a, o)
            acs = [str(x).strip() for x in (rs.get("kabul_kriterleri") or []) if str(x).strip()]
            out.append(
                UserStory(
                    id=f"US-{idx}",
                    aktor=a,
                    amac=m,
                    ozellik=o,
                    cumle=render_story_sentence(a, m, o),
                    kabul_kriterleri=acs,
                    kanit=ev,
                    teyit_gerekli=needs_confirm,
                    ek_kapsama_cagrisi=from_coverage,
                    totoloji_onarildi=repaired,
                )
            )
        return out, taut_fixes, extra_tokens

    def _audit_actors_and_semantics(
        self,
        stories: list[UserStory],
        allowed_actors: list[str],
        actor_hints: str,
        conv_text: str,
    ) -> tuple[int, int, int]:
        """B5 + B7: Tek kisa think=False siniflandirma cagrisiyla aktor dogrulama ve anlamsal sadakat denetimi."""
        if not stories:
            return 0, 0, 0
        audit_schema = {
            "type": "object",
            "properties": {
                "denetim": {
                    "type": "array",
                    "items": {
                        "type": "object",
                        "properties": {
                            "id": {"type": "string"},
                            "dogru_aktor": {"type": "string", "enum": allowed_actors},
                            "anlamsal_sadakat": {"type": "string", "enum": ["destekleniyor", "supheli"]},
                            "gerekce": {"type": "string"},
                        },
                        "required": ["id", "dogru_aktor", "anlamsal_sadakat", "gerekce"],
                    },
                }
            },
            "required": ["denetim"],
        }
        story_lines = []
        for s in stories:
            ac_txt = " ; ".join(s.kabul_kriterleri)
            story_lines.append(
                f"- {s.id} | Mevcut Aktör: `{s.aktor}` | Story: {s.cumle} | KK: {ac_txt} | Kanıt: \"{s.kanit.kanit}\""
            )
        audit_sys = (
            "Sen kıdemli bir yazılım gereksinim denetçisisin. Sana bir görüşme transkripti, izinli roller ve "
            "üretilmiş User Story'ler verilecek. Her story için İKİ sınıflandırma yap ve yalnızca JSON döndür:\n"
            "1. 'dogru_aktor': İzinli roller arasından bu işlemi GERÇEKTEN yapan veya otomatik bildirimde faydalanan "
            "doğru rolü seç. Ör: bir müşteri işletme içi işlem (depoya kaldırma, fiyat/ciro görme, sipariş işleme) yapmaz; "
            "yetkisi kısıtlı bir role (ör. fiyat göremez) o yasaklı işlem verilmez. Mevcut aktör doğruysa aynen koru.\n"
            "2. 'anlamsal_sadakat': Story ve kabul kriterleri müşteri sözleriyle gerçekten tutarlıysa 'destekleniyor' "
            "(günlük Türkçenin 'çevrimdışı çalışma' gibi doğru teknik karşılığa çevrilmesi DESTEKLENİR). "
            "Yalnızca müşterinin söylemediği bir entegrasyon/kural bağı uydurulmuşsa veya kural ters çevrilmişse 'supheli' yaz."
        )
        audit_user = (
            f"İzinli roller: {', '.join(allowed_actors)}\n"
            + (f"Aktör ipuçları:\n{actor_hints}\n\n" if actor_hints else "\n")
            + f"Denetlenecek User Story'ler:\n" + "\n".join(story_lines)
            + f"\n\n---\nGörüşme Transkripti:\n{conv_text}\n---\n\n"
            + "Her story için id, dogru_aktor, anlamsal_sadakat ve kısa Türkçe gerekçe döndür (JSON):"
        )
        try:
            resp = self.client.chat(
                [
                    {"role": "system", "content": audit_sys},
                    {"role": "user", "content": audit_user},
                ],
                model=self.model,
                think=False,
                fmt=audit_schema,
                num_ctx=self.num_ctx,
                num_predict=1024,
            )
            toks = int(resp.get("eval_count") or 0)
            obj = json.loads((resp.get("message") or {}).get("content", "{}"))
            items = obj.get("denetim") or []
        except Exception:
            return 0, 0, 0

        by_id = {s.id: s for s in stories}
        actor_fixes = 0
        sem_flags = 0
        for it in items:
            st = by_id.get(str(it.get("id", "")).strip())
            if not st:
                continue
            new_actor = str(it.get("dogru_aktor") or "").strip()
            if new_actor in allowed_actors and tr_lower(new_actor) != tr_lower(st.aktor):
                st.aktor = new_actor
                st.ozellik = fix_recipient_notification_direction(st.aktor, st.ozellik)
                st.cumle = render_story_sentence(st.aktor, st.amac, st.ozellik)
                actor_fixes += 1
            if str(it.get("anlamsal_sadakat") or "").strip() == "supheli":
                st.teyit_gerekli = True
                gerekce = str(it.get("gerekce") or "").strip()
                if gerekce:
                    st.kanit.not_bilgisi = f"Anlamsal denetim uyarısı: {gerekce}"
                sem_flags += 1
        return actor_fixes, sem_flags, toks

    def generate_verified_report(
        self,
        sektor: str,
        turns: list[dict[str, Any]],
        checklist: Checklist,
        *,
        think: bool = True,
        enable_coverage_loop: bool = True,
        enable_tautology_repair: bool = True,
        enable_hidden_triggers: bool = True,
        enable_actor_semantic_audit: bool = True,
        on_stage=None,
    ) -> ReportResult:
        """Tam 4 katmanli dogrulamali rapor uretim hatti."""
        def _stage(msg: str) -> None:
            if on_stage is not None:
                try:
                    on_stage(msg)
                except Exception:
                    pass

        t_start = time.perf_counter()
        _stage("1/4 Dinamik şema ve gizli risk kuralları hazırlanıyor...")
        conv_text = format_transcript(turns)
        allowed_actors = extract_allowed_actors(checklist)

        # Katman 4: Deterministik gizli gereksinim tetikleyicileri
        fired_triggers = detect_hidden_triggers(checklist, turns) if enable_hidden_triggers else []
        trigger_ids = [t["id"] for t in fired_triggers]

        # Katman 1: Dinamik JSON Schema (aktor enum + kanit zorunlulugu)
        schema = build_dynamic_report_schema(allowed_actors, trigger_ids)
        actor_hints = build_actor_responsibility_hints(checklist, turns)
        actor_block = (
            f"\n\nAktör → Görev ve Yetki Sınırları (her story'nin aktörünü bu haritaya göre doğrula):\n{actor_hints}"
            if actor_hints
            else ""
        )

        trigger_block = ""
        if fired_triggers:
            t_lines = [
                f"- `{t['id']}` ({t['baslik']}): {t['aciklama_yonerge']} [Sinyaller: {', '.join(t['eslesen_sinyaller'])}]"
                for t in fired_triggers
            ]
            trigger_block = (
                "\n\nKod kural motorunun bu görüşmede tespit ettiği gizli gereksinim riskleri "
                "(her birini transkripte özel hale getirerek kapsa):\n" + "\n".join(t_lines)
            )

        user_prompt = (
            f"Sektör: {sektor}\n\n"
            f"Görüşme sırasında toplanmış güncel 6 kategorili kontrol listesi "
            f"(listedeki her güncel maddeyi eksiksiz kapsa):\n"
            f"{json.dumps(checklist.to_dict(), ensure_ascii=False, indent=2)}"
            f"{actor_block}"
            f"{trigger_block}\n\n"
            f"Örnek JSON biçimi:\n{FEW_SHOT_VERIFIED}\n\n"
            f"---\nGörüşme Transkripti:\n{conv_text}\n---\n\n"
            f"Yukarıdaki kontrol listesi, aktör görev haritası, tetiklenen riskler ve müşteri sözlerine sadık kalarak "
            f"yalnızca geçerli JSON üret:"
        )

        # 1. Ana cagri (gemma4_e4b + dinamik sema; token siniri kesilmesini onlemek icin num_predict=None)
        _stage("1/4 User Story ve gizli gereksinimler üretiliyor...")
        resp = self.client.chat(
            [
                {"role": "system", "content": SYSTEM_VERIFIED_REPORT},
                {"role": "user", "content": user_prompt},
            ],
            model=self.model,
            think=think,
            fmt=schema,
            num_ctx=self.num_ctx,
            num_predict=None if think else 4096,
        )
        initial_wall_s = round(float(resp.get("_wall_s", 0.0)), 2)
        load_s = round(float(resp.get("load_duration", 0)) / 1e9, 2)
        total_eval_tokens = int(resp.get("eval_count") or 0)

        raw_content = (resp.get("message") or {}).get("content", "")
        try:
            parsed = json.loads(raw_content)
        except json.JSONDecodeError:
            # Cokme guvencesi: baglam sinirinda JSON yarim kalirsa ayni dinamik semayla think=False yedek cagri yap
            fb = self.client.chat(
                [
                    {"role": "system", "content": SYSTEM_VERIFIED_REPORT},
                    {"role": "user", "content": user_prompt},
                ],
                model=self.model,
                think=False,
                fmt=schema,
                num_ctx=self.num_ctx,
                num_predict=4096,
            )
            total_eval_tokens += int(fb.get("eval_count") or 0)
            parsed = json.loads((fb.get("message") or {}).get("content", "{}"))
        raw_stories = parsed.get("user_stories") or []
        raw_hidden = parsed.get("gizli_gereksinimler") or []

        # Katman 1 & 2: Temizleme, totoloji onarimi ve kanit dogrulama
        _stage("2/4 Müşteri kanıtları doğrulanıyor ve totolojiler kontrol ediliyor...")
        stories, taut_fixes, repair_toks = self._build_story_objects(
            raw_stories,
            turns,
            allowed_actors,
            start_index=1,
            from_coverage=False,
            repair_tautologies=enable_tautology_repair,
        )
        total_eval_tokens += repair_toks
        # B6: Ilk uretimdeki mukerrer story'leri de (or. ayni indirim kurali 2 kez) temizle
        stories = deduplicate_stories(stories)

        # Katman 3: Kontrol listesi kapsama dongusu
        _stage("3/4 Kontrol listesi kapsama denetimi yapılıyor...")
        initial_missing = find_uncovered_checklist_items(checklist, stories)
        coverage_calls = 0
        coverage_added = 0

        if enable_coverage_loop and initial_missing and self.max_coverage_calls > 0:
            patch_schema = build_stories_only_schema(allowed_actors)
            current_missing = list(initial_missing)

            for _ in range(self.max_coverage_calls):
                if not current_missing:
                    break
                batch = current_missing[:4]
                batch_text = "\n".join(f"- [{m['kategori']}] {m['madde']}" for m in batch)
                patch_prompt = (
                    f"Sektör: {sektor}\n\n"
                    f"Mevcut raporda eksik kalan kontrol listesi maddeleri:\n{batch_text}\n\n"
                    f"---\nGörüşme Transkripti:\n{conv_text}\n---\n\n"
                    f"Yalnızca yukarıdaki eksik maddeleri eksiksiz kapsayan (her somut sayı ve entegrasyon adını "
                    f"koruyan, mevcut story'leri tekrar etmeyen) 1-{min(4, len(batch))} adet ek user story'yi JSON olarak üret:"
                )
                try:
                    p_resp = self.client.chat(
                        [
                            {"role": "system", "content": SYSTEM_COVERAGE_PATCH},
                            {"role": "user", "content": patch_prompt},
                        ],
                        model=self.model,
                        think=False,
                        fmt=patch_schema,
                        num_ctx=self.num_ctx,
                        num_predict=1024,
                    )
                    coverage_calls += 1
                    total_eval_tokens += int(p_resp.get("eval_count") or 0)
                    added_this_round = 0
                    p_obj = json.loads((p_resp.get("message") or {}).get("content", "{}"))
                    p_raw = p_obj.get("user_stories") or []
                    added, tf2, rt2 = self._build_story_objects(
                        p_raw,
                        turns,
                        allowed_actors,
                        start_index=len(stories) + 1,
                        from_coverage=True,
                        repair_tautologies=enable_tautology_repair,
                    )
                    for st in added:
                        if not _is_duplicate_story(st, stories):
                            st.id = f"US-{len(stories) + 1}"
                            stories.append(st)
                            added_this_round += 1
                    coverage_added += added_this_round
                    taut_fixes += tf2
                    total_eval_tokens += rt2
                except Exception:
                    pass
                # Bir sonraki cagri oncesi gercekten kalan eksikleri tazele
                prev_items = {m["madde"] for m in batch}
                refreshed = find_uncovered_checklist_items(checklist, stories)
                current_missing = [m for m in refreshed if m["madde"] not in prev_items]

        remaining_missing = find_uncovered_checklist_items(checklist, stories)

        # B5 + B7: Tek kisa siniflandirma cagrisiyla aktor dogrulama + anlamsal sadakat hakemi
        actor_reclassifications = 0
        semantic_flags = 0
        if enable_actor_semantic_audit and stories:
            _stage("3/4 Aktör ve anlamsal sadakat denetimi yapılıyor...")
            af, sf, atoks = self._audit_actors_and_semantics(stories, allowed_actors, actor_hints, conv_text)
            actor_reclassifications = af
            semantic_flags = sf
            total_eval_tokens += atoks

        # Katman 4 son kontrol: tetiklenen gizli gereksinimleri derle ve eksik kalan yuksek oncelikli tetikleyiciyi tamamla
        _stage("4/4 Gizli gereksinim kuralları ve son rapor derleniyor...")
        hidden_objs: list[HiddenRequirement] = []
        covered_trig_ids: set[str] = set()
        for idx, g in enumerate(raw_hidden, 1):
            tid = str(g.get("tetikleyici") or "genel_risk").strip()
            covered_trig_ids.add(tid)
            ev_raw = str(g.get("kanit_alintisi") or "").strip()
            ev_res = verify_quote_in_turns(ev_raw, turns, role_filter="musteri", min_score=0.45)
            hidden_objs.append(
                HiddenRequirement(
                    id=f"GR-{idx}",
                    baslik=str(g.get("baslik") or "").strip(),
                    aciklama=str(g.get("aciklama") or "").strip(),
                    tetikleyici_kural=tid,
                    kanit=EvidenceMatch(
                        kanit=ev_raw,
                        dogrulandi=ev_res["verified"],
                        skor=ev_res["score"],
                        kaynak_turlar=ev_res["source_turns"],
                        eslesen_rol=ev_res["matched_role"],
                    ),
                )
            )

        # Tetiklenip ana cagrida unutulan gizli gereksinim varsa tek mini cagriyla tamamla
        if enable_hidden_triggers and fired_triggers:
            missed_triggers = [t for t in fired_triggers if t["id"] not in covered_trig_ids]
            # Metin icinde zaten baska baslikla kapsandiysa tekrar uretme
            h_blob = " ".join(f"{h.baslik} {h.aciklama}" for h in hidden_objs)
            truly_missed = [
                t for t in missed_triggers
                if token_coverage_ratio(t["baslik"], h_blob) < 0.50
            ]
            if truly_missed:
                h_schema = {
                    "type": "object",
                    "properties": {
                        "gizli_gereksinimler": {
                            "type": "array",
                            "items": {
                                "type": "object",
                                "properties": {
                                    "tetikleyici": {"type": "string", "enum": [t["id"] for t in truly_missed]},
                                    "baslik": {"type": "string"},
                                    "aciklama": {"type": "string"},
                                    "kanit_alintisi": {"type": "string"},
                                },
                                "required": ["tetikleyici", "baslik", "aciklama", "kanit_alintisi"],
                            },
                        }
                    },
                    "required": ["gizli_gereksinimler"],
                }
                mt_lines = [
                    f"- `{t['id']}` ({t['baslik']}): {t['aciklama_yonerge']} [Sinyaller: {', '.join(t['eslesen_sinyaller'])}]"
                    for t in truly_missed
                ]
                h_prompt = (
                    f"Sektör: {sektor}\n\n"
                    f"Aşağıdaki tespit edilmiş gizli gereksinim riskleri raporda eksik kalmıştır:\n"
                    + "\n".join(mt_lines)
                    + f"\n\n---\nGörüşme Transkripti:\n{conv_text}\n---\n\n"
                    f"Her eksik risk için transkripte özel, somut ve kısa 1 gizli gereksinim maddesi üret (JSON):"
                )
                try:
                    h_resp = self.client.chat(
                        [
                            {
                                "role": "system",
                                "content": (
                                    "Sen kıdemli bir Türk yazılım mimarısın. Verilen eksik gizli gereksinim "
                                    "risklerini YALNIZCA transkriptte gerçekten geçen rol, veri ve süreçlere "
                                    "bağlayarak geçerli JSON üret; müşterinin 'yok' dediği veya bahsetmediği "
                                    "kavramları (ör. olmayan şube, sekreter, stok) ASLA ekleme."
                                ),
                            },
                            {"role": "user", "content": h_prompt},
                        ],
                        model=self.model,
                        think=False,
                        fmt=h_schema,
                        num_ctx=self.num_ctx,
                        num_predict=640,
                    )
                    total_eval_tokens += int(h_resp.get("eval_count") or 0)
                    h_obj = json.loads((h_resp.get("message") or {}).get("content", "{}"))
                    for g in h_obj.get("gizli_gereksinimler") or []:
                        ev_raw = str(g.get("kanit_alintisi") or "").strip()
                        ev_res = verify_quote_in_turns(ev_raw, turns, role_filter="musteri", min_score=0.45)
                        hidden_objs.append(
                            HiddenRequirement(
                                id=f"GR-{len(hidden_objs) + 1}",
                                baslik=str(g.get("baslik") or "").strip(),
                                aciklama=str(g.get("aciklama") or "").strip(),
                                tetikleyici_kural=str(g.get("tetikleyici") or "kural_ek"),
                                kanit=EvidenceMatch(
                                    kanit=ev_raw,
                                    dogrulandi=ev_res["verified"],
                                    skor=ev_res["score"],
                                    kaynak_turlar=ev_res["source_turns"],
                                    eslesen_rol=ev_res["matched_role"],
                                ),
                            )
                        )
                except Exception:
                    pass

        md = render_verified_markdown(stories, hidden_objs, include_evidence=True)
        total_wall_s = round(time.perf_counter() - t_start, 2)

        telemetry = PipelineTelemetry(
            model=self.model,
            think=think,
            total_wall_s=total_wall_s,
            initial_wall_s=initial_wall_s,
            load_s=load_s,
            tautology_fixes=taut_fixes,
            coverage_calls=coverage_calls,
            coverage_added_stories=coverage_added,
            initial_missing_items=[f"[{m['kategori']}] {m['madde']}" for m in initial_missing],
            remaining_missing_items=[f"[{m['kategori']}] {m['madde']}" for m in remaining_missing],
            fired_hidden_triggers=trigger_ids,
            verified_story_count=sum(1 for s in stories if s.kanit.dogrulandi),
            unverified_story_count=sum(1 for s in stories if not s.kanit.dogrulandi),
            actor_reclassifications=actor_reclassifications,
            semantic_flags=semantic_flags,
            allowed_actors=allowed_actors,
            eval_tokens_total=total_eval_tokens,
        )
        return ReportResult(
            user_stories=stories,
            gizli_gereksinimler=hidden_objs,
            markdown=md,
            telemetry=telemetry,
        )

    def generate_baseline_report(
        self,
        sektor: str,
        turns: list[dict[str, Any]],
    ) -> ReportResult:
        """Taban cizgi (Baseline): Duz gemma4_e4b think=False + statik JSON (4 katman YOK)."""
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
        resp = self.client.chat(
            [
                {"role": "system", "content": base_sys},
                {"role": "user", "content": user_msg},
            ],
            model=self.model,
            think=False,
            fmt=base_schema,
            num_ctx=self.num_ctx,
            num_predict=3072,
        )
        wall_s = round(time.perf_counter() - t_start, 2)
        load_s = round(float(resp.get("load_duration", 0)) / 1e9, 2)
        eval_toks = int(resp.get("eval_count") or 0)
        parsed = json.loads((resp.get("message") or {}).get("content", "{}"))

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
                tetikleyici_kural="baseline_serbest",
            )
            for idx, g in enumerate(parsed.get("gizli_gereksinimler") or [], 1)
        ]

        md = render_verified_markdown(stories, hidden, include_evidence=False)
        tel = PipelineTelemetry(
            model=self.model,
            think=False,
            total_wall_s=wall_s,
            initial_wall_s=wall_s,
            load_s=load_s,
            eval_tokens_total=eval_toks,
        )
        return ReportResult(user_stories=stories, gizli_gereksinimler=hidden, markdown=md, telemetry=tel)
