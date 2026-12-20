# Gereksinim Görüşmesi Botu — Lokal LLM Karşılaştırma Raporu

## 1. Ortam Bilgisi ve Test Ayarları

Tüm ölçümler tamamen lokal ortamda, bulut LLM API'si kullanılmadan gerçekleştirilmiştir. Ham çıktılar (`raw/*.jsonl`) ve ortam dökümü (`results/env.json`) tekrarlanabilirlik için saklanmıştır.

- **İşletim Sistemi / Python:** Windows 11 (`Windows-11-10.0.26200-SP0`), Python `3.14.2`
- **Donanım:** NVIDIA GeForce RTX 4060 Laptop GPU (**8188 MiB VRAM**), **15,74 GB RAM**
- **Ollama Sürümü:** `0.40.16`
- **Ollama Ortam Değişkenleri:** `OLLAMA_MAX_LOADED_MODELS=1`, `OLLAMA_FLASH_ATTENTION=1`, `OLLAMA_KV_CACHE_TYPE=q8_0`
- **Sabit Deney Parametreleri:** `seed=42`, `temperature=0.0`, görüşme görevlerinde `"think": false`, user story görevinde `qwen3.5:9b`, `qwen3.5:4b` ve `nemotron-3.5-bolt:e4b` için ek `"think": true` ablasyonları.

| Anahtar | Ollama Etiketi | Parametre / Niceleme | Disk Boyutu | Digest (ilk 12) |
|---|---|---|---:|---|
| `gemma4_e4b` | `gemma4:e4b-it-qat` | 7.5B / Q4_0 (E4B QAT) | 6,15 GB | `ee6656371218` |
| `qwen35_9b` | `qwen3.5:9b` | 9.0B / Q4_K_M | 6,55 GB | `56671c2ab938` |
| `gemma4_12b` | `gemma4:12b-it-qat` | 11.9B / Q4_0 (12B QAT) | 7,15 GB | `38044be4f923` |
| `nemotron_e4b` *(Ek 2026)* | `nemotron-3.5-bolt:e4b-q4_K_M` | Gemma 4 E4B (PLE) + NVIDIA post-training / Q4_K_M | 7,90 GB | `69f2be39b309` |
| `qwen35_4b` *(Ek 2026)* | `qwen3.5:4b-q4_K_M` | 4.2B / Q4_K_M | 3,30 GB | `d8b0f5e9760c` |
| `turkish_gemma9b` *(Ek yerli)* | `hf.co/ytu-ce-cosmos/Turkish-Gemma-9b-T1-GGUF:IQ4_NL` | 9.2B (Gemma-2 tabanlı) / IQ4_NL | 5,48 GB | `4f14a81cbef5` |

---

## 2. Test Sonuçları Özet Tabloları

### Test 1: Bellek, Hız ve Model Değiştirme

Kaynak CSV'ler: `results/test1_speed.csv`, `results/test1_swap.csv`, `results/test_new_speed.csv`. Üretim hızı (`gen_tps`) ve prompt hızı (`prompt_tps`) ısınmış 2. ve 3. koşuların (`run=1` ve `run=2`) ortalamasıdır; `Soğuk Yükleme` ilk çalıştırmadaki (`run=0`) `load_duration` değeridir.

| Model | `num_ctx` | Ollama `/api/ps` VRAM | GPU % | 8 GB'a Sığıyor mu? | Soğuk Yükleme | Isınmış Üretim (tok/s) | Isınmış Prompt (tok/s) |
|---|---:|---:|---:|---|---:|---:|---:|
| `gemma4_e4b` | 8192 | 3,10 GB *(gerçek `nvidia-smi`: ~5,1 GB)* | %100,0 | Evet | 15,6 sn | 57,7 | 442,9 |
| `gemma4_e4b` | 16384 | 3,15 GB | %100,0 | Evet | 4,9 sn | 63,6 | 451,5 |
| `qwen35_9b` | 8192 | 5,62 GB | %100,0 | Evet | 6,2 sn | 40,9 | 502,2 |
| `qwen35_9b` | 16384 | 5,54 GB (6,49 GB top.) | %85,5 | Kısmen (CPU taşması) | 5,1 sn | 28,2 | 523,3 |
| `gemma4_12b` | 8192 | 6,11 GB (8,32 GB top.) | %73,4 | Hayır (CPU taşması) | 9,5 sn | 13,0 | 231,0 |
| `gemma4_12b` | 16384 | 5,99 GB (8,34 GB top.) | %71,8 | Hayır (CPU taşması) | 12,5 sn | 12,3 | 202,1 |
| `nemotron_e4b` *(Ek)* | 8192 | 1,05 GB *(gerçek `nvidia-smi`: ~7,2 GB)* | %100,0 | Evet | **51,2 sn** *(ilk çağrı 117,1 sn)* | 91,4 | 129,8 *(koşu 1: 10,7; koşu 2: 248,9)* |
| `qwen35_4b` *(Ek)* | 8192 | 3,25 GB | %100,0 | Evet | 5,4 sn | 65,1 | 340,9 *(398,3 / 283,4)* |
| `turkish_gemma9b` *(Ek)* | 8192 | 5,54 GB (6,85 GB top.) | %80,9 | Kısmen (CPU taşması) | 6,7 sn | 23,4 | 307,6 *(282,2 / 332,9)* |

*Bellek Notu:* Ollama `/api/ps` uç noktası E4B (Per-Layer Embedding) mimarili modellerde GPU belleğini düşük raporlamaktadır (`gemma4_e4b`: 3,10 GB, `nemotron_e4b`: 1,05 GB). Test 5'te `nvidia-smi` ile yapılan doğrudan ölçümde gerçek GPU VRAM kullanımı `gemma4_e4b` için **5,03–5,25 GB**, `nemotron_e4b` için **7,18–7,20 GB** olarak gözlenmiştir. Bu nedenle iki E4B modelin 8 GB VRAM üzerinde eşzamanlı olarak yüklü tutulması (`OLLAMA_MAX_LOADED_MODELS=2`) donanım sınırını (~12,3 GB) aşmaktadır.

**Model Değiştirme (Swap) Süresi — İlk Adaylar (`results/test1_swap.csv`):**

| Geçiş | `num_ctx` | Toplam Geçiş Süresi | Yükleme (`load_s`) | Hedef GPU % |
|---|---:|---:|---:|---:|
| `gemma4_e4b` → `qwen35_9b` | 8192 | 12,4 sn | 8,8 sn | %100,0 |
| `gemma4_e4b` → `qwen35_9b` | 16384 | 12,7 sn | 9,1 sn | %85,5 |
| `gemma4_12b` → `qwen35_9b` | 8192 | 11,8 sn | 8,3 sn | %100,0 |
| `gemma4_12b` → `qwen35_9b` | 16384 | 12,9 sn | 9,2 sn | %85,5 |

*(Doğrudan `gemma4_e4b` ↔ `nemotron_e4b` geçişi aşağıda Test 5 bölümünde ayrıca ölçülmüştür.)*

---

### Test 2: Türkçe MMLU (`alibayram/turkish_mmlu`)

Kaynak dosyalar: `results/mmlu_sample_ids.json`, `results/test2_mmlu_summary.csv`, `results/test2_mmlu_by_bolum.csv`, `results/test2_mmlu_ci.csv`, `results/test2_mmlu_mcnemar.csv`, `results/test2_mmlu_think_paired100.csv`. Veri setindeki 40.966 sorunun tamamı 5 şıklı (A–E, rastgele tahmin = %20,0) ve 0-tabanlıdır; 55 `bolum` üzerinden `seed=42` ile katmanlı **500 soruluk** örneklem çekilmiştir (`temperature=0.0`).

#### Ana 500 Soruluk Karşılaştırma (Thinking Kapalı)

| Model | n | Doğru | Genel Doğruluk | %95 Wilson GA | Ayrıştırılamayan | Toplam Süre | Ort. Süre/Soru |
|---|---:|---:|---:|---|---:|---:|---:|
| `gemma4_12b` | 500 | 325 | **%65,0** | [%60,7, %69,1] (±4,2) | 1 (%0,2) | 1388,0 sn (23,1 dk) | 2,78 sn |
| `qwen35_9b` | 500 | 300 | **%60,0** | [%55,7, %64,2] (±4,3) | 0 (%0,0) | 1304,0 sn (21,7 dk) | 2,61 sn |
| `gemma4_e4b` | 500 | 287 | **%57,4** | [%53,0, %61,7] (±4,3) | 0 (%0,0) | 1201,8 sn (20,0 dk) | 2,40 sn |
| `nemotron_e4b` *(Ek)* | 500 | 276 | **%55,2** | [%50,8, %59,5] (±4,3) | 0 (%0,0) | 1213,3 sn (20,2 dk) | 2,43 sn |

*Not:* `gemma4_12b`'deki tek ayrıştırılamayan yanıt (`test-20812`, KPSS Denemeleri) biçim hatası değil, veri setinde okuma parçası eksik olan soruya modelin bağlam verilmediği gerekçesiyle tahminde bulunmayı reddetmesidir.

#### Eşleştirilmiş McNemar İstatistiksel Anlamlılık Testleri (`results/test2_mmlu_mcnemar.csv`)

500 soruluk örneklemde her modelin %95 güven aralığı yaklaşık ±4,2–4,3 puan genişliğindedir. İkili farkların istatistiksel anlamlılığı aynı sorular üzerinde iki yönlü kesin (exact) McNemar testi ile incelenmiştir:

