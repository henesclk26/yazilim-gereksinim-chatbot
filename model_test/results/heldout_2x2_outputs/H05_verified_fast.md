# H05 — VERIFIED_FAST (optik ve gözlük mağazası (2 şubeli + ortak atölye)) | 48.96s

- SHA-256: `ff7cee75fdff` | Story: 12 | Gizli: 7 | Bir Sistem Olarak: 0 | Kalan Totoloji: 0 | Eski Kural Temiz: True
- Doğrulanan Kanıt: 12/12 | Kapsama: 5 → 0 (+4 story) | Tetikleyiciler: kvkk_hassas_veri, rbac_yetkilendirme, denetim_kaydi_audit, eszamanlilik_cakisma, yasal_saklama_arsiv, yedekleme_kurtarma, hesap_ve_link_guvenligi

## User Story Listesi

### US-1
Bir optisyen olarak, reçete verilerini sisteme kaydetmek için müşteri reçetesini sisteme işlemek istiyorum.
Kabul Kriterleri:
- Optisyen, müşteri ad soyad, TC kimlik no, telefon, doktor adı ve reçete tarihini girebilmeli.
- Sistem, reçete tarihi 10 günü geçmişse optisyeni SGK geçersizliği konusunda uyarmalı.
> **Kanıt (Doğrulandı — Tur 6):** "Optisyen müşterinin reçetesini sisteme girip SGK provizyonunu sorguluyo"

### US-2
Bir optisyen olarak, çerçeve ve cam seçimi yaparak atölyeye sipariş iletmek için çerçeve barkodunu okutarak atölyeye sipariş düşürmek istiyorum.
Kabul Kriterleri:
- Optisyen, barkod okuyucu ile çerçeve kodunu sisteme girebilmeli.
- Sipariş, atölyeye düşürülürken çerçeve barkod/kodu ve cam markası/kaplaması kaydedilmelidir.
> **Kanıt (Doğrulandı — Tur 6):** "Optisyen... çerçeve ve cam seçip siparişi atölyeye düşürüyo."

### US-3
Bir cam kesim teknisyeni olarak, gözlük montajını tamamlayıp siparişi sisteme bildirmek için sipariş üzerindeki camı kesip montajı tamamlamak istiyorum.
Kabul Kriterleri:
- Cam kesim teknisyeni, sipariş üzerinde yalnızca cam ölçülerini ve çerçeve kodunu görmelidir.
- Teknisyen, montaj tamamlandığında siparişi 'hazır' olarak işaretlemelidir.
> **Kanıt (Doğrulandı — Tur 6):** "Atölyedeki teknisyen camı kesip çerçeveye takınca 'hazır' işaretliyo"

### US-4
Bir optisyen olarak, müşteriye gözlük hazır olduğunu bildirmek için gözlük hazır olduğunda müşteriye otomatik SMS göndermek istiyorum.
Kabul Kriterleri:
- Gözlük hazır olduğunda, sistem SMS servisi entegrasyonu ile müşteriye otomatik bildirim göndermelidir.
> **Kanıt (Doğrulandı — Tur 2, Tur 6):** "Müşteriye SMS gidiyo"

### US-5
Bir optisyen olarak, satış işlemini tamamlamak için müşteriden kalan tutarı tahsil edip gözlüğü teslim etmek istiyorum.
Kabul Kriterleri:
- Müşteri, gözlüğü teslim alırken ödeme ve stok kayıtları güncellenmelidir.
> **Kanıt (Doğrulandı — Tur 6):** "Gelip kalan ödemeyi yapıp gözlüğü teslim alıyo"

### US-6
Bir muhasebeci olarak, satış işlemlerini yasal olarak kayda almak için satış sonrası e-Arşiv fatura kesmek istiyorum.
Kabul Kriterleri:
- Sistem, satış sonrası e-Arşiv fatura oluşturmalı ve Mikro muhasebe sistemine aktarmalıdır.
> **Kanıt (Doğrulandı — Tur 12):** "Faturalar da e-Arşiv kesilip Mikro'ya aktarılmalı"

### US-7
Bir mağaza müdürü olarak, indirim yetkisini kullanmak için optisyenin uyguladığı indirim oranını kontrol etmek istiyorum.
Kabul Kriterleri:
- Optisyen, çerçeve üzerinde en fazla %10 indirim yapabilmelidir.
- Bu oranın üstündeki indirimler için mağaza müdürü onayı zorunludur.
> **Kanıt (Doğrulandı — Tur 10):** "Çerçevede optisyen en fazla yüzde 10 indirim yapabilir, üstü için müdür onayı lazım."

