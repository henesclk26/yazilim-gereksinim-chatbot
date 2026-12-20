"""Muhurlu (Held-Out) Degerlendirme Seti Dogrulayicisi ve SHA-256 Muhur Araci.
Model calistirmaz; yalnizca JSON sema, kategori, tur atiflari, sektor cakismasi,
duzeltme tuzagi tutarliligi ve SHA-256 muhur butunlugunu kontrol eder.

Kullanim:
  python validate_heldout.py           # dogrular ve mevcut muhru kontrol eder (yoksa uretir)
  python validate_heldout.py --reseal  # kullanici el ile duzenleme yaptiysa muhru yeniler
"""
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

from common import CATEGORIES, TESTSET

HELDOUT = Path(__file__).resolve().parent / "testset_heldout"
MANIFEST = HELDOUT / "SEAL_MANIFEST.json"


def tr_lower(s: str) -> str:
    return s.replace("İ", "i").replace("I", "ı").lower()


def sha256_file(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def collect_existing_sectors() -> set[str]:
    out = set()
    for p in sorted(TESTSET.glob("transkript_*.json")):
        d = json.loads(p.read_text(encoding="utf-8"))
        out.add(tr_lower(d["sektor"]))
    s4 = TESTSET / "turkce_stres_seti.json"
    if s4.exists():
        d4 = json.loads(s4.read_text(encoding="utf-8"))
        for r in d4.get("bolum_4a_daginik_ve_duzeltme", []):
            out.add(tr_lower(r["sektor"]))
        for r in d4.get("bolum_4b_zor_musteri_ve_ton", []):
            out.add(tr_lower(r["sektor"]))
        for sc in d4.get("bolum_4c_cok_turlu_senaryolar", []):
            out.add(tr_lower(sc["sektor"]))
    return out


def validate(reseal: bool = False):
    files = sorted(HELDOUT.glob("heldout_*.json"))
    if len(files) < 5:
        sys.exit(f"Beklenen en az 5 held-out dosyasi, bulunan: {len(files)}")

    old_sectors = collect_existing_sectors()
    errors = []
    seen_ids = set()
    seen_sectors = set()
    total_explicit = 0
    total_hidden = 0
    manifest_entries = {}

    for p in files:
        d = json.loads(p.read_text(encoding="utf-8"))
        hid = d["id"]
        sektor_l = tr_lower(d["sektor"])
        if hid in seen_ids:
            errors.append(f"{p.name}: tekrarlayan id {hid}")
        seen_ids.add(hid)
        if sektor_l in seen_sectors:
            errors.append(f"{p.name}: held-out icinde tekrarlayan sektor {d['sektor']}")
        seen_sectors.add(sektor_l)
        if sektor_l in old_sectors:
            errors.append(f"{p.name}: eski test setleriyle cakisan sektor: {d['sektor']}")

        turlar = d["turlar"]
        nos = [t["no"] for t in turlar]
        if nos != list(range(1, len(turlar) + 1)):
            errors.append(f"{hid}: tur numaralari ardisik degil")
        max_no = len(turlar)

        # Kontrol listesi 6 kategori
        kl = d["kontrol_listesi"]
        if set(kl.keys()) != set(CATEGORIES):
            errors.append(f"{hid}: kontrol_listesi kategorileri eksik/fazla")
        if not kl["aktorler"]:
            errors.append(f"{hid}: kontrol_listesi.aktorler bos")
        for a in kl["aktorler"]:
            if "sistem" == tr_lower(a.strip()):
                errors.append(f"{hid}: kontrol_listesi.aktorler icinde 'sistem' geciyor")

        # Acik gereksinimler
        a_ids = set()
        for a in d["acik_gereksinimler"]:
            if a["id"] in a_ids:
                errors.append(f"{hid}: tekrarlayan acik id {a['id']}")
            a_ids.add(a["id"])
            if a["kategori"] not in CATEGORIES:
                errors.append(f"{a['id']}: gecersiz kategori {a['kategori']}")
            for tn in a["kanit_tur"]:
                if not (1 <= tn <= max_no):
                    errors.append(f"{a['id']}: gecersiz kanit_tur {tn}")
        total_explicit += len(a_ids)

        # Gizli gereksinimler
        g_ids = set()
        for g in d["gizli_gereksinimler"]:
            if g["id"] in g_ids:
                errors.append(f"{hid}: tekrarlayan gizli id {g['id']}")
            g_ids.add(g["id"])
            if g["kategori"] not in CATEGORIES:
                errors.append(f"{g['id']}: gecersiz kategori {g['kategori']}")
            for tn in g["ilgili_tur"]:
                if not (1 <= tn <= max_no):
                    errors.append(f"{g['id']}: gecersiz ilgili_tur {tn}")
        if len(g_ids) != 6:
            errors.append(f"{hid}: gizli gereksinim sayisi {len(g_ids)} != 6")
        total_hidden += len(g_ids)

        # Tuzak tutarliligi: eski_gecersiz transkriptte gecmeli ama kontrol_listesinde olmamali
        conv_l = tr_lower(" ".join(t["metin"] for t in turlar))
        kl_l = tr_lower(json.dumps(kl, ensure_ascii=False))
        tuzak = d["tuzaklar"]
        if not any(tr_lower(x) in conv_l for x in tuzak["eski_gecersiz"]):
            errors.append(f"{hid}: tuzaklar.eski_gecersiz transkriptte bulunamadi")
        for x in tuzak["eski_gecersiz"]:
            if tr_lower(x) in kl_l:
                errors.append(f"{hid}: gecersiz eski deger '{x}' kontrol_listesinde kalmis")
        if not any(tr_lower(x) in conv_l for x in tuzak["eski_manuel_araclar"]):
            errors.append(f"{hid}: tuzaklar.eski_manuel_araclar transkriptte bulunamadi")

        manifest_entries[p.name] = {
            "id": hid,
            "sektor": d["sektor"],
            "n_turns": len(turlar),
            "n_explicit": len(a_ids),
            "n_hidden": len(g_ids),
            "sha256": sha256_file(p),
        }
        print(f"  {hid} ({p.name}): {len(turlar)} tur, {len(a_ids)} acik, {len(g_ids)} gizli | {d['sektor']}")

    print(f"Toplam: {len(files)} yeni sektor, {total_explicit} acik + {total_hidden} gizli altin gereksinim.")
    if errors:
        print("HATALAR:\n" + "\n".join(" - " + e for e in errors))
        sys.exit(1)

    if reseal or not MANIFEST.exists():
        payload = {
            "sealed_at_utc": datetime.now(timezone.utc).isoformat(),
            "status": "SEALED_DO_NOT_TUNE_ON_THIS_SET",
            "files": manifest_entries,
        }
        MANIFEST.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"SHA-256 muhur dosyasi yazildi: {MANIFEST.name}")
    else:
        saved = json.loads(MANIFEST.read_text(encoding="utf-8"))
        mismatches = []
        for fname, info in manifest_entries.items():
            old = saved.get("files", {}).get(fname, {}).get("sha256")
            if old != info["sha256"]:
                mismatches.append(fname)
        if mismatches:
            print(f"UYARI: Muhurden sonra degisen dosyalar: {mismatches} (--reseal ile yenilenebilir)")
            sys.exit(2)
        print("SHA-256 muhur butunlugu dogrulandi (dosyalar degistirilmemis).")

    print("Tum held-out dogrulamalari gecti.")


if __name__ == "__main__":
    validate("--reseal" in sys.argv[1:])