| Karşılaştırma (Model A vs Model B) | Kapsam | Fark (A − B) | Sadece A Doğru | Sadece B Doğru | Kesin p-değeri | α = 0,05 Düzeyi |
|---|---|---:|---:|---:|---:|---|
| `gemma4_12b` vs `nemotron_e4b` | 500 soru | +9,8 puan | 83 | 34 | `0,000007` | Anlamlı |
| `gemma4_12b` vs `gemma4_e4b` | 500 soru | +7,6 puan | 78 | 40 | `0,000598` | Anlamlı |
| `gemma4_12b` vs `qwen35_9b` | 500 soru | +5,0 puan | 74 | 49 | `0,030047` | Anlamlı |
| `qwen35_9b` vs `nemotron_e4b` | 500 soru | +4,8 puan | 77 | 53 | `0,043255` | Sınırda anlamlı *(düzeltmesiz)* |
| `qwen35_9b` vs `gemma4_e4b` | 500 soru | +2,6 puan | 62 | 49 | `0,254605` | Anlamlı değil |
| `gemma4_e4b` vs `nemotron_e4b` | 500 soru | +2,2 puan | 33 | 22 | `0,177001` | Anlamlı değil |

Bu sonuçlara göre `gemma4_12b`, tüm küçük modellerden istatistiksel olarak anlamlı biçimde daha yüksek Türkçe MMLU doğruluğuna ulaşmıştır. Buna karşılık `qwen35_9b` (%60,0), `gemma4_e4b` (%57,4) ve `nemotron_e4b` (%55,2) arasındaki 2,2–2,6 puanlık komşu farklar istatistiksel olarak anlamlı değildir.

#### En Büyük Konu Alanları (`bolum`) Bazında Doğruluk (55 bölümün tamamı `test2_mmlu_by_bolum.csv` içinde)

| Konu Alanı (`bolum`) | n | `gemma4_e4b` | `nemotron_e4b` | `qwen35_9b` | `gemma4_12b` |
|---|---:|---:|---:|---:|---:|
| Kim 500 Milyar İster (Genel Kültür) | 158 | %58,2 | %50,0 | %56,3 | %64,6 |
| YGS Denemeleri | 51 | %56,9 | %58,8 | %72,5 | %68,6 |
| KPSS Denemeleri | 33 | %39,4 | %42,4 | %48,5 | %60,6 |
| Çocuk Gelişimi | 32 | %56,2 | %68,8 | %65,6 | %78,1 |
| Laborant ve Veteriner Sağlık | 18 | %61,1 | %50,0 | %61,1 | %61,1 |
| TUS | 18 | %61,1 | %55,6 | %72,2 | %61,1 |
| Dış Ticaret | 14 | %64,3 | %64,3 | %42,9 | %50,0 |
| Siyer | 13 | %69,2 | %69,2 | %61,5 | %61,5 |
| Kültürel Miras ve Turizm | 11 | %72,7 | %72,7 | %54,5 | %54,5 |
| Sosyal Hizmetler | 11 | %54,5 | %54,5 | %45,5 | %54,5 |
| Medya ve İletişim | 11 | %36,4 | %45,5 | %18,2 | %27,3 |
| Özel Koruma ve Güvenlik | 9 | %55,6 | %66,7 | %77,8 | %77,8 |
| Sağlık Kurumları İşletmeciliği | 7 | %85,7 | %85,7 | %100,0 | %85,7 |

#### İsteğe Bağlı Ablasyon: İlk 100 Soruda Eşleştirilmiş `qwen35_9b` Thinking Açık vs Kapalı

| Koşu | n | Doğru | Genel Doğruluk (Kesilenler Yanlış) | Ayrıştırılamayan | Toplam Süre | Ort. Süre/Soru |
|---|---:|---:|---:|---:|---:|---:|
| `gemma4_e4b` (think=False) | 100 | 53 | %53,0 | 0 | 252,6 sn | 2,53 sn |
| `gemma4_12b` (think=False) | 100 | 57 | %57,0 | 1 | 286,4 sn | 2,86 sn |
| `qwen35_9b` (think=False) | 100 | 58 | %58,0 | 0 | 264,8 sn | 2,65 sn |
| `qwen35_9b` (think=True) | 100 | 69 | **%69,0** (+11,0 puan) | 18 (%18,0) | 5664,1 sn (94,4 dk) | 56,64 sn |

*Detay ve Seçim Yanlılığı Notu:* `qwen35_9b (think=True)` modundaki 18 ayrıştırılamayan yanıtın tamamı, modelin düşünme aşamasında `num_predict=4096` sınırını doldurup nihai harfi yazamadan durmasından kaynaklanmıştır (`raw == ""`). Kesilen cevaplar yanlış sayıldığında `qwen35_9b (think=True)` vs `qwen35_9b (think=False)` farkı **+11,0 puan**dır (`20` sadece think doğru, `9` sadece nothink doğru; kesin McNemar `p = 0,0614`, α=0,05 düzeyinde sınırda ve istatistiksel olarak anlamlı değildir; `gemma4_12b`'ye karşı +12,0 puan, `p = 0,0428`; `gemma4_e4b`'ye karşı +16,0 puan, `p = 0,0113`). Düşünme sürecini tamamlayabilen 82 soruluk alt kümede doğruluk %84,1 (69/82; aynı 82 soruda `think=False` %64,6) olsa da, 4096 token sınırında kesilen 18 sorunun görece daha zor sorular olma olasılığı yüksek olduğundan bu alt küme oranı seçim yanlılığı içerir ve temel karşılaştırma olarak alınmamalıdır.

---

### Test 3b: Bilgi Çıkarma (15 Müşteri Cevabı, 7 Sektör, 89 Kesin + 15 Belirsiz Altın Öğe)

Kaynak CSV'ler: `results/test3b_extract_summary.csv`, `results/test3b_extract_by_cat.csv`, `results/judgments.csv`.

| Model | Şemalı JSON | Şemasız Ham JSON | Şemasız Markdown Sonrası JSON | Tahmin | Kesin Recall | Tüm Recall | Precision | F1 | Yanlış Kat. | Uydurma | Tekrar | Süre (Şemalı) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `gemma4_12b` | %100 | %0 | %100 | 172 | %98,9 (88/89) | %98,1 | %82,0 | **0,896** | 8 | 11 | 12 | 344,7 sn |
| `nemotron_e4b` *(Ek)* | %100 | %100 | %100 | 132 | %89,9 (80/89) | %84,6 | %82,6 | **0,861** | 5 | 12 | 6 | 52,5 sn |
| `gemma4_e4b` | %100 | %20 | %100 | 139 | %88,8 (79/89) | %88,5 | %82,7 | **0,856** | 6 | 13 | 5 | 129,8 sn |
| `qwen35_9b` | %100 | %100 | %100 | 165 | %94,4 (84/89) | %88,5 | %78,2 | **0,855** | 11 | 13 | 12 | 155,0 sn |

**Kategori Bazında Precision / Recall (Kesin Altın Öğeler Üzerinden):**

| Kategori (Kesin Altın) | `nemotron_e4b` (P / R) | `gemma4_e4b` (P / R) | `qwen35_9b` (P / R) | `gemma4_12b` (P / R) |
|---|---|---|---|---|
| `aktorler` (25) | %83,3 / %96,0 | %86,7 / %92,0 | %80,0 / %96,0 | %82,4 / %100,0 |
| `is_akislari` (22) | %83,3 / %86,4 | %85,3 / %81,8 | %79,3 / %100,0 | %84,3 / %100,0 |
| `veriler` (19) | %86,4 / %73,7 | %87,5 / %79,0 | %83,8 / %89,5 | %87,2 / %100,0 |
| `is_kurallari` (11) | %88,9 / %100,0 | %85,0 / %100,0 | %73,1 / %100,0 | %81,0 / %100,0 |
| `entegrasyonlar` (7) | %75,0 / %100,0 | %68,4 / %100,0 | %69,2 / %85,7 | %75,0 / %85,7 |
| `fonksiyonel_olmayan` (5) | %70,0 / %100,0 | %75,0 / %100,0 | %66,7 / %80,0 | %63,6 / %100,0 |

*Not:* Şemasız (`free`) modda `qwen35_9b` ve `nemotron_e4b` 15/15 (%100) ham JSON döndürürken, `gemma4_e4b` %80 ve `gemma4_12b` %100 oranında çıktıyı markdown kod bloğu içine sarmıştır. Ollama `format` şema kısıtlaması uygulandığında tüm modeller %100 şema uyumlu JSON üretmiştir.

---

### Test 3c: Soru Üretme (15 Vaka × 4 Model)

Kaynak CSV'ler: `results/test3c_question_summary.csv`, `results/test3c_llm_scores_unblinded.csv`, `results/test3c_nemotron_scores.csv`, insan puanlaması için `results/blind_review.csv` (anahtar: `results/blind_review_key.csv`). Aşağıdaki 1–5 puanlar, değerlendirme sırasında model adları gizlenerek LLM değerlendirmesiyle verilmiştir (bkz. Bölüm 5, tek-LLM yanlılığı sınırlılığı).

