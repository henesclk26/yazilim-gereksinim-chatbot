"""Yazilim Gereksinim Toplama Gorusmecisi.docx belgesini nihai mimari, deneysel tablolar ve grafiklerle gunceller.

Word belgesi ve orijinal yedegi depoya dahil degildir (yerel dosyalardir). Imza bilgileri koda yazilmaz;
calistirirken verilir:

    python model_test/update_docx.py --yazar "Ad SOYAD" --numara "Ogrenci No"

veya TEZ_YAZAR / TEZ_NUMARA ortam degiskenleriyle. Verilmezlerse belge imzasiz kaydedilir.
"""
from __future__ import annotations

import argparse
import os
import shutil
from pathlib import Path

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor

ROOT = Path(__file__).resolve().parent.parent
DOCX_PATH = ROOT / "Yazılım Gereksinim Toplama Görüşmecisi.docx"
CHARTS_DIR = ROOT / "model_test" / "results" / "charts"
# Belgenin el degmemis orijinal kopyasi; betik her seferinde bundan calisir (idempotent). Yerel, depoya girmez.
BACKUP_PATH = ROOT / ".yedek" / "Yazilim_Gereksinim_Orig_Backup.docx"


def set_cell_shading(cell, fill_hex: str) -> None:
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), fill_hex)
    tcPr.append(shd)


def set_paragraph_lead_bold(p, lead: str, body: str) -> None:
    p.text = ""
    r1 = p.add_run(lead)
    r1.bold = True
    p.add_run(body)


def add_styled_table(doc: Document, headers: list[str], rows: list[list[str]]) -> None:
    table = doc.add_table(rows=1 + len(rows), cols=len(headers))
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER

    hdr_cells = table.rows[0].cells
    for idx, text in enumerate(headers):
        hdr_cells[idx].text = ""
        p = hdr_cells[idx].paragraphs[0]
        r = p.add_run(text)
        r.bold = True
        r.font.size = Pt(9.5)
        r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        set_cell_shading(hdr_cells[idx], "1E3A5F")

    for r_idx, r_data in enumerate(rows):
        cells = table.rows[r_idx + 1].cells
        bg = "F8FAFC" if r_idx % 2 == 1 else "FFFFFF"
        for c_idx, val in enumerate(r_data):
            cells[c_idx].text = ""
            p = cells[c_idx].paragraphs[0]
            r = p.add_run(val)
            r.font.size = Pt(9.0)
            if c_idx == 0 and ("Gemma 4 E4B" in val or "4 Katmanlı" in val):
                r.bold = True
            set_cell_shading(cells[c_idx], bg)

    spacer = doc.add_paragraph()
    spacer.paragraph_format.space_before = Pt(2)
    spacer.paragraph_format.space_after = Pt(4)


