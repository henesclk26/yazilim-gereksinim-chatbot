# H05 — VERIFIED_DEEP (optik ve gözlük mağazası (2 şubeli + ortak atölye)) | 79.32s

- Git: `ae36e95` | SHA-256: `83e39cc23eb6` | Story: 12 | Gizli: 7 | Bir Sistem Olarak: 0 | Kalan Totoloji: 0 | Eski Kural Temiz: True
- Doğrulanan Kanıt: 12/12 | Teyit Gerekli: 0 | Aktör Düzeltme (B5): 0 | Anlamsal Uyarı (B7): 0
- Kapsama: 1 → 0 (+1 story) | Tetikleyiciler: kvkk_hassas_veri, rbac_yetkilendirme, denetim_kaydi_audit, eszamanlilik_cakisma, yasal_saklama_arsiv, yedekleme_kurtarma, hesap_ve_link_guvenligi

## User Story Listesi

### US-1
Bir optisyen olarak, SGK provizyonunu doğru ve hızlı bir şekilde öğrenmek için müşteri reçete verilerini sisteme işleyip SGK Medula üzerinden provizyon sorgulama istiyorum.
Kabul Kriterleri:
- Reçete bilgileri (ad, soyad, TC, doktor adı, reçete tarihi) eksiksiz kaydedilir.
- SGK Medula entegrasyonu ile provizyon sorgulaması anlık olarak yapılabilir.
> **Kanıt (Doğrulandı — Tur 6):** "Optisyen müşterinin reçetesini sisteme girip SGK provizyonunu sorguluyo"

### US-2
Bir optisyen olarak, şubeler arası stok senkronizasyonu ile çerçeve siparişi vermek için çerçeve barkodunu okutarak mevcut stok durumunu kontrol edip atölyeye sipariş düşmek istiyorum.
Kabul Kriterleri:
- İki şube arasındaki çerçeve stok düşümü anlık olarak gerçekleşir.
- Sipariş, barkod okuyucu ile çerçeve kodu üzerinden atölyeye iletilir.
> **Kanıt (Doğrulandı — Tur 2):** "Bir şubede satılan çerçeveyi öbür şube stokta sanıp müşteriye söz veriyo, çok sıkıntı çıkıyo."

### US-3
Bir optisyen olarak, satış fiyatı üzerinde yetkili indirimleri uygulamak için çerçeve fiyatı üzerinden en fazla yüzde 10 indirim yapıp, daha fazlası için müdür onayı almak istiyorum.
Kabul Kriterleri:
- Optisyenin yetkisi %10 indirim ile sınırlıdır.
- Yüzde 10 üzeri indirimler için mağaza müdürü onayı zorunludur.
> **Kanıt (Doğrulandı — Tur 10):** "Çerçevede optisyen en fazla yüzde 10 indirim yapabilir, üstü için müdür onayı lazım."

### US-4
Bir optisyen olarak, reçete geçerlilik süresini takip ederek yasal uyarı almak için reçete tarihi 10 günü geçmişse sistemden SGK geçersizliği uyarısı almak istiyorum.
Kabul Kriterleri:
- Reçete tarihi 10 günü geçtiğinde sistem uyarı verir.
- Uyarı, optisyenin reçete girişi sırasında görünür.
> **Kanıt (Doğrulandı — Tur 10):** "Reçete tarihi 10 günü geçmişse SGK kabul etmediği için sistem optisyeni uyarsın."

### US-5
Bir cam kesim teknisyeni olarak, sipariş edilen gözlük camını hazırlayıp siparişi tamamlamak için sipariş edilen çerçeve kodunu ve cam ölçülerini kullanarak camı kesip montajı tamamlamak istiyorum.
Kabul Kriterleri:
- Teknisyen, sadece cam ölçülerini ve çerçeve kodunu görür.
- Montaj tamamlandığında sipariş 'hazır' olarak işaretlenir.
> **Kanıt (Doğrulandı — Tur 6, Tur 16):** "Atölye teknisyeni sadece cam ölçülerini ve çerçeve kodunu görsün"

### US-6
Bir muhasebeci olarak, satış işlemlerini yasal mevzuata uygun faturalandırmak için satış sonrası e-Arşiv fatura kesip Mikro muhasebe sistemine aktarmak istiyorum.
Kabul Kriterleri:
- E-Arşiv fatura kesimi gerçekleştirilir.
- Muhasebe verileri Mikro muhasebe sistemine aktarılır.
> **Kanıt (Doğrulandı — Tur 12):** "Faturalar da e-Arşiv kesilip Mikro'ya aktarılsın."

### US-7
Bir optisyen olarak, müşteriye gözlük hazır olduğunu bildirmek için gözlük hazır olduğunda müşteriye otomatik SMS ile bilgi almak istiyorum.
Kabul Kriterleri:
- Gözlük hazır olduğunda SMS servisi tetiklenir.
- SMS, müşterinin telefon numarasına gönderilir.
> **Kanıt (Doğrulandı — Tur 6, Tur 12):** "Gözlük hazır olunca müşteriye SMS gidiyo"