| Model | Tek Soru | Anahtar Uyum | Jargonsuz (Oto) | Ort. Kelime | Dilbilgisi | Doğallık | Jargonsuz (LLM) | Hedefe Uygunluk | Genel Ort. | Toplam Süre |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `gemma4_12b` | %100 | %93,3 | %100 | 21,2 | 4,87 | 4,73 | 4,87 | 4,87 | **4,83** | 109,1 sn |
| `nemotron_e4b` *(Ek)* | %100 | %73,3 | %100 | 9,3 | 4,80 | 4,27 | 5,00 | 4,33 | **4,60** | 52,5 sn |
| `gemma4_e4b` | %100 | %80,0 | %100 | 11,1 | 4,67 | 4,27 | 5,00 | 4,40 | **4,58** | 60,2 sn |
| `qwen35_9b` | %100 | %80,0 | %100 | 21,2 | 4,13 | 4,07 | 4,80 | 4,40 | **4,35** | 75,6 sn |

> **İnsan Kör Değerlendirmesi Durumu:** `results/blind_review.csv` dosyası ilk 3 modele ait 45 soruyu karışık ve modelsiz biçimde içermektedir; insan puanlaması henüz tamamlanmamıştır.

---

### Test 3d: Temiz Transkriptlerde User Story ve Gizli Gereksinim Üretimi (3 Transkript: 68 Açık + 18 Gizli Altın Gereksinim)

Kaynak CSV'ler: `results/test3d_userstory_summary.csv`, `results/test3d_eval_details.csv`, ham çıktılar: `results/test3d_outputs/*.md`.

#### İlk Serbest Metin Karşılaştırması (`num_ctx=16384`)

| Koşu | Think | Toplam Story | Sıkı Şablon Uyumu | Açık Recall (68) | Gizli Recall (18) | Uydurma / Çarpıtma | Türkçe Kalite (1–5) | Toplam Token | Toplam Süre |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `qwen35_9b_think` | Açık | 27 | %77,8 (21/27) | %92,7 (63/68) | **%77,8 (14/18)** | 3 | 4,00 | 14.815 | 736,9 sn (~4,1 dk/tr) |
| `qwen35_9b_nothink` | Kapalı | 36 | %80,6 (29/36) | %82,4 (56/68) | %61,1 (11/18) | 9 | 3,27 | 5.543 | 210,9 sn (~1,2 dk/tr) |
| `gemma4_e4b` | Kapalı | 36 | %22,2 (8/36) | %92,7 (63/68) | %61,1 (11/18) | 1 | 3,50 | 4.333 | 140,6 sn (~47 sn/tr) |
| `gemma4_12b` | Kapalı | 28 | %78,6 (22/28) | %88,2 (60/68) | %55,6 (10/18) | 3 | 4,67 | 3.699 | 371,7 sn (~2,1 dk/tr) |

#### Ek Deney — Hız–Kalite Optimizasyonu ve Yeni Adaylar (`num_ctx=8192`, 30–60 sn Hedefi)

Kaynak CSV'ler: `results/test3d_fast_summary.csv`, `results/test3d_fast_eval_details.csv`, `results/test_new_3d_auto.csv`, `results/test_new_3d_summary.csv`, `results/test_new_3d_eval_details.csv`.

Aynı 3 temiz transkript (`T01–T03`) üzerinde `num_ctx=8192` ve Ollama `format=FULL_SCHEMA` JSON kısıtlamasıyla test edilen hızlı adaylar:

| Koşu | GPU % (`8K`) | Ort. Isınmış Süre (3d) | Şablon Uyumu | Açık Recall (68) | Gizli Recall (18) | Uydurma | Türkçe (1–5) | 30–60 sn Hedefi |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| `nemotron_e4b_json` (`think=False`) | %100,0 | **17,6 sn** *(15,6–19,4 sn, swap hariç)* | %100,0 | %92,7 (63) | %61,1 (11) | 2 | 4,07 | Isınmış evet *(swap ayrı ölçüm gerektirir)* |
| `nemotron_e4b_think` *(serbest)* | %100,0 | 21,8 sn *(20,5–22,6 sn)* | %39,4 | %92,7 (63) | %61,1 (11) | 2 | 4,33 | Şema gerekir |
| `gemma4_e4b_json` (`think=False`) | %100,0 | **50,1 sn** *(45–56 sn, **0 sn swap**)* | %100,0 | %85,3 (58) | %55,6 (10) | 2 | 4,20 | **Evet** |
| `qwen35_9b_json_nothink` | %100,0 | 88,2 sn *(+swap)* | %100,0 | %88,2 (60) | %61,1 (11) | 7 | 3,40 | Hayır |
| `qwen35_9b_twostage` *(s2 `think=True`)* | %100,0 | 164,1 sn *(T01 & T03 kesildi)* | %100,0 | — | 2/3 başarısız (`length`) | — | — | Hayır |
| `qwen35_4b_json` (`think=False`) | %100,0 | 31,3 sn | %100,0 | %82,4 (56) | %66,7 (12) | **17** | 2,80 | Elendi *(yüksek uydurma)* |
| `qwen35_4b_think` (`think=True`) | %100,0 | 63,6 sn *(T03 kesildi)* | %72,7 | %70,6 (48) | %38,9 (7) | 3 | 3,20 | Elendi |
| `turkish_gemma9b_json` (`IQ4_NL`) | %80,9 | 62,5 sn | %100,0 | %72,1 (49) | %50,0 (9) | **13** | 4,40 | Elendi *(yüksek uydurma)* |

**Örneklem ve Kapsam Notu:** Bu 3 temiz transkriptte `nemotron_e4b_json` ile `gemma4_e4b_json` arasındaki kapsama farkı açık gereksinimlerde **5 madde (63/68 vs 58/68)**, gizli gereksinimlerde **1 madde (11/18 vs 10/18)** düzeyindedir. Üç sentetik ve düzgün Türkçeli transkriptten gelen bu küçük fark, tek başına genelleştirilebilir bir üstünlük göstergesi olarak değerlendirilmemelidir; ayrıca `nemotron_e4b_json`'ın 17,6 sn'lik süresi modelin önceden yüklü olduğu ısınmış koşuyu yansıtmakta ve geçiş (swap) maliyetini içermemektedir.

---

### Test 4: Türkçe Görüşme ve Dil Dayanıklılık Stres Benchmark'ı (`nemotron_e4b` vs `gemma4_e4b`)

Kaynak dosyalar: `testset/turkce_stres_seti.json`, `results/test4_auto_summary.csv`, `results/test4_4a_review.csv`, `results/test4_blind_review.csv`, `results/test4_blind_key.csv`, `results/test4_blind_dialogues.md`.

Test 3 sektörlerinden farklı **10 yeni sektör** *(oto servis, kafe/restoran, güzellik merkezi, tekstil atölyesi, emlak ofisi, veteriner kliniği, spor salonu, toptan gıda dağıtım, site/apartman yönetimi, kurye)* üzerinde 3 bölümlü bir stres testi (model başına 50 istek) uygulanmıştır:
- **4a (10 vaka, `S01–S10`):** Yazım hatalı, devrik, noktalamasız konuşma Türkçesi ve 4 adet kural değiştirme/düzeltme vakası.
- **4b (10 vaka, `D01–D10`):** Zor müşteri tepkileri (fiyat/süre sorusu, sabırsızlık, kararsızlık, tek kelimelik soğuk cevap, konu dışı yakınma, senli-benli hitap, çelişkili talep, teknik terim bilmeyen esnaf, erteleme, sitemkâr karmaşık ekli Türkçe).
- **4c (2 senaryo × 15 tur = 30 tur, `M01–M02`):** Oto servis ve 240 daireli site yönetimi senaryolarında çok turlu bağlam birikimi, görüşme içi kural güncelleme, sitem ve 15. tur kapanışı.

| Metrik | `nemotron_e4b` | `gemma4_e4b` |
|---|---:|---:|
| **4a** Geçerli JSON / Eski Kuralı Temizleme (4 düzeltme) | %100 / 4/4 | %100 / 4/4 |
| **4a** Dağınık Türkçe Anlam Sadakati (10 vaka incelemesi) | 8/10 *(2 anlam/biçim kayması)* | **10/10** |
| **4b** `"siz"` Hitabı / Jargonsuz / Tek Soru / İng. Sızıntı Yok | %100 / %100 / %100 / %100 | %100 / %100 / %100 / %100 |
| **4b** Kör İkili Değerlendirme *(LLM, anahtarsız)* | 0/10 üstün, 2/10 eşit | **8/10 üstün, 2/10 eşit** |
| **4c** `"siz"` Hitabı / Jargonsuz / Tekrar / Gerçek İng. Sızıntı* | %100 / %100 / 0 / 0 | %100 / %100 / 0 / 0 |
| **4c** Geç Tur Ort. Süresi (11–15. tur) | 2,81 sn/tur | 3,00 sn/tur *(+0,19 sn)* |
| **Toplam Süre (50 istek)** | 163,8 sn | 185,8 sn |

*\*Not:* Otomatik betikte `gemma4_e4b` M01 T07'de işaretlenen tek `ING:limit` uyarısı standart Türkçe `"üst limit"` ifadesinden kaynaklanan yanlış pozitif alarmdır; gerçek İngilizce kelime sızıntısı her iki modelde de 0/40 turdur.

