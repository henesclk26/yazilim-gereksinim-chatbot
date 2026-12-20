# Mühürlü Değerlendirme Seti (`testset_heldout/`)

Bu klasördeki 6 transkript (`H01–H06`), sistem iyileştirmelerinin (kanıt zorunluluğu, dinamik `enum` şeması, kontrol listesi kapsama döngüsü, kural tabanlı gizli gereksinim tetikleyicileri ve `think=True` deneyi) **aşırı uyum (overfitting) olmadan** nihai olarak ölçülmesi için ayrılmıştır.

## Protokol Kuralları
1. **Ayar ve geliştirme yalnızca mevcut geliştirme setinde yapılır:** `testset/transkript_01..03`, `testset/cevaplar_15.json` ve `testset/turkce_stres_seti.json` (`M01–M02`).
2. **Bu klasördeki dosyalara bakılarak kural, anahtar kelime veya prompt ayarı yapılmaz.**
3. Tüm iyileştirme hattı dondurulduktan sonra **Baseline (`gemma4_e4b` düz JSON)** ile **İyileştirilmiş Hat** bu 6 dosya üzerinde **yalnızca bir kez** çalıştırılır.
4. Dosyaların değiştirilmediği `SEAL_MANIFEST.json` içindeki SHA-256 özetleriyle `python model_test\validate_heldout.py` komutu üzerinden doğrulanabilir. *(Kullanıcı tek-LLM yanlılığını azaltmak için geliştirmeye başlamadan önce dosyalarda manuel düzenleme yaparsa `python model_test\validate_heldout.py --reseal` ile mühür yenilenmelidir.)*

## Kapsanan 6 Yeni Sektör (Test 3 ve Test 4 ile 0 Çakışma)
- `H01` — Özel kreş ve gündüz bakımevi (`heldout_01_kres.json`)
- `H02` — Halı yıkama ve kuru temizleme fabrikası (`heldout_02_hali.json`)
- `H03` — Özel sürücü kursu (`heldout_03_surucu_kursu.json`)
- `H04` — Evden eve nakliyat ve eşya depolama (`heldout_04_nakliyat.json`)
- `H05` — Optik ve gözlük mağazası — 2 şubeli + ortak atölye (`heldout_05_optik.json`)
- `H06` — Dijital baskı ve matbaa atölyesi (`heldout_06_matbaa.json`)