### US-8
Bir optisyen olarak, satış işlemini tamamlamak için müşteriden ödemeyi tahsil edip gözlüğü teslim etmek istiyorum.
Kabul Kriterleri:
- Ödeme ve stok kayıtları güncellenir.
- Teslimat sonrası reçete verileri yasal zorunluluk gereği saklanır.
> **Kanıt (Doğrulandı — Tur 6):** "Gelip kalan ödemeyi yapıp gözlüğü teslim alıyo."

### US-9
Bir optisyen olarak, müşteri ve reçete verilerini güvenli bir şekilde kaydetmek için müşteri ad soyad, TC kimlik no, telefon, reçete detayları ve ölçüleri sisteme girmek istiyorum.
Kabul Kriterleri:
- Sağ/sol göz için sferik, silindirik, aks ve PD ölçüleri kaydedilir.
- Çerçeve barkod/kodu ve cam markası/kaplaması verileri tutulur.
> **Kanıt (Doğrulandı — Tur 8):** "Müşteri adı soyadı, TC kimlik no, telefon, doktor adı ve reçete tarihi."

### US-10
Bir optisyen olarak, yasal zorunluluk gereği reçeteleri arşivlemek için müşteri reçetelerini yasal zorunluluk gereği 5 yıl boyunca silinmeden saklamak istiyorum.
Kabul Kriterleri:
- Reçete kayıtları 5 yıl boyunca silinmeden saklanır.
- Veri saklama süresi yasal mevzuata uygun olarak belirlenir.
> **Kanıt (Doğrulandı — Tur 14):** "Kanunen gözlük reçetelerini 5 yıl saklamak zorundayız, kesin silinmesin."

### US-11
Bir mağaza müdürü olarak, yoğun saatlerde şubeler arası işlemlerin aksamasını engellemek için iki şubede eşzamanlı kasa ve stok işlemlerini veri çakışması olmadan yönetmek istiyorum.
Kabul Kriterleri:
- Cumartesi yoğunluğunda iki şubede eşzamanlı işlem yapılabilir.
- Stok ve kasa işlemlerinde veri çakışması engellenir.
> **Kanıt (Doğrulandı — Tur 16):** "Ya aynı şeyleri sorup durma iki şube stoğu anlık düşsün dedim ya baştan!"

### US-12
Bir optisyen olarak, müşteri beklentilerini yönetmek için standart ve özel cam türlerine göre teslimat sürelerini tanımlamak istiyorum.
Kabul Kriterleri:
- Standart stok camlar için teslimat süresi 2 iş günü olmalıdır.
- Özel üretim progresif camlar için teslimat süresi 7 iş günüdür.
> **Kanıt (Doğrulandı — Tur 14):** "standart stok camlar 2 iş günü, özel üretim progresif camlar 7 iş günüdür"

## Gizli Gereksinimler
- **Kişisel ve Hassas Veri Güvenliği:** Müşterinin TC kimlik numarası, telefon ve detaylı reçete bilgileri KVKK gereği şifreli saklanmalı ve yetkisiz erişime karşı korunmalıdır. *(Kural: `kvkk_hassas_veri`)*
- **Rol Bazlı Erişim Kontrolü:** Atölye teknisyeninin, müşteri TC kimlik numarası ve satış fiyatı gibi hassas ticari verileri görmesi engellenerek, sadece iş akışına gerekli olan ölçü ve kodlara erişimi sağlanmalıdır. *(Kural: `rbac_yetkilendirme`)*
- **Kritik İşlem Denetim Kaydı:** Optisyenin uyguladığı indirimler, reçete girişleri ve gözlük teslimat gibi kritik süreçlerde kimin, ne zaman ve hangi değeri değiştirdiğine dair değiştirilemez log tutulmalıdır. *(Kural: `denetim_kaydi_audit`)*
- **Eşzamanlı İşlem Güvenliği:** İki şubede aynı anda stok düşümü veya kasa işlemi yapılırken veri çakışması yaşanmaması için veritabanı kilitleme mekanizmaları kullanılmalıdır. *(Kural: `eszamanlilik_cakisma`)*
- **Mevzuata Uygun Arşivleme:** Yasal zorunluluk gereği gözlük reçeteleri ve e-Arşiv faturaları, ilgili mevzuatın öngördüğü süre boyunca silinmeden güvenli bir şekilde saklanmalıdır. *(Kural: `yasal_saklama_arsiv`)*
- **Veri Bütünlüğü ve Felaket Kurtarma:** Müşteri, stok ve fatura gibi kritik iş verileri, donanım arızası veya veri kaybına karşı düzenli ve otomatik yedekleme mekanizminden korunmalıdır. *(Kural: `yedekleme_kurtarma`)*
- **Dış Kullanıcı Erişim Güvenliği:** Sisteme dışarıdan erişim sağlayan veya veri paylaşımı için oluşturulan bağlantılar, tahmin edilemez tekil belirteç, doğrulama kodu veya güvenli oturum politikaları ile korunmalıdır. *(Kural: `hesap_ve_link_guvenligi`)*