**Test 4 Gözlemleri:**
1. **Canlı diyalogda hız farkı ihmal edilebilir (+0,19 sn/tur), diyalog kalitesi farkı ise belirgindir:** `nemotron_e4b` 4b vakalarında müşterinin duygusal ipuçlarını ve ara sözlerini sıkça göz ardı ederek kuru ve ani sorular üretmiştir (ör. `D09`'da *"ortağımla konuşmam lazım"* diyen müşteriye hiçbir karşılık vermeden *"Başka hangi sistemlerle konuşması gerekiyor?"* diye yanıt vermiş; `D03`'te *"yazılımdan anlamam"* diyen müşteriyi rahatlatmadan doğrudan hız beklentisi sormuştur). `gemma4_e4b` ise 8/10 vakada müşteriyi yansıtan, daha sıcak ve bağlama uyumlu yanıtlar vermiştir.
2. **Dağınık konuşma Türkçesinde anlam/biçim kayması (`4a`):** `nemotron_e4b` `S01`'de *"musteri aramadan araba bitti mi diye soruyo surekli"* ifadesinin özne-nesne yönünü ters çevirerek `"Müşteriye araba bitip bitmediği sorulur"` üretmiş; `S05`'te *"ahmetin musterisini mehmet aramasin"* cümlesinde `snake_case` biçimine kaymış (`ilan_olusturma_ve_yayma`, `müşteri_portföyü`) ve kuralı `"danışmanlar_müşteri_aramamali"` şeklinde yanlış çıkarmıştır. `gemma4_e4b` her iki vakayı da doğru anlam ve düzgün Türkçeyle aktarmıştır.
3. **15 turluk bağlam birikimi (`4c`):** `gemma4_e4b` 30 turun tamamında müşterinin son ifadesini kısaca yansıtarak hedef alana geçmiş ve iki görüşmeyi de 15. turda uygun biçimde sonlandırmıştır (30 turda 3–4 küçük ek/uyum pürüzü, ör. `M01 T9` `"önemli mü?"`). `nemotron_e4b` ise `M02 T4`'te soru cümlesi kurmamış, `M02 T5`'te `"başka bir kayıt tutma yerleriyle"` bozuk tamlamasını üretmiş, `M02 T9`'da müşteri telefon ekranı istediği halde *"mobil mi sabit bilgisayar mı?"* diye sormuş ve `M02 T15`'te vedalaşma yerine *"Şimdi başka bir konuda size nasıl yardımcı olabilirim?"* döngüsüne girmiştir.

---

### Test 5: Gerçek `gemma4_e4b → nemotron_e4b` Geçişi (Swap) ve Dağınık Transkriptte User Story Karşılaştırması

Kaynak dosyalar: `results/test5_swap_summary.csv`, `results/test5_noisy3d_eval_details.csv`, `results/test5_noisy3d_outputs/*.md`, `raw/test5_swap_and_noisy3d.jsonl`.

Test 3d'nin iki temel eksiğini gidermek için (`gemma4_e4b` yüklüyken gerçek `nemotron_e4b` geçiş süresinin hiç ölçülmemiş olması ve rapor modellerinin dağınık/fikir değiştirmeli gerçek transkriptlerde test edilmemiş olması), `M01` (oto servis) ve `M02` (site yönetimi) üzerinde uçtan uca bir deney yürütülmüştür:
1. Önce `gemma4_e4b` ile 15 turluk canlı görüşme simüle edilmiştir (`num_ctx=8192`).
2. Ardından aynı 15 turluk dağınık transkriptten **Plan B (`gemma4_e4b`, 0-swap)** hemen JSON raporu üretmiştir.
3. Hemen sonrasında manuel `unload` yapılmadan, `OLLAMA_MAX_LOADED_MODELS=1` altında doğrudan **`nemotron_e4b` (gerçek swap)** çağrılarak aynı transkriptten JSON raporu üretilmiştir. `M02` başında `nemotron_e4b → gemma4_e4b` dönüş geçişi de kaydedilmiştir.

#### Gerçek Geçiş Süreleri ve Donanım Bellek Ölçümleri (`nvidia-smi` + Windows RAM)

| Senaryo | Adım / Mimari | Toplam Süre | Yükleme (`load_s`) | Üretim Hızı | Gerçek VRAM (`nvidia-smi`) | Kullanılan RAM (15,74 GB'tan) |
|---|---|---:|---:|---:|---:|---:|
| `M01` (Oto Servis) | 15 Tur Görüşme (`gemma4_e4b`) | 53,95 sn *(ort. 3,06 sn/tur)* | 7,98 sn *(ilk yük.)* | — | 5,25 GB | 11,83 GB |
| `M01` (Oto Servis) | **Plan B: `gemma4_e4b` (0-swap)** | **28,89 sn** | **0,03 sn** | 51,3 tok/s | **5,03 GB** | 11,57 GB |
| `M01` (Oto Servis) | Hibrit: `nemotron_e4b` (gerçek swap) | 30,17 sn | 12,93 sn | 88,6 tok/s | 7,18 GB | 12,18 GB |
| `M02` (Site Yön.) | 15 Tur Görüşme (`gemma4_e4b`) | 55,28 sn *(ort. 3,08 sn/tur)* | **8,84 sn** *(dönüş swap)* | — | 5,07 GB | 11,58 GB |
| `M02` (Site Yön.) | **Plan B: `gemma4_e4b` (0-swap)** | **24,60 sn** | **0,00 sn** | 59,8 tok/s | **5,07 GB** | 11,28 GB |
| `M02` (Site Yön.) | Hibrit: `nemotron_e4b` (gerçek swap) | 29,32 sn | 11,99 sn | 87,6 tok/s | 7,20 GB | 11,89 GB |

*Önbellek Uyarısı:* Yukarıdaki 12,0–12,9 sn'lik `nemotron_e4b` yükleme süreleri model dosyasının işletim sistemi disk önbelleğinde sıcak bulunduğu oturumda elde edilmiştir. Test 1'de (`test_new_speed.csv`) soğuk yüklemenin **51,2 sn** (ilk çağrı toplam 117,1 sn) sürdüğü göz önüne alındığında, 15–20 dakikalık gerçek bir oturum veya yeniden başlatma sonrasında hibrit geçiş süresinin 30 sn'nin belirgin biçimde üzerine çıkma riski sürmektedir. Sıcak önbellek koşulunda dahi **Plan B (`gemma4_e4b` 0-swap)** iki senaryoda da toplam rapor süresinde daha hızlı tamamlanmıştır (**ort. 26,75 sn vs 29,75 sn**) ve sonraki müşteri görüşmesine geçerken 8,84 sn'lik dönüş yüklemesi gerektirmez.

#### Dağınık ve Fikir Değiştirmeli Transkriptlerde Rapor Kalitesi Karşılaştırması (`results/test5_noisy3d_eval_details.csv`)

Her iki model de iki senaryoda 8'er user story ve 6'şar gizli gereksinim (%100 şablon uyumu) üretmiştir; ancak satır satır nitel incelemede `nemotron_e4b` dağınık transkriptlerde ciddi sadakat kayıpları yaşamıştır:

| Kriter | `gemma4_e4b` (Plan B, 0-swap) | `nemotron_e4b` (Hibrit, gerçek swap) |
|---|---|---|
| `M01` Kural güncelleme (`2 bin → 5 bin TL`) | **Doğru yön:** *"Müşteri onayı olmadan 5000 TL üzeri parça takılmamalıdır"* | **Ters çevirme hatası (US-3 AC1):** *"Onay, 5000 TL üst limitini aşmamalıdır"* |
| `M01` Kaçırılan temel öğeler | Parçacı aktörü, durum takip linki (sadece SMS) | **Mikro muhasebe aktarımı, atölye tableti, 4–5 giriş fotoğrafı** |
| `M02` Kural güncelleme (`ayın 10'u → 15'i`) | **Doğru** (`ayın 15'i` + `%5` gecikme) | **Doğru** (`ayın 15'i` + `%5` gecikme) |
| `M02` Kaçırılan temel öğeler | Banka otomatik eşleştirme, SMS, komşu borcu (yalnızca genel RBAC) | **iyzico/Param online ödeme, banka otomatik eşleştirme, SMS, yaşlılar için büyük yazılı sade arayüz** |
| Totoloji (amaç = özellik tekrarı) | **0/16** | **2/16** (`M01 US-3`, `M01 US-6`) |
| `"Bir Sistem olarak"` anti-pattern | 1/16 (`M01 US-8`) | 0/16 |
| Çarpıtma / teyitsiz ekleme | `M01 US-3`: giriş fotoğrafları müşteriye gizli yazıldı; `M02 US-4`: 24 saat uyarısı sakine de eklendi | `M02 US-7/US-8`: müşterinin onaylamadığı analist soru önerileri (e-posta duyuru, rezervasyon onayı) gereksinim diye yazıldı |

---

### Test 6: Sistem Mühendisliği İyileştirmeleri ve Mühürlü Yeni Sektör Seti (`H01–H06`) Ablasyonu

Kaynak dosyalar: `results/test_gemma_think_dev_auto.csv`, `results/test_gemma_think_dev_eval.csv`, `results/dev_pipeline_summary.csv`, `testset_heldout/SEAL_MANIFEST.json`, `results/heldout_ablation_auto.csv`, `results/heldout_ablation_summary.csv`, `results/heldout_ablation_eval_details.csv`, `results/heldout_ablation_outputs/*.md`.

#### A) Aşırı Uyumu (Overfitting) Önleme Protokolü ve Geliştirme Seti Ayarları
Tek model (`gemma4:e4b-it-qat`) seçildikten sonra, rapor aşamasında gözlenen dört hata sınıfını (uydurma/çarpıtma, kritik madde atlama, `"Bir Sistem olarak"`/totoloji ve düşük gizli gereksinim kapsaması) modeli büyütmeden kod tarafındaki doğrulama katmanlarıyla gidermek hedeflenmiştir. Aşırı uyumu engellemek için:
1. İyileştirmelere başlamadan önce, Test 3 (7 sektör) ve Test 4 (10 sektör) ile sıfır çakışmalı **6 yeni sektör** *(özel kreş, halı yıkama/kuru temizleme, özel sürücü kursu, evden eve nakliyat/depolama, 2 şubeli optik mağazası, dijital baskı/matbaa)* için toplam **125 açık + 36 gizli altın gereksinimli** dağınık transkript seti oluşturulmuş ve SHA-256 özetleriyle mühürlenmiştir (`testset_heldout/SEAL_MANIFEST.json`).
2. Tüm geliştirme ve ayarlar yalnızca mevcut geliştirme seti (`T01–T03`, `M01–M02`) üzerinde yapılmıştır:
   - **`gemma4:e4b-it-qat (think=True)` dev-set deneyi (`test_gemma_think_dev_eval.csv`):** 5 transkriptin tamamı kesilmeden (`done=stop`) ve %100 geçerli JSON ile 46,9–58,8 sn aralığında tamamlanmıştır. `T01–T03`'te ortalama süre 50,1 → 51,6 sn (+1,5 sn) olurken açık recall %85,3 → %88,2 (58 → 60/68), gizli recall %55,6 → %66,7 (10 → 12/18) düzeyine yükselmiş; `M01–M02`'deki giriş fotoğrafı ve 24 saat uyarısı çarpıtmaları giderilmiştir.
   - **4 Katmanlı Doğrulamalı Rapor Motoru (`app/core/report_pipeline.py`):** (1) Kontrol listesindeki aktörlerden türetilen dinamik JSON `enum` şeması + totoloji tespiti ve tekil onarım; (2) her story için müşteri sözünden birebir `kanit` alıntısı ve Türkçe-normalize bulanık transkript doğrulaması; (3) kontrol listesine dayalı kapsama döngüsü (eksik kalan somut maddeler için en fazla 2 hedefli mini çağrı); (4) 9 evrensel yazılım mühendisliği risk sınıfı için deterministik kural tabanlı gizli gereksinim tetikleyicileri.

#### B) Mühürlü `H01–H06` Setinde Final 2×2 Faktöriyel Ablasyon Sonuçları (`thinking` × `4 Katman`, Git Commit `ae36e95`)

Tüm geliştirme adımları (A1–A4 canlı sohbet iyileştirmeleri, B5 aktör haritası + sınıflandırıcı, B6 yazılı Türkçe sayı normalizasyonu + mükerrer temizliği, B7 anlamsal sadakat hakemi ve `repeat_penalty` çökme koruması) tamamlanıp proje git `ae36e95` sürümünde (`report_pipeline.py` SHA-256: `83e39cc23eb6...`) dondurulduktan ve `SEAL_MANIFEST.json` SHA-256 bütünlüğü doğrulandıktan sonra, aynı model (`gemma4:e4b-it-qat`, `num_ctx=8192`, `seed=42`, `temperature=0.0`, 0 sn swap) üzerinde mühürlü 6 sektör için final 2×2 doğrulama koşusu tamamlanmıştır (`results/heldout_final_auto.csv`, `heldout_2x2_summary.csv`, `heldout_2x2_eval_details.csv`, `results/heldout_final_outputs/*.md`). `generate_baseline_report` metodu değiştirilmediğinden `baseline_nothink` ve `baseline_think` kolları önceki dondurulmuş kayıtlardan aynen korunmuştur.

> **Metodolojik Not (Tam Şeffaflık):** (1) Aşağıdaki `ae36e95` çıktıları **yalnızca LLM tarafından puanlanmıştır** (koşu 10:25'te tamamlanmış, eşleştirme/sayımlar 10:33'te işlenmiştir); kör yazar puanlaması ($\kappa = 0,846$, $N=56$) yalnızca önceki sürümleri (`eb74/a82e/ff7c`) doğrulamaktadır. (2) Held-out seti ilk ablasyon (`eb74/a82e`), 2×2 doğrulama (`ff7c`) ve B paketi final doğrulaması (`ae36e95`) olmak üzere **toplam 3 kez** kullanılmıştır; bu nedenle `ae36e95` tekrarlı doğrulama ölçümüdür ve held-out'u 4. kez tüketmemek için `report_pipeline.py` daha fazla değiştirilmemiştir. (3) Gizli gereksinim kapsaması, **9 sınıflı risk taksonomisi içinde görülmemiş 6 yeni sektöre aktarımı** ölçmektedir (36 altın gizli maddenin 35'i bu 9 sınıf kapsamındadır; taksonomi dışındaki `H05-G06` reçete sayısal aralık doğrulamasını hiçbir kol yakalayamamıştır). (4) `"Bir Sistem olarak"` (insan-dışı aktör) ve **`Rol Kayması`** (geçerli insan rolleri arası yanlış atama) tek bir oranda gizlenmeden **ayrı iki sütun** olarak raporlanmıştır.

