# Yazılım Gereksinim Toplama ve Analiz Chatbot'u (%100 Lokal, Türkçe)

**Mimari:** Tek Yerel LLM (`gemma4:e4b-it-qat`, Ollama) + 6 Kategorili Kontrol Listesi + 4 Katmanlı Nöro-Sembolik Doğrulama Boru Hattı + FastAPI/SSE Web Arayüzü

Müşterilerle doğal, jargonsuz Türkçe ile yazılım gereksinim görüşmesi yürüten; görüşme boyunca 6 kategorili kontrol listesini canlı güncelleyen ve görüşme sonunda müşteri kanıtlı **User Story** listesi ile **gizli (örtük) gereksinimleri** üreten tamamen yerel bir web uygulamasıdır. Ticari sır niteliğindeki müşteri verileri hiçbir bulut API'sine gönderilmez; sistem 8 GB VRAM'li tek bir dizüstü bilgisayarda (test donanımı: NVIDIA RTX 4060 Laptop GPU, 16 GB RAM) çalışır.

---

## Temel Özellikler

1. **Canlı Türkçe Analist & Token Akışı (SSE):**
   - Müşterinin dağınık, yazım hatalı veya sonradan fikir değiştirdiği konuşma Türkçesini anlar; saygılı "siz" hitabını ve jargonsuz dili korur.
   - Yanıtlar ilk kelimeden itibaren token token akar (sabit sistem prompt'u + KV önbellek ile ısınmış ilk kelime süresi **~0,25 sn**), ardından sağ paneldeki 6 kategorili kontrol listesi yalnızca yeni/değişen maddeleri içeren delta çıkarımla (`{"ekle", "cikar"}`, ~3,6–3,8 sn) arka planda güncellenir.
2. **6 Kategorili Canlı Kontrol Listesi ve Anında Kanıt Rozeti:**
   - *Aktörler, İş Akışları, Veriler, İş Kuralları, Entegrasyonlar, Fonksiyonel Olmayan Koşullar* analist/müşteri tarafından canlı izlenir ve istenirse elle düzenlenebilir.
   - Her kontrol listesi maddesi `<5 ms` içinde (sıfır LLM çağrısıyla) müşteri sözlerine karşı kontrol edilir; doğrudan müşteri sözünde geçmeyen maddeler Özet Teyit ve canlı panelde **`⚠ Teyit`** rozetiyle insan onayına sunulur.
   - Deterministik filtre, "sistem/yazılım" gibi insan dışı aktörleri ve müşterinin şikâyet ettiği eski manuel araçları (kâğıt defter, klasör, tahta pano, şikâyet edilen WhatsApp/Excel) yalnızca entegrasyon listesinden ayıklar; sahibi belirsiz kritik rapor/iş akışları için diyalog sırasında netleştirici soru yönlendirilir.
3. **4 Katmanlı Nöro-Sembolik Rapor Doğrulama Boru Hattı + Aktör/Sadakat Denetimi:**
   - **Katman 1 — Dinamik JSON Şeması & Totoloji Onarımı:** `aktor` alanı yalnızca oturumdaki gerçek rollerle (`enum`) kısıtlanır (`"Bir Sistem olarak"` üretimi yapısal olarak engellenir); amaç-özellik tekrarı tespit edilen maddeler otomatik yeniden yazılır.
   - **Katman 2 — Müşteri Kanıtı Doğrulama (Grounding):** Her User Story'nin `kanit` alıntısı yalnızca müşteri turlarında (bot sözleri hariç) bulanık eşleşmeyle doğrulanır (`min_score=0,50`); eşleşmeyen maddeler `"Teyit Gerekli"` uyarısıyla işaretlenir.
   - **Katman 3 — Kontrol Listesi Kapsama Döngüsü & Sayısal Mükerrer Temizliği:** İlk raporda atlanan kritik entegrasyon/kural maddeleri kod tarafından saptanıp hedefli ek çağrılarla (en fazla 2 çağrı) rapora eklenir; yazılı Türkçe sayılar (`üç → 3`, `yüzde 10 → %10`) normalize edilerek mükerrer story'ler ayıklanır.
   - **Katman 3.5 — Aktör Sınıflandırıcı ve Anlamsal Sadakat Hakemi:** Müşteri sözlerinden çıkarılan aktör→görev haritası ve alıcı bildirim yönü düzeltmesi (`göndermek → almak`) yanında tek kısa `think=False` sınıflandırma çağrısıyla aktör tutarlılığı ve story–alıntı anlamsal sadakati denetlenir.
   - **Katman 4 — Deterministik Gizli Gereksinim Tetikleyicileri:** TC No/sağlık/çocuk verisi → KVKK, rol kısıtı → denetim kaydı, saha/internet kesintisi → çevrimdışı senkronizasyon, fatura → yasal saklama, dış ödeme → PCI-DSS gibi 9 risk kuralı alan-bağımsız yönergelerle koddan tetiklenir.
4. **Müşteriye Sade Dilli Sistem Özeti + Arka Plan Raporu (Özet Teyit):**
   - Görüşme bitince müşteri, kontrol listesindeki maddelerin jargonsuz cümlelere çevrildiği "Anlattıklarınıza göre hazırlayacağımız sistem" özetini satır satır akarak görür (gerçek modelle ilk cümle ~0,4–1,2 sn, tüm özet ~3–5 sn).
   - Model serbest metin yazmaz: her cümle `[madde numaraları]` ile kaynak maddeye bağlanır. Listede olmayan bir sayı/kanal içeren, bir sayıyı veya bilgi adını düşüren ya da daha önce anlatılmış bir maddeye dönen cümleler kodla elenir ve ilgili madde kendi metniyle gösterilir; modelin atladığı her madde de eklenir.
   - Özet tek bir bütün olarak sunulur ve en sonda "Her şeyi doğru anlamış mıyız?" diye teyit istenir. Müşteri ayrıntılı listede düzeltme yaparsa özet "Özeti Güncelle" ile yenilenir.
   - Model aynı anda tek iş yaptığı için önce özet üretilir; teknik rapor özet biter bitmez arka planda başlar ve müşteri özeti okuyup onaylarken hazırlanır. Müşteri isterse "Onayla ve Görüşmeyi Tamamla" ile beklemeden çıkabilir.
   - Bu ekran held-out değerlendirmesinden sonra eklenmiştir; mühürlü rapor motorunu (`app/core/report_pipeline.py`) değiştirmez ve held-out sonuçlarının parçası değildir.
5. **Tek Tıkla Demo & Dışa Aktarım:**
   - 15 turluk gürültülü oto servis demosu tek tıkla yüklenebilir; nihai raporlar **Markdown (`.md`)**, **JSON (`.json`)** veya tarayıcı üzerinden **PDF** olarak dışa aktarılabilir.

---

## Sistem Mimarisi

```text
Müşteri / Analist (Tarayıcı UI — Canlı Görüşme | Özet Teyit | Teknik Rapor)
       │  HTTP / SSE (127.0.0.1:8000)
       ▼
FastAPI Sunucusu (app/web/server.py) ────► SQLite Oturum Deposu (data/sessions.db)
       │
       ├──► InterviewEngine (app/core/interviewer.py)
       │      ├─ SSE Token Akışı (Sabit KV-Cache Prompt, TTFT ~0,25 sn, num_ctx=8192)
       │      └─ Delta Kontrol Listesi ({"ekle","cikar"}) + Sanitizer + ⚠ Teyit Denetimi
       │
       └──► ReportPipeline (app/core/report_pipeline.py) [Arka Plan Thread]
              ├─ Katman 1: Dinamik Aktör Enum + Totoloji Onarımı
              ├─ Katman 2: Müşteri-Turu Bulanık Kanıt Doğrulama (min_score=0,50)
              ├─ Katman 3: Kapsama Döngüsü (≤2 ek çağrı) + Sayısal Mükerrer Temizliği
              ├─ Katman 3.5: Aktör Sınıflandırıcı & Anlamsal Sadakat Hakemi (think=False)
              └─ Katman 4: 9 Deterministik Gizli Gereksinim Tetikleyicisi
                     │  HTTP (127.0.0.1:11434, keep_alive=30m)
                     ▼
              Yerel Ollama Sunucusu — gemma4:e4b-it-qat (~5,1 GB VRAM, %100 GPU)
```

---

## Kurulum ve Çalıştırma

### Gereksinimler
- Windows 10/11 (veya Linux/macOS), önerilen 8 GB+ NVIDIA GPU
- Python 3.11+ (test edilen: Python 3.14.2)
- [Ollama](https://ollama.com/) kurulu ve `gemma4:e4b-it-qat` indirilmiş:
  ```powershell
  ollama pull gemma4:e4b-it-qat
  ```
- Önerilen Ollama ortam değişkenleri (8 GB VRAM için):
  ```powershell
  OLLAMA_MAX_LOADED_MODELS=1
  OLLAMA_FLASH_ATTENTION=1
  OLLAMA_KV_CACHE_TYPE=q8_0
  ```

### Python Bağımlılıkları
```powershell
python -m pip install -r requirements.txt
```

### Uygulamayı Başlatma
- **Tek tıkla (Windows):** Kök dizindeki `start.bat` dosyasına çift tıklayın (Ollama'yı otomatik kontrol eder, web sunucusunu başlatır ve `http://127.0.0.1:8000` adresini açar).
- **Komut satırından:**
  ```powershell
  python run_app.py --host 127.0.0.1 --port 8000
  ```

---

## Rapor Modları ve Ölçülen Süreler (RTX 4060, 8 GB VRAM)

| Mod | Açıklama | Tipik Süre (15 turluk görüşme) |
|---|---|---|
| **Hızlı Doğrulamalı (`verified_fast`, varsayılan)** | `think=False` + 4 doğrulama katmanı + aktör/sadakat denetimi | **~65–80 sn** (held-out ort. 70,1 sn; demoda 65,1 sn; Teyit ekranında arkada akar) |
| **Derin Doğrulamalı (`verified_deep`)** | `think=True` + 4 doğrulama katmanı + aktör/sadakat denetimi | **~80–110 sn** (held-out ort. 105,4 sn; retry hariç ort. ~87 sn) |
| **Hızlı Taslak (`quick`)** | Tek geçişli doğrulamasız temel rapor | **~26–35 sn** |

---

## Deneysel Bulgular Özeti

6 yerel aday model (`gemma4:e4b-it-qat`, `gemma4:12b-it-qat`, `qwen3.5:9b`, `qwen3.5:4b`, `nemotron-3.5-bolt:e4b`, `Turkish-Gemma-9b-T1`) üzerinde 6 aşamalı kıyaslama yürütülmüştür. Ayrıntılı istatistikler [model_test/results/RAPOR.md](model_test/results/RAPOR.md) dosyasındadır.

### Mühürlü Held-Out 2×2 Faktöriyel Ablasyon Sonuçları (Test 6 — Final Rapor Motoru `ae36e95` / `83e39cc23eb6`, 6 Sektör `H01–H06`, `N=125` Açık + `36` Gizli)

| Kol (`gemma4:e4b-it-qat`) | Açık Recall (%95 Wilson GA) | Gizli Recall (9-Sınıf, %95 GA) | Gizli Altın Hassasiyeti | Story Tekrarsız | `"Bir Sistem olarak"` | **Rol Kayması** | Totoloji / Eski / Çarpıtma | Ort. Süre |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **`baseline_nothink`** (`think=F`, 4K=YOK) | %83,2 `[75,7–88,7]` | %44,4 `[29,5–60,4]` | %44,4 (16/36) | %100,0 (60) | 5 | **1** (%1,7) | `11` / `1` / `3` | 29,7 sn |
| **`baseline_think`** (`think=T`, 4K=YOK) | %89,6 `[83,0–93,8]` | %33,3 `[20,2–49,7]` | %33,3 (12/36) | %98,3 (60) | 9 | **0** (%0,0) | `1` / `0` / `1` | 48,1 sn |
| **`verified_fast`** (`think=F`, 4K+B, varsayılan) | %93,6 `[87,9–96,7]` | **%83,3** `[68,1–92,1]` | **%71,4** (30/42) | **%98,8** (80; 1 tekrar) | **0** | **8** (%10,0) | **`0`** / **`0`** / `1` | **70,1 sn** |
| **`verified_deep`** (`think=T`, 4K+B) | **%95,2** `[89,9–97,8]` | **%83,3** `[68,1–92,1]` | **%71,4** (30/42) | %97,3 (74; 2 tekrar) | **0** | **6** (%8,1) | `1` / **`0`** / `1` | 105,4 sn |

- **B Paketi Ödünleşimi (`ff7c → ae36e95`):** Sayısal mükerrer temizliği `verified_fast` tekrarlarını **5 → 1**'e (%93,5 → %98,8) indirip eski kural sızıntısını sıfırlamıştır; ancak ek aktör/sadakat denetimi süreyi **+%37 (+19 sn)** artırmış, recall sabit kalmış ve insan rolleri arasındaki **rol kayması** düşmek yerine artmıştır (`6→8` fast, `4→6` deep; baseline: `0–1`). Kök nedenler (`actor_hints`'in kapsama çağrısına verilmemesi, 4B hakemin yalnızca 2 aktör düzeltebilmesi, hakem sonrası tekrar temizliğinin çalışmaması) held-out setini 4. kez kullanmamak adına gelecek çalışma olarak belgelenmiştir.
- **Mimari Özellik (Kanıt Alıntı Doğrulaması):** `kanit` alanı `verified_fast`'te 80/80, `verified_deep`'te 74/74 story'de müşteri turlarıyla eşleşmiştir (`min_score=0,50`).
- **Metodolojik Şeffaflık & Kör Puanlama:** `ae36e95` çıktıları **yalnızca LLM tarafından puanlanmıştır** ve held-out seti toplam **3 kez** kullanılmıştır (`eb74/a82e` → `ff7c` → `ae36e95`). 56 maddelik kör yazar puanlaması ($p_o = 0,946$, **$\kappa = 0,846$**; gizli $\kappa = 0,810$; kesin McNemar $N=18$, $p=0,2188$) önceki sürümlerin (`eb74/a82e/ff7c`) çıktıları üzerinde yapılmıştır. 2. bağımsız puanlayıcı için gizli maddeler (`heldout_human_blind_rater2_36.csv`, 36 satır), 6 sektör transkripti (`heldout_blind_transcripts.md`) ve `ae36e95 verified_fast` 80-story aktör doğrulaması (`heldout_ae36_fast_actors_80_sheet.csv`) hazırdır (`python model_test/score_human_blind.py`). Not: A1 teyit rozeti sıfır-LLM kelime/kök eşleştirmesi olduğundan `"sekreter yok"` gibi olumsuz bağlamları ayırt edemez.
- **Canlı Demo Önerisi:** Kuru temizleme senaryosu canlı testte 8/8 doğru aktör, 0 tekrar ve doğru bildirim yönüyle en temiz akışı vermektedir.

---

## Kullanılan Veri Seti ve Atıf

Model seçimindeki Türkçe bilgi testi (Test 2) için **Turkish MMLU** veri setinden 500 soruluk bir örnek kullanılmıştır:

> Bayram, M. Ali (2024). *Turkish MMLU: Yapay Zeka ve Akademik Uygulamalar İçin En Kapsamlı ve Özgün Türkçe Veri Seti* (v1.2) [Veri seti]. Zenodo. https://doi.org/10.5281/zenodo.13378019 · Hugging Face: [`alibayram/turkish_mmlu`](https://huggingface.co/datasets/alibayram/turkish_mmlu)

- Veri seti **CC BY-NC-ND 4.0** lisanslıdır (veri seti kartının metninde CC BY-NC 4.0 olarak geçer) ve **ticari amaçla kullanılamaz**.
- Bu depodaki `model_test/data/mmlu_test.parquet` dosyası ile `model_test/raw/test2_mmlu_*.jsonl` kayıtlarındaki soru metinleri bu veri setine aittir. Yalnızca ticari olmayan akademik değerlendirmenin yeniden üretilebilmesi için değiştirilmeden paylaşılmıştır; hak sahibinin talebi hâlinde kaldırılır. Veri setinin kendisi bu deponun herhangi bir lisansı kapsamında değildir.
- Veri setini kaynağından indirmek için Hugging Face'te erişim koşullarını kabul edip `HF_TOKEN` ortam değişkenini tanımlamak yeterlidir; `model_test/test2_mmlu.py` dosya yoksa veri setini indirir.

```bibtex
@dataset{bayram_2024_13378019,
  author    = {Bayram, M. Ali},
  title     = {{Turkish MMLU: Yapay Zeka ve Akademik Uygulamalar İçin En Kapsamlı ve Özgün Türkçe Veri Seti}},
  month     = aug,
  year      = 2024,
  publisher = {Zenodo},
  version   = {v1.2},
  doi       = {10.5281/zenodo.13378019},
  url       = {https://doi.org/10.5281/zenodo.13378019}
}
```

---

## Proje Dizin Yapısı

```text
.
├── app/
│   ├── core/
│   │   ├── models.py            # Veri modelleri, 6 kategori şeması ve sabitler
│   │   ├── ollama_client.py     # Lokal HTTP (127.0.0.1:11434) senkron + streaming istemci
│   │   ├── text_utils.py        # Türkçe normalizasyon, bulanık kanıt doğrulama, totoloji tespiti
│   │   ├── interviewer.py       # 6 kategorili canlı görüşme orkestratörü
│   │   ├── customer_summary.py  # Müşteriye sade dilli sistem özeti (maddelere bağlı, kodla denetlenen)
│   │   └── report_pipeline.py   # 4 katmanlı nöro-sembolik rapor doğrulama motoru
│   └── web/
│       ├── server.py            # FastAPI REST + SSE akışı + arka plan rapor thread'i
│       ├── storage.py           # SQLite oturum ve rapor deposu (data/sessions.db)
│       └── static/              # index.html, styles.css, app.js (Türkçe web arayüzü)
├── tests/
│   ├── test_core_unit.py        # Çekirdek motor birim testleri (offline)
│   ├── test_web_storage.py      # SQLite depo yaşam döngüsü testleri (offline)
│   ├── test_customer_summary.py # Müşteri özeti denetimleri ve SSE uç noktası testleri (offline)
│   └── e2e_live_probe.py        # Canlı FastAPI + Ollama + SSE + arka plan rapor E2E testi
├── model_test/
│   ├── testset/                 # Geliştirme (dev) test setleri ve Türkçe stres seti
│   ├── testset_heldout/         # SHA-256 mühürlü 6 sektörlük held-out seti (H01–H06)
│   ├── results/                 # Tüm ham CSV'ler ve RAPOR.md
│   │   └── charts/              # 300 DPI tez ve sunum grafikleri (01–06 PNG)
│   ├── generate_charts.py       # CSV'lerden tüm grafikleri yeniden üreten betik
│   └── score_human_blind.py     # İnsan kör değerlendirme CSV puanlayıcısı
├── run_app.py                   # Web sunucusu giriş noktası
├── start.bat                    # Windows tek tıkla başlatıcı
└── requirements.txt             # Python bağımlılıkları
```

---

## Testleri ve Grafikleri Yeniden Çalıştırma

```powershell
# 1. Çevrimdışı birim testleri (31 test, ~0.6 sn, Ollama gerektirmez)
python -m unittest discover -s tests -v

# 2. Canlı uçtan uca web + Ollama entegrasyon testi (Ollama çalışıyor olmalı)
python tests\e2e_live_probe.py

# 3. Mühürlü held-out test setinin SHA-256 bütünlük doğrulaması
python model_test\validate_heldout.py --verify-seal

# 4. Tüm 300 DPI tez/sunum grafiklerini CSV'lerden yeniden üretme
python model_test\generate_charts.py

# 5. İnsan kör değerlendirme CSV'leri doldurulunca puanlama
python model_test\score_human_blind.py
```