def add_chart(doc: Document, filename: str, caption: str, width_in: float = 6.2) -> None:
    img_path = CHARTS_DIR / filename
    if not img_path.exists():
        raise FileNotFoundError(f"Grafik bulunamadi: {img_path}")
    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.space_before = Pt(6)
    p_img.paragraph_format.space_after = Pt(2)
    p_img.add_run().add_picture(str(img_path), width=Inches(width_in))

    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cap.paragraph_format.space_before = Pt(0)
    p_cap.paragraph_format.space_after = Pt(8)
    rc = p_cap.add_run(caption)
    rc.italic = True
    rc.font.size = Pt(9.0)
    rc.font.color.rgb = RGBColor(0x47, 0x55, 0x69)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--yazar", default=os.environ.get("TEZ_YAZAR", ""), help="Imzadaki ad soyad")
    ap.add_argument("--numara", default=os.environ.get("TEZ_NUMARA", ""), help="Imzadaki ogrenci numarasi")
    args = ap.parse_args()
    yazar, numara = args.yazar.strip(), args.numara.strip()

    if not BACKUP_PATH.exists():
        BACKUP_PATH.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(DOCX_PATH, BACKUP_PATH)
        print(f"Orijinal yedek alindi: {BACKUP_PATH}")

    # Her zaman temiz orijinal kopyadan calis (idempotent)
    doc = Document(str(BACKUP_PATH))

    # 1. Mevcut guncellenmesi gereken paragraflari duzenle
    for p in doc.paragraphs:
        txt = p.text.strip()
        if txt.startswith("Görüşme bitince daha yüksek parametreli model"):
            p.text = (
                "Görüşme bitince müşteri özet teyit ekranına geçer; bu anda arka planda başlayan "
                "4 katmanlı doğrulama boru hattı (dinamik aktör şeması + totoloji onarımı, "
                "müşteri kanıtı doğrulama, kontrol listesi kapsama döngüsü ve kural tabanlı gizli "
                "gereksinim tetikleyicileri) aynı modelle user story'leri ve müşterinin açıkça "
                "söylemediği gizli gereksinimleri üretir."
            )
        elif txt.startswith("Teknolojiler:"):
            set_paragraph_lead_bold(
                p,
                "Teknolojiler: ",
                "Ollama (gemma4:e4b-it-qat, ~5,1 GB VRAM), FastAPI, SQLite ve SSE token akışlı "
                "Türkçe web arayüzü. (Başlangıçta aday olarak değerlendirilen Qwen/Gemma/Nemotron "
                "ailelerinden toplam 6 yerel model 8 GB VRAM altında karşılaştırmalı testlerden "
                "geçirilmiş ve nihai tek-model + doğrulama boru hattı mimarisine karar verilmiştir.)",
            )
        elif txt.startswith("Bu projenin katkısı:"):
            set_paragraph_lead_bold(
                p,
                "Bu projenin katkısı: ",
                "Türkçe, tamamen lokal ve 8 GB VRAM'e sığan bir gereksinim görüşme ve analiz sistemi. "
                "Küçük modellerin zayıflığı (Llama 3.1 8B sonucu), görüşmenin kontrolünü koda veren "
                "6 kategorili kontrol listesi ve rapor aşamasındaki 4 katmanlı nöro-sembolik "
                "doğrulama boru hattıyla telafi edilmiştir.",
            )

    # 2. Karsilastirma tablosunun "Bu proje" satirini guncelle
    t0 = doc.tables[0]
    for row in t0.rows:
        if row.cells[0].text.strip() == "Bu proje":
            row.cells[2].text = "Gemma 4 E4B (QAT, Ollama) + 4 Katmanlı Doğrulama"
            row.cells[5].text = (
                "Mühürlü 6 sektörde final 2×2 ablasyon (ae36e95, ön değ.): açık recall %83,2→%95,2 "
                "[89,9–97,8]; gizli recall (9-sınıf) %44,4→%83,3 [68,1–92,1]; 0 'Bir Sistem olarak' ve 0 eski kural"
            )

    # 3. Eski bos list paragraflari ve sekme ile hizalanmis imzayi temizle (sona duzgun eklenecek)
    body_el = doc._body._body
    for p in list(doc.paragraphs):
        t = p.text.strip()
        if t in {"", yazar, numara} and p.style.name == "List Paragraph":
            body_el.remove(p._p)

    # 4. Yeni Bolum 1: Model Secimi ve Deneysel Bulgular
    doc.add_heading("Model Seçimi ve Deneysel Bulgular", level=2)
    doc.add_paragraph(
        "Nihai modeli belirlemek amacıyla RTX 4060 Laptop GPU (8 GB VRAM, 16 GB RAM) üzerinde "
        "6 yerel aday model (Gemma 4 E4B QAT, Gemma 4 12B QAT, Qwen 3.5 9B, Qwen 3.5 4B, "
        "Nemotron 3.5 Bolt E4B ve Turkish-Gemma 9B T1) beş aşamalı bir kıyaslamaya tabi tutulmuştur: "
        "(1) hız ve VRAM yerleşimi, (2) 500 soruluk Türkçe MMLU-v2 (+%95 Wilson güven aralığı ve "
        "eşleştirilmiş kesin McNemar testi), (3) 15 vakalık Türkçe bilgi çıkarma (F1) ve soru üretimi, "
        "(4) 10 görünmeyen sektörde dağınık Türkçe ve zor müşteri stres testi, (5) 15 turluk gerçek "
        "görüşme sonrası tek-model ve hibrit model geçiş (swap) testi."
    )

    add_styled_table(
        doc,
        ["Aday Model", "Hız (tok/s)", "GPU Yerleşimi", "MMLU-v2 (N=500)", "Test 3b F1", "Karar"],
        [
            ["Gemma 4 E4B (QAT)", "57,7", "%100 GPU (~5,1 GB*)", "%57,4 (±4,3)", "%85,6", "Seçildi (canlı sohbet + rapor)"],
            ["Nemotron 3.5 Bolt E4B", "91,4", "%100 GPU (~7,2 GB*)", "%55,2 (±4,3)", "%86,1", "Elendi (dağınık TR zayıf, 51 sn soğuk)"],
            ["Qwen 3.5 9B", "40,9", "%100 GPU (8K) / %85,5 (16K)", "%60,0 (±4,3)", "%85,5", "Elendi (thinking sınırı, 16K taşma)"],
            ["Gemma 4 12B (QAT)", "13,0", "%73,4 (RAM taşması)", "%65,0 (±4,2)", "%89,6", "Elendi (canlı sohbet için çok yavaş)"],
            ["Qwen 3.5 4B", "65,1", "%100 GPU", "—", "—", "Elendi (Türkçe akıcılık ve soru zayıf)"],
            ["Turkish-Gemma 9B T1", "23,4", "%80,9 (RAM taşması)", "—", "—", "Elendi (JSON şema uyumu ve hız zayıf)"],
        ],
    )

    doc.add_paragraph(
        "Test 2'de Gemma 4 12B diğer küçük modellerden istatistiksel olarak anlamlı biçimde yüksek "
        "doğruluk elde etmiştir (Gemma 4 E4B'ye karşı +7,6 puan, McNemar p=0,0006); ancak %73,4 GPU "
        "yerleşimiyle 13 tok/s'de kaldığından canlı görüşmeye uygun bulunmamıştır. Qwen 3.5 9B (%60,0), "
        "Gemma 4 E4B (%57,4) ve Nemotron E4B (%55,2) arasındaki farklar istatistiksel olarak anlamlı "
        "değildir (p > 0,17). Test 4'te (zor müşteri ve dağınık Türkçe) Gemma 4 E4B 10 vakanın 8'inde "
        "Nemotron'u geride bırakmış (2 beraberlik, 0 yenilgi), Nemotron ise S01'de özne-nesneyi ters "
        "çevirip S05'te kuralı yanlış çıkarmıştır. Test 5'te nvidia-smi ölçümleri iki E4B modelin "
        "birlikte ~12,24 GB toplam VRAM gerektirdiğini (*ölçümler ~0,9 GB sistem/masaüstü taban "
        "kullanımını içerir; model ek yükü ~4,2 GB ve ~6,3 GB olup 8 GB kartta eşzamanlı tutulamaz) "
        "ve gerçek model geçişinin 12–13 sn eklediğini göstermiştir. Bu nedenle sıfır geçiş süreli "
        "tek-model Gemma 4 E4B mimarisi kesinleştirilmiştir."
    )

    add_chart(
        doc,
        "01_hiz_ve_vram.png",
        "Şekil 1. RTX 4060 (8 GB VRAM) üzerinde 6 aday modelin ısınmış üretim hızı ve GPU bellek yerleşimi.",
    )
    add_chart(
        doc,
        "02_turkish_mmlu_ci.png",
        "Şekil 2. Türkçe MMLU-v2 (500 soru) doğruluk oranları, %95 Wilson güven aralıkları ve McNemar testi sonuçları.",
    )
    add_chart(
        doc,
        "04_test5_gercek_swap_vram.png",
        "Şekil 3. Test 5: 15 turluk görüşme sonrası gerçek model geçişi (swap) süresi ve nvidia-smi VRAM sınırı.",
    )

    # 5. Yeni Bolum 2: 4 Katmanli Dogrulama Boru Hatti ve Muhurlu 2x2 Ablasyon
    doc.add_heading("4 Katmanlı Doğrulama Boru Hattı ve Mühürlü 2×2 Ablasyon Sonuçları", level=2)
    doc.add_paragraph(
        "Tek-geçişli (baseline) Gemma 4 E4B raporlarında gözlenen 'Bir Sistem olarak' aktör kayması, "
        "amaç-özellik tekrarı (totoloji), uzun transkriptte entegrasyon/kural atlama ve düşük gizli "
        "gereksinim kapsaması sorunlarını modeli büyütmeden çözmek için 4 katmanlı nöro-sembolik bir "
        "doğrulama boru hattı geliştirilmiştir: (1) dinamik aktör enum şeması ve totoloji onarımı, "
        "(2) yalnızca müşteri turlarında bulanık kanıt alıntı doğrulama (mimari özellik; eşik 0,50), "
        "(3) kontrol listesine dayalı kapsama döngüsü (en fazla 2 hedefli ek çağrı) ve Türkçe yazılı "
        "sayı normalizasyonuyla (üç→3, yüzde 10→%10) mükerrer temizliği, (3.5) aktör→görev haritası "
        "ile tek-çağrılı aktör/anlamsal sadakat denetimi ve (4) KVKK, RBAC, denetim kaydı, çevrimdışı "
        "çalışma, yasal saklama, eşzamanlılık gibi 9 genel risk sınıfı için alan-bağımsız deterministik "
        "gizli gereksinim tetikleyicileri."
    )
    doc.add_paragraph(
        "Aşırı uyumu (overfitting) önlemek amacıyla tüm ayarlamalar yalnızca eski geliştirme setinde "
        "yapılmış; nihai ölçüm, geliştirme sürecinde hiç görülmemiş 6 yeni sektörden (özel kreş, halı "
        "yıkama, sürücü kursu, nakliyat/depo, 2 şubeli optik ve matbaa — toplam 125 açık ve 36 gizli "
        "altın gereksinim) oluşan SHA-256 mühürlü held-out setinde (H01–H06) gerçekleştirilmiştir. "
        "Teslim edilen son kod git commit ae36e95 (report_pipeline.py SHA-256: 83e39cc23eb6...) ile "
        "dondurulmuş ve thinking × 4 katman etkisini ayrıştıran final 2×2 doğrulama koşusu bu tek "
        "sürüm üzerinde tamamlanmıştır."
    )

    add_styled_table(
        doc,
        ["Kol (H01–H06, Gemma 4 E4B)", "Açık Recall (%95 GA)", "Gizli Recall (9-Sınıf, %95 GA)", "Gizli Prec.", "\"Bir Sistem\" / Rol Kayması", "Tekrarsız / Tot. / Eski", "Ort. Süre"],
        [
            ["Baseline (think=False)", "%83,2 [75,7–88,7]", "%44,4 [29,5–60,4]", "%44,4 (16/36)", "5 / 1 (%1,7)", "%100,0 / 11 / 1", "29,7 sn"],
            ["Baseline (think=True)", "%89,6 [83,0–93,8]", "%33,3 [20,2–49,7]", "%33,3 (12/36)", "9 / 0 (%0,0)", "%98,3 / 1 / 0", "48,1 sn"],
            ["4 Katmanlı (verified_fast)", "%93,6 [87,9–96,7]", "%83,3 [68,1–92,1]", "%71,4 (30/42)", "0 / 8 (%10,0)", "%98,8 / 0 / 0", "70,1 sn"],
            ["4 Katmanlı (verified_deep)", "%95,2 [89,9–97,8]", "%83,3 [68,1–92,1]", "%71,4 (30/42)", "0 / 6 (%8,1)", "%97,3 / 1 / 0", "105,4 sn"],
        ],
    )

    doc.add_paragraph(
        "Faktöriyel ayrıştırma, thinking modunun tek başına açık yakalamayı (+6,4 puan) ve kural "
        "temizliğini iyileştirdiğini ancak 'Bir Sistem olarak' hatasını artırdığını (5→9) ve gizli "
        "yakalamayı düşürdüğünü (%44,4→%33,3) göstermektedir. Gizli gereksinim artışının tamamı "
        "Katman 4 tetikleyicilerinden gelmektedir. Önceki ff7c sürümüne kıyasla B paketinin gerçek "
        "kazancı varsayılan verified_fast kolunda tekrar eden story sayısını 5'ten 1'e (%93,5→%98,8) "
        "indirmesi ve eski kural sızıntısını sıfırlamasıdır; ancak süre yaklaşık %37 artmış (+19 sn) "
        "ve insan rolleri arasındaki rol kayması düşmek yerine artmıştır (ff7c→ae36: fast 6→8, deep "
        "4→6; baseline'lar 0–1). Bunun üç kök nedeni tespit edilmiştir: (1) aktör→görev haritası "
        "Katman 3 kapsama ek çağrısına verilmemiştir (14 rol kaymasının en az 8'i bu eklerdedir), "
        "(2) 4B hakem 12 koşuda yalnızca 2 aktör düzeltebilmiştir ve (3) hakem sonrası tekrar "
        "temizliği çalışmadığından H04 deep'te yeni bir tekrar oluşmuştur. Held-out setini 4. kez "
        "kullanmamak adına bu iki düzeltme gelecek çalışma olarak bırakılmıştır. Kanıt doğrulaması "
        "verified_fast'te 80/80, verified_deep'te 74/74 story'de müşteri sözüyle eşleşmiştir."
    )

    add_chart(
        doc,
        "05_heldout_ablasyon_genel.png",
        "Şekil 4. Mühürlü held-out setinde (H01–H06) 2×2 faktöriyel ablasyon: kapsama (%95 Wilson GA), gizli hassasiyet ve hata kıyası.",
    )
    add_chart(
        doc,
        "06_heldout_sektor_bazli.png",
        "Şekil 5. 6 farklı görünmeyen sektörde (H01–H06) açık ve gizli gereksinim yakalama oranları.",
    )

    p_lim = doc.add_paragraph()
    set_paragraph_lead_bold(
        p_lim,
        "Kör İnsan Doğrulaması (Cohen's Kappa) ve Metodolojik Sınırlılıklar: ",
        "Yukarıdaki final ae36e95 (SHA-256: 83e39cc23eb6...) çıktıları yalnızca LLM tarafından "
        "puanlanmıştır ve H01–H06 held-out seti üçüncü kez (eb74/a82e → ff7c → ae36e95) kullanılmıştır. "
        "Önceki dondurulmuş sürümlerin (eb74/a82e/ff7c) çıktılarında 3 farklı sektör (H01, H03, H05) için "
        "kol adları, kanıt satırları ve tetikleyici etiketleri tamamen gizlenmiş R01–R06 raporları "
        "üzerinde kör yazar puanlaması yapılmıştır (N=56: 36/36 gizli gereksinim ve R01 20/20 açık). "
        "LLM ile uyum genel düzeyde p_o=0,946, Cohen's kappa=0,846 (neredeyse tam uyum), açık maddelerde "
        "kappa=1,000 (19/20), gizli maddelerde ise p_o=0,917, kappa=0,810 (önemli uyum) olarak "
        "ölçülmüştür. verified_deep kolunda insan ve LLM 18/18 birebir uyuşmuş (%83,3 [60,8–94,2]), "
        "3 uyuşmazlığın tamamı baseline_nothink lehine gerçekleşmiştir (bu 3 sektörde kör insan puanı: "
        "%61,1 [38,6–79,7] → %83,3 [60,8–94,2], +22,2 puan; kesin McNemar N=18, p=0,2188). İkinci bir "
        "bağımsız puanlayıcı için 36 satırlık gizli gereksinim formu (heldout_human_blind_rater2_36.csv), "
        "6 sektör transkript referansı (heldout_blind_transcripts.md) ve teslim edilen ae36e95 "
        "verified_fast çıktısının 80 story'si için ayrı aktör formu (heldout_ae36_fast_actors_80_sheet.csv) "
        "hazırlanmıştır. Held-out'taki 36 gizli maddenin 35'i 9 risk tetikleyicisi taksonomisi içinde "
        "kaldığından (tek taksonomi dışı madde H05-G06 yakalanmamıştır), gizli gereksinim başarısı aynı "
        "9 sınıflı taksonomi içinde yeni sektörlere aktarımı temsil etmektedir. Özet Teyit ekranındaki "
        "sıfır-LLM kelime/kök teyit rozetleri olumsuz ifadeleri ('sekreter yok' gibi) ayırt edemediğinden "
        "kesin doğrulama değil yardımcı uyarı olarak konumlandırılmıştır. Rapor motoru hash'i "
        "(83e39cc23eb6...) değiştirilmeden yalnızca canlı sohbet ve arayüz katmanında (interviewer.py, "
        "server.py) aktör normalizasyonu, tekrar-soru engeli ve kök-duyarlı rozet düzeltmesi yapılmıştır.",
    )

    # 6. Yeni Bolum 3: Uygulama Mimarisi ve Kullanici Deneyimi
    doc.add_heading("Uygulama Mimarisi ve Kullanıcı Deneyimi", level=2)
    app_bullets = [
        ("Canlı Sohbet, KV Önbellek ve Delta Çıkarım: ",
         "FastAPI + SSE akışı, 127.0.0.1 üzerinden sıfır-token ön yükleme ve sabit sistem prompt'u ile "
         "Ollama KV önbelleğinin korunması sayesinde sıcak tur ilk kelime süresi (TTFT) 0,25 sn seviyesine "
         "indirilmiştir. Kontrol listesi her turda baştan yazılmak yerine delta (ekle/çıkar) biçiminde "
         "güncellenerek çıkarım süresi ~3,6–3,8 sn bandında sabit tutulmuştur."),
        ("Özet Teyit, Anında Kanıt Rozeti ve 0. Saniye Arka Plan Raporu: ",
         "Görüşme tamamlandığında müşteri 6 kategorilik özet teyit ekranına alınır; müşteri sözünde "
         "doğrudan eşleşmeyen maddeler 5 ms altında sıfır-LLM denetimiyle 'Teyit' rozeti alarak insan "
         "onayına sunulur. Aynı anda arka planda 'Hızlı Doğrulamalı' rapor (verified_fast, 15 turluk "
         "demoda 65,1 sn) başlar; kullanıcı liste düzenlerse rapor güncelliği otomatik izlenir."),
        ("Çoklu Mod, Dışa Aktarım ve Test Doğrulaması: ",
         "Arayüzde Hızlı Doğrulamalı (~65–80 sn, varsayılan), Derin Doğrulamalı (~80–110 sn) ve Hızlı "
         "Taslak (~26–35 sn) modları, tek tıkla 15 turluk demo yükleyici, SQLite kalıcılığı ve "
         "Markdown/JSON/PDF dışa aktarımı yer alır. Çekirdek ve depo katmanı 18 çevrimdışı birim "
         "testiyle, tüm sistem ise canlı FastAPI + Ollama uçtan uca entegrasyon testiyle doğrulanmıştır."),
    ]
    for lead, body in app_bullets:
        pb = doc.add_paragraph()
        pb.paragraph_format.space_before = Pt(2)
        pb.paragraph_format.space_after = Pt(4)
        set_paragraph_lead_bold(pb, "• " + lead, body)

    # 7. Temiz sag-hizali imza (bilgiler calistirirken verilir, koda yazilmaz)
    if yazar:
        p_sig1 = doc.add_paragraph()
        p_sig1.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        p_sig1.paragraph_format.space_before = Pt(14)
        p_sig1.paragraph_format.space_after = Pt(0)
        r_name = p_sig1.add_run(yazar)
        r_name.bold = True
    if numara:
        p_sig2 = doc.add_paragraph()
        p_sig2.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        p_sig2.paragraph_format.space_before = Pt(0)
        p_sig2.add_run(numara)
    if not (yazar or numara):
        print("Uyari: --yazar/--numara verilmedi; belge imzasiz kaydedilecek.")

    doc.save(str(DOCX_PATH))
    print(f"Guncellendi: {DOCX_PATH}")


if __name__ == "__main__":
    main()