| Kol (`H01–H06`, `gemma4:e4b-it-qat`) | Açık Recall (%95 Wilson GA) | Gizli Recall (9-Sınıf, %95 GA) | Gizli Altın Hassasiyeti (%95 GA) | Story (Tekrarsız %) | `"Bir Sistem olarak"` | **Rol Kayması** (İnsan Rolü) | Totoloji / Eski Kural / Çarpıtma | Ort. Süre (Min–Maks) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **`baseline_nothink`** (`think=F`, 4K=YOK) | %83,2 (104/125) `[75,7–88,7]` | %44,4 (16/36) `[29,5–60,4]` | %44,4 (16/36) `[29,5–60,4]` | 60 (%100,0) | 5 | **1** (%1,7) | `11` / `1` (`H05`) / `3` | 29,7 sn (26,3–35,1) |
| **`baseline_think`** (`think=T`, 4K=YOK) | %89,6 (112/125) `[83,0–93,8]` | %33,3 (12/36) `[20,2–49,7]` | %33,3 (12/36) `[20,2–49,7]` | 60 (%98,3) | 9 | **0** (%0,0) | `1` / `0` / `1` (`H01`) | 48,1 sn (46,2–51,2) |
| **`verified_fast`** (`ae36e95`, `think=F`, 4K+B, UI varsayılanı) | %93,6 (117/125) `[87,9–96,7]` | **%83,3** (30/36) `[68,1–92,1]` | **%71,4** (30/42) `[56,4–82,8]` | 80 (**%98,8**; 1 tekrar) | **0** | **8** (%10,0) | **`0`** / **`0`** / `1` | **70,1 sn** (65,5–80,5) |
| **`verified_deep`** (`ae36e95`, `think=T`, 4K+B) | **%95,2** (119/125) `[89,9–97,8]` | **%83,3** (30/36) `[68,1–92,1]` | **%71,4** (30/42) `[56,4–82,8]` | 74 (%97,3; 2 tekrar) | **0** | **6** (%8,1) | `1` / **`0`** / `1` | 105,4 sn* (79,3–144,2) |