### US-8
Bir optisyen olarak, reçete verilerini doğru kaydetmek için sağ ve sol göz için detaylı ölçüleri kaydetmek istiyorum.
Kabul Kriterleri:
- Sistem, sağ ve sol göz için sferik, silindirik, aks ve PD ölçülerini ayrı ayrı tutmalıdır.
- Müşteri, TC kimlik no ve telefon bilgileri ile kayıt altına alınmalıdır.
> **Kanıt (Doğrulandı — Tur 8):** "Sağ ve sol göz için ayrı ayrı sferik, silindirik, aks ve odak mesafesi (PD) değerleri."

### US-9
Bir optisyen olarak, müşteri beklentilerini yönetmek için standart ve özel cam türlerine göre teslim sürelerini tanımlamak istiyorum.
Kabul Kriterleri:
- Standart stok camlar için teslim süresi 2 iş günü olarak ayarlanmalıdır.
- Özel üretim progresif camlar için teslim süresi 7 iş günü olarak ayarlanmalıdır.
> **Kanıt (Doğrulandı — Tur 14):** "standart stok camlar 2 iş günü, özel üretim progresif camlar 7 iş günüdür"

### US-10
Bir optisyen olarak, yasal uyumluluğu sağlamak için gözlük reçetelerini beş yıl boyunca güvenli bir şekilde arşivlemek istiyorum.
Kabul Kriterleri:
- Gözlük reçeteleri yasal zorunluluk gereği 5 yıl boyunca veri kaybı olmadan saklanmalıdır.
> **Kanıt (Doğrulandı — Tur 14):** "kanunen gözlük reçetelerini 5 yıl saklamak zorundayız, kesin silinmesin."

### US-11
Bir mağaza müdürü olarak, yoğun saatlerde kesintisiz operasyon sağlamak için cumartesi yoğunluğunda iki şubede eşzamanlı kasa ve stok işlemlerini takılmadan çalıştırmak istiyorum.
Kabul Kriterleri:
- İki şubede eşzamanlı kasa ve stok işlemleri cumartesi yoğunluğunda takılmadan çalışmalıdır.
> **Kanıt (Doğrulandı — Tur 16):** "Cumartesi günleri iki şubede birden yoğunluk oluyo, kasa ekranı takılmasın."

### US-12
Bir optisyen olarak, iki şube arasındaki ortak çerçeve stok düşümünü sağlamak için satın alınan çerçeveyi anlık olarak tüm şubelerin stoklarından düşmek istiyorum.
Kabul Kriterleri:
- 2 şubede bulunan çerçeve stoğu anlık olarak güncellenmelidir.
- Ortak atölye ve 2 şube arasındaki stok senkronizasyonu sağlanmalıdır.
> **Kanıt (Doğrulandı — Tur 2):** "Bir şubede satılan çerçeveyi öbür şube stokta sanıp müşteriye söz veriyo, çok sıkıntı çıkıyo."

## Gizli Gereksinimler
- **KVKK ve Kişisel Veri Güvenliği:** Müşteri TC kimlik no, telefon ve detaylı göz reçetesi gibi sağlık verileri KVKK gereği şifreli saklanmalı ve erişim kısıtlanmalıdır. *(Kural: `kvkk_hassas_veri`)*
- **Rol Bazlı Yetkilendirme (RBAC):** Atölye teknisyeninin müşteri TC no ve satış fiyatı gibi hassas ticari verileri görmesi kesinlikle engellenmelidir. *(Kural: `rbac_yetkilendirme`)*
- **Denetim Kaydı (Audit Log):** Optisyenin uyguladığı indirimler ve mağaza müdürünün verdiği onaylar, kim tarafından, ne zaman ve hangi değerle yapıldığı loglanmalıdır. *(Kural: `denetim_kaydi_audit`)*
- **Eşzamanlılık ve Çakışma Kontrolü:** İki şubede eşzamanlı stok ve kasa işlemleri yapılırken, çifte satış veya stok düşümü gibi veri çakışmaları engellenmelidir. *(Kural: `eszamanlilik_cakisma`)*
- **Yasal Belge Saklama ve Arşivleme:** Yasal zorunluluk gereği tüm gözlük reçeteleri, silinme riski olmadan 5 yıl boyunca sistemde saklanmalıdır. *(Kural: `yasal_saklama_arsiv`)*
- **Düzenli Yedekleme ve Felaket Kurtarma:** Tüm müşteri, reçete ve finansal kayıtları, veri kaybına karşı düzenli ve otomatik yedekleme mekanizması ile korunmalıdır. *(Kural: `yedekleme_kurtarma`)*
- **Dış Kullanıcı Erişim Güvenliği:** Müşteri, hasta veya veli gibi dış paydaşların sisteme erişimi (örneğin sipariş takibi veya onay linkleri aracılığıyla) yalnızca tekil, tahmin edilemez tokenlar, SMS/OTP veya güçlü parola politikaları ile korunmalıdır. *(Kural: `hesap_ve_link_guvenligi`)*
