"""Veri modelleri ve ortak sabitler."""
from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Any

CATEGORIES: list[str] = [
    "aktorler",
    "is_akislari",
    "veriler",
    "is_kurallari",
    "entegrasyonlar",
    "fonksiyonel_olmayan",
]

CATEGORY_LABELS: dict[str, str] = {
    "aktorler": "Aktörler (Kullanıcı Rolleri)",
    "is_akislari": "İş Akışları (Süreç Adımları)",
    "veriler": "Veriler ve Kayıtlar",
    "is_kurallari": "İş Kuralları, Limitler ve Yetkiler",
    "entegrasyonlar": "Entegrasyonlar ve Cihazlar",
    "fonksiyonel_olmayan": "Hız, Güvenlik, Erişim ve Kullanım Koşulları",
}

CATEGORY_PROMPT_DESCRIPTIONS: dict[str, str] = {
    "aktorler": "aktörler (sistemi kimlerin kullanacağı ve görev/rolleri)",
    "is_akislari": "iş akışları (süreç adımlarının baştan sona nasıl ilerlediği)",
    "veriler": "veriler (hangi bilgi, evrak ve kayıtların tutulacağı)",
    "is_kurallari": "iş kuralları (koşullar, limitler, iptal/onay kuralları ve rol yetki kısıtları)",
    "entegrasyonlar": "entegrasyonlar (bağlanılacak diğer yazılım, muhasebe, ödeme, SMS veya cihazlar)",
    "fonksiyonel_olmayan": "hız, eşzamanlı kullanım, mobil/çevrimdışı çalışma, veri saklama veya kullanım kolaylığı beklentileri",
    "kapanis": "görüşmeyi kibarca sonlandırma, kısa teşekkür ve eklemek istediği son bir nokta olup olmadığını teyit etme",
}

CATEGORY_SCHEMA: dict[str, Any] = {
    "type": "object",
    "properties": {c: {"type": "array", "items": {"type": "string"}} for c in CATEGORIES},
    "required": CATEGORIES,
}

DEFAULT_MODEL = "gemma4:e4b-it-qat"
DEEP_ANALYSIS_MODEL = "qwen3.5:9b"

# Eski manuel/sorunlu araclarin yanlislikla entegrasyon diye eklenmesini engellemek icin
LEGACY_MANUAL_TERMS = (
    "kağıt defter", "kâğıt defter", "defter", "duvar ajandası", "ajanda",
    "tahta pano", "kağıt makbuz", "kâğıt makbuz", "klasör", "wetransfer",
)


@dataclass
class Turn:
    no: int
    rol: str  # "bot" | "musteri"
    metin: str
    hedef_alan: str | None = None

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class Checklist:
    aktorler: list[str] = field(default_factory=list)
    is_akislari: list[str] = field(default_factory=list)
    veriler: list[str] = field(default_factory=list)
    is_kurallari: list[str] = field(default_factory=list)
    entegrasyonlar: list[str] = field(default_factory=list)
    fonksiyonel_olmayan: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, list[str]]:
        return {c: list(getattr(self, c)) for c in CATEGORIES}

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "Checklist":
        kwargs = {}
        for c in CATEGORIES:
            vals = data.get(c) or []
            cleaned = []
            seen = set()
            for v in vals:
                s = str(v).strip()
                if s and s.lower() not in seen:
                    seen.add(s.lower())
                    cleaned.append(s)
            kwargs[c] = cleaned
        return cls(**kwargs)

    def total_items(self) -> int:
        return sum(len(getattr(self, c)) for c in CATEGORIES)

    def filled_categories(self) -> int:
        return sum(1 for c in CATEGORIES if len(getattr(self, c)) > 0)

    def completion_ratio(self) -> float:
        targets = {
            "aktorler": 2,
            "is_akislari": 2,
            "veriler": 2,
            "is_kurallari": 2,
            "entegrasyonlar": 1,
            "fonksiyonel_olmayan": 1,
        }
        score = sum(min(1.0, len(getattr(self, c)) / targets[c]) for c in CATEGORIES)
        return round(score / len(CATEGORIES), 3)


@dataclass
class InterviewSession:
    session_id: str
    sektor: str = "genel yazılım projesi"
    turlar: list[Turn] = field(default_factory=list)
    kontrol_listesi: Checklist = field(default_factory=Checklist)
    sorulma_sayisi: dict[str, int] = field(default_factory=lambda: {c: 0 for c in CATEGORIES})
    tamamlandi: bool = False

    def next_turn_no(self) -> int:
        return len(self.turlar) + 1

    def to_dict(self) -> dict[str, Any]:
        return {
            "session_id": self.session_id,
            "sektor": self.sektor,
            "turlar": [t.to_dict() for t in self.turlar],
            "kontrol_listesi": self.kontrol_listesi.to_dict(),
            "sorulma_sayisi": dict(self.sorulma_sayisi),
            "tamamlandi": self.tamamlandi,
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "InterviewSession":
        return cls(
            session_id=data["session_id"],
            sektor=data.get("sektor", "genel yazılım projesi"),
            turlar=[Turn(**t) for t in data.get("turlar", [])],
            kontrol_listesi=Checklist.from_dict(data.get("kontrol_listesi", {})),
            sorulma_sayisi={c: int(data.get("sorulma_sayisi", {}).get(c, 0)) for c in CATEGORIES},
            tamamlandi=bool(data.get("tamamlandi", False)),
        )


@dataclass
class EvidenceMatch:
    kanit: str
    dogrulandi: bool
    skor: float
    kaynak_turlar: list[int] = field(default_factory=list)
    eslesen_rol: str = "none"
    not_bilgisi: str = ""

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class UserStory:
    id: str
    aktor: str
    amac: str
    ozellik: str
    cumle: str
    kabul_kriterleri: list[str]
    kanit: EvidenceMatch
    teyit_gerekli: bool = False
    ek_kapsama_cagrisi: bool = False
    totoloji_onarildi: bool = False

    def to_dict(self) -> dict[str, Any]:
        d = asdict(self)
        d["kanit"] = self.kanit.to_dict()
        return d


@dataclass
class HiddenRequirement:
    id: str
    baslik: str
    aciklama: str
    tetikleyici_kural: str = "model_cikarimi"
    kanit: EvidenceMatch | None = None

    def to_dict(self) -> dict[str, Any]:
        d = asdict(self)
        if self.kanit is not None:
            d["kanit"] = self.kanit.to_dict()
        return d


@dataclass
class PipelineTelemetry:
    model: str
    think: bool
    total_wall_s: float
    initial_wall_s: float
    load_s: float
    tautology_fixes: int = 0
    coverage_calls: int = 0
    coverage_added_stories: int = 0
    initial_missing_items: list[str] = field(default_factory=list)
    remaining_missing_items: list[str] = field(default_factory=list)
    fired_hidden_triggers: list[str] = field(default_factory=list)
    verified_story_count: int = 0
    unverified_story_count: int = 0
    actor_reclassifications: int = 0
    semantic_flags: int = 0
    allowed_actors: list[str] = field(default_factory=list)
    eval_tokens_total: int = 0

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class ReportResult:
    user_stories: list[UserStory]
    gizli_gereksinimler: list[HiddenRequirement]
    markdown: str
    telemetry: PipelineTelemetry

    def to_dict(self) -> dict[str, Any]:
        return {
            "user_stories": [s.to_dict() for s in self.user_stories],
            "gizli_gereksinimler": [g.to_dict() for g in self.gizli_gereksinimler],
            "markdown": self.markdown,
            "telemetry": self.telemetry.to_dict(),
        }