- **Etki Ayrıştırması ve `ff7c → ae36e95` B Paketi Bilançosu:** `think=True` tek başına açık recall'ı %83,2 → %89,6'ya taşıyıp totolojiyi (11→1) ve eski kural sızıntısını (1→0) azaltmış; ancak `"Bir Sistem olarak"` hatasını 5→9'a çıkarmış ve gizli recall'ı %44,4→%33,3'e düşürmüştür. Gizli gereksinim sıçramasının (%44,4 → %83,3) ve hassasiyet artışının (%44,4 → %71,4) tamamı 4 katmanlı boru hattından gelmektedir. Önceki `ff7c` sürümüyle kıyaslandığında B paketinin **gerçek kazancı** `verified_fast` tekrarlarını **5 → 1**'e (%93,5 → %98,8) indirmesi ve `H06`'daki eski kural sızıntısını (`%25`) sıfırlamasıdır; **maliyeti** ise sürenin yaklaşık **+%37 artması** (51,1 → 70,1 sn fast; 77,9 → 105,4 sn deep) ve recall'ın değişmemesidir. En kritik bulgu: insan rolleri arası **rol kayması** düşmek yerine **`ff7c` → `ae36` geçişinde artmıştır** (`verified_fast` 6→8, `verified_deep` 4→6; baseline'lar 0–1). Bunun 3 kök nedeni tespit edilmiştir: (1) `actor_hints` haritası ana çağrıya ve hakeme verilmiş ancak Katman 3 kapsama ek çağrısına verilmemiştir (14 rol kaymasının en az 8'i bu eklerdedir); (2) 4B hakem 12 koşuda yalnızca 2 aktör düzeltebilmiştir; (3) hakem sonrası `deduplicate_stories` çalışmadığından `H04` deep'te B5'in aktör düzeltmesi `US-12` ve `US-14` arasında yeni bir tekrar doğurmuştur. Held-out'u 4. kez kullanmamak için bu iki düzeltme gelecek çalışma olarak bırakılmıştır.
- **Mimari Özellik — Kanıt Doğrulama (Ablasyon Dışı):** `kanit` alanı baseline şemasında bulunmadığından ayrı bir açıklanabilirlik özelliği olarak değerlendirilmelidir. `verified_fast`'te **80/80**, `verified_deep`'te **74/74** story müşteri sözleriyle eşleşmiştir (`min_score=0,50`); B7 hakemi `H01` fast `US-6`'da eski Tur 12 (`4 bin TL`) alıntı uyumsuzluğunu `[TEYİT GEREKLİ]` işaretlemiştir.
- **Kör İnsan Doğrulaması, Cohen's $\kappa$ ve McNemar Testi (`eb74/a82e/ff7c` çıktıları, `H01`, `H03`, `H05`, `results/human_blind_summary.md`):** Önceki dondurulmuş sürümlerden (`eb74/a82e/ff7c`) kol, süre, kanıt ve tetikleyici etiketlerinden arındırılan `R01–R06` raporlarında proje yazarı 3 sektörün tüm gizli gereksinimlerini (**36/36**) ve `R01` açık maddelerini (**20/20**) kör olarak puanlamıştır ($N=56$). LLM ile uyum genel düzeyde **$p_o = 0,946$, $\kappa = 0,846$** (*neredeyse tam uyum*), açık maddelerde $\kappa = 1,000$ (`19/20`), gizli maddelerde **$p_o = 0,917$, $\kappa = 0,810$** (*önemli uyum*) çıkmıştır. `verified_deep` kolunda insan ve LLM **18/18 (%100)** uyuşmuş (`15/18 = %83,3 [60,8–94,2]`); 3 uyuşmazlığın tamamı (`H01-G02`, `H01-G06`, `H05-G04`) `baseline_nothink` lehine (`İnsan=1/LLM=0`) gerçekleşmiştir (`%61,1 [38,6–79,7]` → `%83,3`, +22,2 puan; eşleştirilmiş kesin McNemar $N=18$: yalnızca pipeline=1 `5`, yalnızca baseline=1 `1`, iki yönlü $p = 0,2188$). 2. bağımsız puanlayıcı için gizli gereksinim formu (`heldout_human_blind_rater2_36.csv`, 36 satır), 6 sektör transkripti (`heldout_blind_transcripts.md`) ve **`ae36e95 verified_fast` 80-story aktör formu** (`heldout_ae36_fast_actors_80_sheet.csv`) hazırlanmış olup `score_human_blind.py` tüm formları otomatik puanlar.
- **Fazla/Hatalı Tetikleme Özeti:** Her iki 4 katmanlı kol da 42 gizli madde üretmiş; 30 benzersiz altın eşleşmeye ek olarak `H05 GR-7` (`hesap_ve_link_guvenligi`, 1 hatalı tetikleme) ve 3 açık-gereksinim örtüşmesi (`H01`, `H05`, `H06`) gözlenmiştir.

**Transkript Bazında Final Kırılım (`results/heldout_2x2_eval_details.csv`, Commit `ae36e95`):**

| ID | Sektör | `baseline_nothink` Açık / Gizli | `baseline_think` Açık / Gizli | `verified_fast` Açık / Gizli | `verified_deep` Açık / Gizli |
|---|---|---:|---:|---:|---:|
| `H01` | Özel kreş | 14/20 / 3/6 | 16/20 / 3/6 | 18/20 / 4/6 | **19/20 / 4/6** |
| `H02` | Halı yıkama | 16/21 / 3/6 | 20/21 / 1/6 | **20/21 / 5/6** | **20/21 / 5/6** |
| `H03` | Sürücü kursu | 18/21 / 3/6 | 20/21 / 1/6 | 19/21 / 6/6 | **20/21 / 6/6** |
| `H04` | Nakliyat/depo | 18/21 / 3/6 | 18/21 / 3/6 | **20/21 / 6/6** | 19/21 / 6/6 |
| `H05` | Optik (2 şube) | 18/21 / 2/6 | 18/21 / 2/6 | 19/21 / 5/6 | **21/21 / 5/6** |
| `H06` | Matbaa | 20/21 / 2/6 | 20/21 / 2/6 | **21/21 / 4/6** | 20/21 / 4/6 |

*\*`verified_deep` ortalamasında `H04` (144,2 sn) ve `H06` (139,7 sn) ikincil çağrılarda Ollama `token repeat limit` korumasının otomatik `repeat_penalty=1.15` yeniden denemesiyle çökmeden tamamlanmıştır (diğer 4 sektör ort. 87,1 sn). Önceki hash tarihçesi (`eb74` → `a82e` → `ff7c`) `raw/heldout_ablation.jsonl` ve `raw/heldout_2x2_validation.jsonl` dosyalarında saklıdır; yukarıdaki final tablo `ae36e95` (`report_pipeline.py` SHA-256 `83e39cc23eb6...`) sürümüne aittir. Canlı test sonrası yalnızca `interviewer.py` ve `server.py`'de yapılan aktör normalizasyonu ve kök-duyarlı teyit rozeti düzeltmeleri `report_pipeline.py` hash'ini değiştirmez ve held-out'u etkilemez.*

---

## 3. Önemli Gözlemler ve Gerçek Hata / Başarı Örnekleri

### Genel Gözlemler
1. **Eski manuel araçları entegrasyon sanma eğilimi:** Müşteri *"WhatsApp'tan atıyor, Excel'e geçiriyorum"* dediğinde modeller bu araçları `entegrasyonlar` listesine ekleme eğilimindedir (`R03`, `R07`). Bilgi çıkarma prompt'una *"mevcut sorunlu manuel araçları (Excel, WhatsApp, defter, e-posta) istenen entegrasyon olarak ekleme"* kuralı eklendiğinde Test 4a'da bu hata ortadan kalkmıştır.
2. **Thinking modunun etkisi (`qwen35_9b`):**
   - **Test 2 (ilk 100 MMLU sorusu):** Kesilen 18 soru yanlış sayıldığında doğruluk %58,0 → %69,0 (+11,0 puan; McNemar `p = 0,061`) olmuştur; soru başı süre 2,65 sn'den 56,64 sn'ye (21,4×) çıkmıştır.
   - **Test 3d (temiz transkriptler):** Thinking açıldığında açık recall %82,4 → %92,7, gizli recall %61,1 → %77,8 (14/18) olmuş, uydurma/çarpıtma sayısı 9'dan 3'e düşmüştür. T02'deki fiyat listesi sürümleme (`T02-G03`) ve T03'teki oturum/hesap güvenliği (`T03-G05`) gizli gereksinimlerini yalnızca `qwen35_9b (think=True)` yakalamıştır.
3. **Çok katmanlı değerlendirmenin gerekliliği (Test 2 → Test 3 → Test 4 → Test 5):**
   - Test 2'de `gemma4_e4b` %57,4 doğruluk (%95 GA: [%53,0, %61,7]) ve %0 biçim hatasıyla hakkındaki "%30 Türkçe MMLU" iddiasını geçersiz kılmıştır.
   - Test 3'te (temiz tek turlu girdiler ve 3 temiz transkript) `nemotron_e4b` küçük farklarla öne çıkmış görünse de, Test 4 (dağınık günlük Türkçe ve zor müşteri diyalogu) ve Test 5 (gerçek swap + dağınık 15 turluk transkript) eklendiğinde `nemotron_e4b`'nin hem canlı diyalogda soğuk kaldığı hem de dağınık transkript raporunda iş kuralı yönünü ters çevirip temel entegrasyonları atladığı gözlenmiştir. Bu süreç, tek bir benchmark türüne dayanarak model seçmenin yanıltıcı olabileceğini göstermektedir.

### Model Bazında Gerçek Çıktı Örnekleri

#### `gemma4:e4b-it-qat`
- **Başarı (Test 3c, V08 & Test 4b, D07):**
  > *"Anlıyorum, bu hassas bir denge gerektiriyor; herkesin genel durumu görmesi ama kişisel verileri gizli kalması önemli. Bu gizlilik ve görünürlük dengesi hangi durumlarda nasıl sağlanmalı?"*
- **Başarı (Test 5, M01 — kural güncelleme sadakati):**
  > *"Müşteri onayı olmadan 5000 TL üzeri parça takılmamalıdır."* *(2000 TL eski kuralı temizlenmiş, yön doğru korunmuş.)*
- **Hata 1 (Test 3b, R15 — negatif vaka tuzağı):** *"Bilmiyorum şu an, ortağımla konuşmam lazım. Siz bu işi ne kadar sürede yaparsınız..."* cevabından gereksinim olmayan `"ortak"`, `"konuşma"` ve `"süre"` öğelerini çıkarmıştır.
- **Hata 2 (Test 5, M01 US-3 & US-8):** Araç giriş fotoğraflarının müşteriye gizli olacağı yönünde çarpıtma üretmiş ve 1 story'de `"Bir Sistem olarak"` kullanmıştır.

