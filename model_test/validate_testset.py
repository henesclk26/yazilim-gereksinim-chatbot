"""Test setini dogrular: sayilar, cumle araligi, tur araligi, anahtarlar, sektor dagilimi."""
import json
import re
import sys
from collections import Counter

from common import CATEGORIES, TESTSET

errors, info = [], []


def load(name):
    with open(TESTSET / name, encoding="utf-8") as f:
        return json.load(f)


def n_sentences(text):
    return len([s for s in re.split(r"(?<=[.!?])\s+", text.strip()) if s])


# --- musteri cevaplari ---
c = load("musteri_cevaplari.json")["cevaplar"]
if len(c) != 15:
    errors.append(f"musteri cevabi sayisi {len(c)} != 15")
ids = set()
for r in c:
    ids.add(r["id"])
    ns = n_sentences(r["metin"])
    if not 2 <= ns <= 6:
        errors.append(f"{r['id']}: {ns} cumle (2-6 olmali)")
    for g in r["altin"]:
        if g["kategori"] not in CATEGORIES:
            errors.append(f"{g['id']}: gecersiz kategori {g['kategori']}")
        for a in g.get("alternatif_kategoriler", []):
            if a not in CATEGORIES:
                errors.append(f"{g['id']}: gecersiz alternatif {a}")
        if g["kanit"].replace(" ... ", " ").split(" ... ")[0] and not any(
            part.strip() in r["metin"] for part in g["kanit"].split("...")
        ):
            errors.append(f"{g['id']}: kanit metinde yok -> {g['kanit']!r}")
info.append(f"Musteri cevabi: {len(c)}, altin oge: {sum(len(r['altin']) for r in c)}, "
            f"belirsiz oge: {sum(1 for r in c for g in r['altin'] if g.get('belirsiz'))}")
cat_count = Counter(g["kategori"] for r in c for g in r["altin"])
info.append("Cevap altin ogeleri kategori dagilimi: " + json.dumps(cat_count, ensure_ascii=False))
sektor_c = Counter(r["sektor"] for r in c)
info.append("Cevap sektorleri: " + json.dumps(sektor_c, ensure_ascii=False))

# --- soru vakalari ---
q = load("soru_vakalari.json")["vakalar"]
if len(q) != 15:
    errors.append(f"soru vakasi sayisi {len(q)} != 15")
hedef = Counter(v["hedef_alan"] for v in q)
for cat in CATEGORIES:
    if hedef[cat] < 2:
        errors.append(f"hedef alan '{cat}' icin {hedef[cat]} vaka (>=2 olmali)")
for v in q:
    if set(v["kontrol_listesi"]) != set(CATEGORIES):
        errors.append(f"{v['id']}: kontrol_listesi anahtarlari kategorilerle uyusmuyor")
    if v["hedef_alan"] not in CATEGORIES:
        errors.append(f"{v['id']}: gecersiz hedef_alan")
    if not v.get("hedef_anahtar") or not v.get("hedef_konu"):
        errors.append(f"{v['id']}: hedef_konu/hedef_anahtar eksik")
partly = sum(1 for v in q if v["kontrol_listesi"][v["hedef_alan"]])
info.append(f"Soru vakasi: {len(q)}, hedef alan dagilimi: {json.dumps(hedef, ensure_ascii=False)}; "
            f"hedef alani kismen dolu olan: {partly}")

# --- transkriptler ---
tr_files = sorted(p.name for p in TESTSET.glob("transkript_*.json"))
if len(tr_files) != 3:
    errors.append(f"transkript sayisi {len(tr_files)} != 3")
all_text = ""
for fn in tr_files:
    t = load(fn)
    n = len(t["turlar"])
    if not 15 <= n <= 25:
        errors.append(f"{t['id']}: {n} tur (15-25 olmali)")
    nos = [x["no"] for x in t["turlar"]]
    if nos != list(range(1, n + 1)):
        errors.append(f"{t['id']}: tur numaralari ardisik degil")
    if len(t["gizli_gereksinimler"]) < 3:
        errors.append(f"{t['id']}: gizli gereksinim {len(t['gizli_gereksinimler'])} < 3")
    for g in t["acik_gereksinimler"] + t["gizli_gereksinimler"]:
        if g["kategori"] not in CATEGORIES:
            errors.append(f"{g['id']}: gecersiz kategori")
        for k in g.get("kanit_tur", g.get("ilgili_tur", [])):
            if k not in nos:
                errors.append(f"{g['id']}: tur {k} yok")
    cust = " ".join(x["metin"] for x in t["turlar"] if x["rol"] == "musteri")
    for kw in ("KVKK", "yedek", "denetim kaydı", "audit", "felaket"):
        if kw.lower() in cust.lower():
            errors.append(f"{t['id']}: gizli gereksinim anahtari '{kw}' musteri turunda geciyor")
    all_text += cust + " "
    info.append(f"{t['id']} ({t['sektor']}): {n} tur, acik {len(t['acik_gereksinimler'])}, "
                f"gizli {len(t['gizli_gereksinimler'])}")

# --- few-shot sizinti kontrolu ---
for kw in ("kütüphane", "otel", "resepsiyon"):
    if kw in all_text.lower() or any(kw in r["metin"].lower() for r in c):
        errors.append(f"few-shot sektoru '{kw}' test verisinde geciyor (sizinti)")

# --- sektor yayilimi ---
sektorler = {r["sektor"] for r in c} | {load(f)["sektor"].split(" (")[0] for f in tr_files}
info.append(f"Kapsanan sektor sayisi: {len(sektorler)} -> {sorted(sektorler)}")

print("\n".join(info))
if errors:
    print("\nHATALAR:")
    print("\n".join(" - " + e for e in errors))
    sys.exit(1)
print("\nTum kontroller gecti.")