#### `nemotron-3.5-bolt:e4b-q4_K_M`
- **Başarı (Test 3b & Test 3d T02):** Şemasız modda 15/15 ham JSON (%100, F1=0,861); temiz T02 transkriptinde 24/24 açık gereksinim kapsaması ve 88–91 tok/s üretim hızı.
- **Hata 1 (Test 4a, S01 & S05 — dağınık Türkçe anlam/biçim kayması):** *"musteri aramadan araba bitti mi diye soruyo"* ifadesini `"Müşteriye araba bitip bitmediği sorulur"` olarak ters çevirmiş; *"ahmetin musterisini mehmet aramasin"* cümlesinde `snake_case` ile `"danışmanlar_müşteri_aramamali"` çıkarmıştır.
- **Hata 2 (Test 5, M01 US-3 — dağınık transkriptte iş kuralı ters çevirme ve totoloji):**
  > *"Bir müşteri olarak, onarım fiyatı onayını vermek için fiyat onayı vermek istiyorum. Kabul Kriteri: Onay, 5000 TL üst limitini aşmamalıdır."*
  *(Müşterinin 5000 TL üzeri parçalarda onay isteme kuralı tersine çevrilmiş; ayrıca Mikro, tablet ve giriş fotoğrafları raporda yer almamıştır.)*

#### `qwen3.5:9b`
- **Başarı (Test 3b R15 & Test 3d T02 `think=True`):** Negatif vakada sıfır uydurma; `think=True` modunda 14/18 (%77,8) ile en yüksek gizli gereksinim kapsaması.
- **Hata (Test 3d T03 `think=False`):** Sayısal çarpıtma (10/20 gün yerine 9/19 gün), `"Özlüklü"` anlamsız sözcüğü ve transkriptte olmayan QR/Acil Durum Modu uydurmaları (`think=True` ile düzelmiştir).

#### `gemma4:12b-it-qat`
- **Başarı (Test 3b & Test 3c):** En yüksek bilgi çıkarma F1 (0,896), en yüksek MMLU doğruluğu (%65,0) ve en yüksek soru kalitesi (4,83/5).
- **Hata / Sınır:** 8 GB VRAM'e sığmaması (%73,4 GPU, ~13 tok/s) nedeniyle canlı sohbet gecikmesinin 3× artması; Test 3d T01'de bazı açık gereksinimleri (sekreter manuel kaydı, 3 şube gün bazlı takvim) atlaması.

---

## 4. Mimari Değerlendirme ve Güncel Öneri

### Mevcut Verilere Göre Varsayılan Mimari: Tek Model (`gemma4:e4b-it-qat`) — Plan B

Test 1–5 bulguları (özellikle Test 4'teki canlı Türkçe değerlendirmesi ve Test 5'teki gerçek swap + dağınık transkript deneyi) birlikte ele alındığında, **insan kör değerlendirmesi tamamlanana kadar varsayılan üretim mimarisi** olarak **tek model (`gemma4:e4b-it-qat`)** önerilmektedir:

| Aşama / Mod | Önerilen Model | Ayarlar | Ölçülen Gerçek Performans |
|---|---|---|---|
| **1. Canlı Görüşme & Liste Güncelleme** | **`gemma4:e4b-it-qat`** | `think=False`, `num_ctx=8192`, `DELTA_CATEGORY_SCHEMA`, sabit sistem prompt'u (`127.0.0.1`) | Sıcak SSE ilk kelime (TTFT) **0,25 sn**, delta liste çıkarımı **3,57–3,79 sn**, toplam tur ~4,6 sn; toplam sistem `nvidia-smi` VRAM **~5,1 GB** (~0,9 GB masaüstü tabanı dahil, ek yük ~4,2 GB; %100 GPU); Test 4a 10/10, Test 4b 8/10 |
| **2a. Görüşme Sonu Rapor — Hızlı Doğrulamalı *(UI Varsayılanı)*** | **`gemma4:e4b-it-qat`** *(0 sn swap)* | `think=False`, `num_ctx=8192` + **4 Katman + B5/B6/B7** (`verified_fast`, `ae36e95`) | Mühürlü `H01–H06` setinde ort. **70,1 sn** (demoda 65,1 sn); **%93,6 açık `[87,9–96,7]`**, **%83,3 gizli `[68,1–92,1]`** (9-sınıf), **%71,4 gizli precision**, **%98,8 tekrarsız** (tekrar 5→1), `0` `"Bir Sistem olarak"`, `8` rol kayması (%10,0), `0` totoloji, `0` eski kural |
| **2b. Görüşme Sonu Rapor — Derin Doğrulamalı *(Yüksek Sadakat)*** | **`gemma4:e4b-it-qat`** *(0 sn swap)* | `think=True`, `num_ctx=8192` + **4 Katman + B5/B6/B7** (`verified_deep`, `ae36e95`) | Mühürlü `H01–H06` setinde ort. **105,4 sn** (retry hariç ~87,1 sn); **%95,2 açık `[89,9–97,8]`**, **%83,3 gizli `[68,1–92,1]`** (9-sınıf), **%71,4 gizli precision**, %97,3 tekrarsız, `0` `"Bir Sistem olarak"`, `6` rol kayması (%8,1), `0` eski kural |
| **2c. Görüşme Sonu Rapor — Hızlı Taslak *(İsteğe Bağlı)*** | **`gemma4:e4b-it-qat`** *(0 sn swap)* | `think=False`, `num_ctx=8192`, statik JSON (`quick`) | Mühürlü `H01–H06` setinde ort. **29,7 sn**; %83,2 açık, %44,4 gizli recall |
| **3. Arka Plan Derin Analiz *(Opsiyonel)*** | **`qwen3.5:9b`** *(kullanıcı isteğiyle)* | `think=True`, `num_ctx=8192` | ~12 sn swap + ~3–4 dk arka plan çalışması; Test 3d'de %77,8 (14/18) gizli recall *(not: 4 katmanlı Gemma motoru kural tetikleyicileriyle mühürlü sette %83,3'e ulaştığı için ek model kurulumu artık zorunlu değildir)* |

### Neden Hibrit (`gemma4_e4b + nemotron_e4b`) Yerine Tek Model (`gemma4_e4b`)?
1. **Gerçek geçiş maliyeti hız avantajını ortadan kaldırmaktadır:** Test 5'te 15 turluk canlı görüşme ardından `gemma4_e4b` (0-swap) raporu ortalama **26,75 sn**'de tamamlarken, sıcak önbellekli `nemotron_e4b` geçişi ortalama **29,75 sn** (`load = 12,0–12,9 sn`) sürmüş, bir sonraki oturuma dönüşte ek `8,84 sn` yükleme oluşmuştur. Soğuk önbellek koşulunda (`51,2 sn` yükleme) hibrit süre daha da uzayabilmektedir.
2. **Dağınık gerçek transkriptlerde kalite riski:** Test 3d'deki 3 temiz transkriptte `nemotron_e4b` yalnızca 5 açık ve 1 gizli madde öndeyken, Test 5'teki gerçekçi dağınık transkriptlerde `5000 TL` iş kuralını ters çevirmiş ve `Mikro`, `tablet`, `giriş fotoğrafları`, `iyzico/Param`, `yaşlı arayüzü` gibi çekirdek gereksinimleri atlamıştır.
3. **Daha düşük bellek ve operasyonel karmaşıklık:** Tek model `nvidia-smi` ölçümünde ~5,1 GB VRAM (`nemotron_e4b` ~7,2 GB) kullanır, 15,74 GB sistem RAM üzerinde baskı yaratmaz ve dağıtım/bakımı basittir.

### Uygulama Fazı İçin Pratik İyileştirme Önerileri
- **Algılanan gecikme (~3 sn):** Müşteri yanıt gönderdiğinde `gemma4_e4b` sohbet yanıtı akıtılarak (streaming) hemen ekrana verilmeli, kontrol listesi JSON güncellemesi arka planda yürütülmelidir.
- **Bilgi çıkarma kuralları:** Prompt içine *"mevcut sorunlu araçları (WhatsApp, Excel, defter) entegrasyon sayma"*, *"fiyat/süre sorusu gibi meta ifadeleri gereksinim sayma"* ve *"kural güncellenirse eski maddeyi sil"* kuralları sabitlenmelidir.
- **Rapor son kontrol katmanı (post-processing):** `format=FULL_SCHEMA` ile %100 şablon uyumu sağlanırken, deterministik bir doğrulayıcıyla `"Bir Sistem olarak"` (M01 US-8'de 1 kez görüldü) tespiti, virgül sonrası küçük harf normalizasyonu ve kontrol listesindeki entegrasyonların (`banka`, `SMS` vb.) raporda geçip geçmediğinin kontrolü eklenmelidir.
- **İsteğe bağlı derin analiz:** Kullanıcı hızlı raporu (~25–50 sn) aldıktan sonra isterse *"Gizli Gereksinimleri Derinleştir"* seçeneğiyle arka planda `qwen3.5:9b (think=True)` analizini beklemeksizin başlatabilir.

---

## 5. Sınırlılıklar

1. **LLM-only final puanlama, 3× held-out kullanımı ve tek insan puanlayıcı:** `ae36e95` çıktıları yalnızca LLM tarafından puanlanmıştır ve `H01–H06` held-out seti üç kez kullanılmıştır (`eb74/a82e` → `ff7c` → `ae36e95`). 3 held-out sektöründe (`H01`, `H03`, `H05`) yürütülen 56 maddelik kör yazar puanlaması ($\kappa = 0,846$; gizlide $\kappa = 0,810$; kesin McNemar $N=18$, $p=0,2188$) önceki sürümleri (`eb74/a82e/ff7c`) doğrulamaktadır. Harici ikinci bir puanlayıcı için gizli gereksinim formu (`heldout_human_blind_rater2_36.csv`), 6 sektör transkripti (`heldout_blind_transcripts.md`) ve `ae36e95 verified_fast` 80-story aktör formu (`heldout_ae36_fast_actors_80_sheet.csv`) hazırdır. Ayrıca Özet Teyit ekranındaki sıfır-LLM kelime/kök rozet eşleştirmesi `"sekreter yok"` gibi olumsuz ifadeleri ayırt edemez; bu nedenle kesin doğrulama değil yardımcı uyarı olarak konumlandırılmıştır.
2. **Gizli gereksinim taksonomisi uyuşması ve rol kayması kök nedenleri:** Held-out setindeki 36 altın gizli gereksinimin 35'i, 4. katmandaki 9 risk tetikleyicisi sınıfıyla örtüşmektedir (tek istisna `H05-G06` reçete sayısal aralık doğrulaması). Ayrıca `"Bir Sistem olarak"` hatası sıfırlanmış olsa da insan rolleri arası **rol kayması** 4 katmanlı kollarda baseline'dan yüksektir (`verified_fast` 8, `verified_deep` 6 vs baseline 0–1; `ff7c`'deki 6 ve 4'ten artmıştır). Kök nedenler olan `actor_hints`'in kapsama çağrısına verilmesi ve hakem sonrası tekrar temizliğinin çalıştırılması, held-out'u 4. kez tüketmemek için gelecek çalışma olarak kaydedilmiştir.
3. **Küçük örneklem boyutları:** Test 3d 3 temiz transkript, Test 5 ise 2 dağınık transkript üzerinden yürütülmüştür. Bu örneklem büyüklüğü belirgin hata örüntülerini (ör. iş kuralı ters çevirme, entegrasyon atlama) saptamak için yeterli olsa da birkaç maddelik küçük kapsama farkları üzerinde istatistiksel genelleme yapılamaz.
4. **Senaryolaştırılmış müşteri yanıtları:** Test 4c ve Test 5'te 15 turluk görüşmeler yürütülmüş olsa da müşteri mesajları önceden tanımlı senaryolardan okunmuştur; doğaçlama gerçek kullanıcı etkileşimleri prototip kullanıcı testinde ayrıca incelenmelidir.
5. **Test 2 örneklem ve düşünme bütçesi sınırı:** Türkçe MMLU 40.966 sorunun 500 soruluk katmanlı örneklemiyle ölçülmüştür (%95 GA ≈ ±4,3 puan). `qwen35_9b (think=True)` ablasyonu süre maliyeti nedeniyle ilk 100 soru ve `num_predict=4096` ile sınırlandırılmıştır.
6. **Soğuk önbellek swap ölçümü:** Test 5'teki `12,0–12,9 sn` swap süresi işletim sistemi dosya önbelleğinin sıcak olduğu durumda ölçülmüştür. Sistem yeniden başlatıldıktan sonraki soğuk önbellek davranışı yalnızca Test 1 (`51,2 sn`) üzerinden gözlenmiştir; çok modelli mimari yeniden değerlendirilecekse yeniden başlatma sonrası soğuk swap ölçümü tekrarlanmalıdır.

---

## 6. Tez Grafikleri İçin Üretilen CSV ve Çıktı Dosyaları

- `results/env.json` — Donanım, Ollama sürümü, ortam değişkenleri ve model digest kayıtları
- `results/test1_speed.csv` / `results/test_new_speed.csv` — Model × `num_ctx` hız, bellek ve GPU kullanım ölçümleri
- `results/test1_swap.csv` — İlk adaylar (`gemma4_* → qwen35_9b`) model değiştirme süreleri
- `results/mmlu_sample_ids.json` — Test 2 katmanlı 500 soruluk sabit örneklem ID'leri ve bölüm dağılımı
- `results/test2_mmlu_summary.csv` / `results/test2_mmlu_by_bolum.csv` — Test 2 Türkçe MMLU genel ve 55 bölüm bazlı doğruluk tabloları
- `results/test2_mmlu_ci.csv` / `results/test2_mmlu_mcnemar.csv` — Test 2 %95 Wilson güven aralıkları ve ikili kesin McNemar test sonuçları
- `results/test2_mmlu_think_paired100.csv` — İlk 100 soruda `qwen35_9b` thinking açık/kapalı eşleştirilmiş karşılaştırması
- `results/test3b_extract_summary.csv` / `results/test3b_extract_by_cat.csv` — Bilgi çıkarma genel ve 6 kategori bazlı P/R/F1 tabloları
- `results/judgments.csv` — 608 tahmin öğesinin tamamı için eşleştirme kararları ve gerekçeleri
- `results/test3c_question_auto.csv` / `results/test3c_question_summary.csv` — Soru üretme otomatik ve değerlendirme özet tabloları
- `results/test3c_llm_scores_unblinded.csv` / `results/test3c_nemotron_scores.csv` — 45 + 15 soru için gerekçeli LLM puanları
- `results/blind_review.csv` / `results/blind_review_key.csv` — Test 3c insan değerlendirmesi için kör puanlama dosyası ve anahtarı
- `results/test3d_userstory_summary.csv` / `results/test3d_eval_details.csv` — Temiz transkript serbest metin user story değerlendirmeleri
- `results/test3d_fast_auto.csv` / `results/test3d_fast_summary.csv` / `results/test3d_fast_eval_details.csv` — 30–60 sn hız optimizasyonu deney tabloları
- `results/test_new_3d_auto.csv` / `results/test_new_3d_summary.csv` / `results/test_new_3d_eval_details.csv` — Yeni 2026 & yerli aday modellerin Test 3d değerlendirme tabloları
- `results/test4_auto_summary.csv` / `results/test4_4a_review.csv` — Test 4 (`nemotron_e4b` vs `gemma4_e4b`) otomatik dil/hitap özeti ve 4a dağınık Türkçe inceleme tablosu
- `results/test4_blind_review.csv` / `results/test4_blind_key.csv` / `results/test4_blind_dialogues.md` — Test 4b/4c kör insan değerlendirme dosyaları ve maskeli 15 turluk diyaloglar
- `results/test5_swap_summary.csv` / `results/test5_noisy3d_eval_details.csv` / `results/test5_noisy3d_outputs/*.md` — Gerçek `gemma4_e4b → nemotron_e4b` swap, `nvidia-smi` VRAM/RAM ve dağınık 15 turluk transkript User Story değerlendirme kayıtları
- `results/test_gemma_think_dev_auto.csv` / `results/test_gemma_think_dev_eval.csv` — `gemma4_e4b (think=True)` geliştirme seti ablasyonu (`T01–T03`, `M01–M02`)
- `results/dev_pipeline_summary.csv` / `results/dev_pipeline_outputs/*` — 4 katmanlı motorun geliştirme seti doğrulama ve canlı `InterviewEngine` smoke test çıktıları
- `results/heldout_final_auto.csv` / `results/heldout_2x2_summary.csv` / `results/heldout_2x2_eval_details.csv` / `results/heldout_final_outputs/*.md` — Final dondurulmuş sürüm (`ae36e95` / `83e39cc23eb6`) 2×2 faktöriyel held-out sonuçları
- `results/heldout_human_blind_sheet.csv` / `results/heldout_human_blind_rater2_36.csv` / `results/human_blind_summary.md` — Kör insan doğrulaması, Cohen's $\kappa$, McNemar $p$-değeri ve 2. puanlayıcı formu
- `results/charts/01..06_*.png` — 300 DPI tez ve sunum grafikleri
- `testset_heldout/SEAL_MANIFEST.json` — Mühürlü 6 yeni sektör (`H01–H06`) SHA-256 bütünlük kaydı
- `results/heldout_ablation_auto.csv` / `results/heldout_ablation_summary.csv` / `results/heldout_ablation_eval_details.csv` / `results/heldout_ablation_outputs/*.md` — İlk ablasyon (`baseline_nothink` vs `verified_deep`) tabloları ve 12 rapor çıktısı
- `raw/heldout_2x2_validation.jsonl` / `results/heldout_2x2_auto.csv` / `results/heldout_2x2_summary.csv` / `results/heldout_2x2_eval_details.csv` / `results/heldout_2x2_outputs/*.md` — Dondurulmuş kodla (`ff7cee75...`) 2×2 faktöriyel doğrulama koşusu (4 kol × 6 sektör = 24 rapor, %95 Wilson GA ve Precision dahil)
- `results/heldout_human_blind_reports.md` / `heldout_human_blind_sheet.csv` / `heldout_human_blind_key.csv` — 3 sektör (`H01`, `H03`, `H05`) gerçek kör insan puanlama paketi (160 madde) ve madde bazlı Cohen's $\kappa$ anahtarı
- `results/uzman_gizli_gereksinim_sablonu.md` — Taksonomi dışı bağımsız alan uzmanı gizli gereksinim toplama formu
- `results/dev_pipeline_nothink_summary.csv` / `results/dev_pipeline_nothink_outputs/*` — Hızlı Doğrulamalı (`think=False` + 4 katman) geliştirme seti hız/kalite ölçümleri
- `results/charts/01_hiz_ve_vram.png` .. `06_heldout_sektor_bazli.png` — Tüm CSV sonuçlarından `generate_charts.py` ile üretilmiş 300 DPI yüksek çözünürlüklü tez/sunum grafikleri
- `score_human_blind.py` — Test 3c, Test 4b ve Held-Out Test 6 insan puanlarını %95 Wilson GA ve Cohen's $\kappa$ ile puanlayan betik
