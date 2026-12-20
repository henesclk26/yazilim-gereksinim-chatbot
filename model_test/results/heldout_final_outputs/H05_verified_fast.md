# H05 — VERIFIED_FAST (optik ve gözlük mağazası (2 şubeli + ortak atölye)) | 65.46s

- Git: `ae36e95` | SHA-256: `83e39cc23eb6` | Story: 13 | Gizli: 7 | Bir Sistem Olarak: 0 | Kalan Totoloji: 0 | Eski Kural Temiz: True
- Doğrulanan Kanıt: 13/13 | Teyit Gerekli: 0 | Aktör Düzeltme (B5): 0 | Anlamsal Uyarı (B7): 0
- Kapsama: 6 → 0 (+5 story) | Tetikleyiciler: kvkk_hassas_veri, rbac_yetkilendirme, denetim_kaydi_audit, eszamanlilik_cakisma, yasal_saklama_arsiv, yedekleme_kurtarma, hesap_ve_link_guvenligi

## User Story Listesi

### US-1
Bir optisyen olarak, müşteri reçetesini sisteme kaydetmek için müşterinin ad soyad, TC kimlik no, telefon, doktor adı ve reçete tarihini girmek istiyorum.
Kabul Kriterleri:
- Optisyen, reçete bilgilerini sisteme girebilmelidir.
- Sistem, reçete tarihi 10 günü geçmişse optisyeni SGK geçersizliği konusunda uyarmalıdır.
> **Kanıt (Doğrulandı — Tur 8):** "Müşteri adı soyadı, TC kimlik no, telefon, doktor adı ve reçete tarihi."

### US-2
Bir optisyen olarak, SGK provizyonunu kontrol etmek için SGK Medula optik ekranı ile reçete provizyonunu sorgulamak istiyorum.
Kabul Kriterleri:
- Sistem, SGK Medula entegrasyonu ile provizyon sorgulamasını gerçekleştirmelidir.
> **Kanıt (Doğrulandı — Tur 6):** "Optisyen müşterinin reçetesini sisteme girip SGK provizyonunu sorguluyo"

### US-3
Bir optisyen olarak, gözlük siparişini oluşturmak için barkod okuyucu kullanarak çerçeve seçmek ve atölyeye sipariş düşmek istiyorum.
Kabul Kriterleri:
- Optisyen, barkod okuyucu ile çerçeve kodunu sisteme girebilmelidir.
- Sipariş, atölye cam kesim teknisyenine iletilmelidir.
> **Kanıt (Doğrulandı — Tur 6):** "Optisyen müşterinin reçetesini sisteme girip SGK provizyonunu sorguluyo, çerçeve ve cam seçip siparişi atölyeye düşürüyo."

### US-4
Bir cam kesim teknisyeni olarak, siparişi hazırlamak için camı kesmek ve montajı tamamlayıp siparişi hazır olarak işaretlemek istiyorum.
Kabul Kriterleri:
- Teknisyen, sipariş üzerindeki cam ölçülerini ve çerçeve kodunu görmelidir.
- Teknisyen, sipariş durumunu 'hazır' olarak güncelleyebilmelidir.
> **Kanıt (Doğrulandı — Tur 6):** "Atölyedeki teknisyen camı kesip çerçeveye takınca 'hazır' işaretliyo"

### US-5
Bir optisyen olarak, müşteriye teslimat bilgisini iletmek için gözlük hazır olduğunda müşteriye otomatik SMS göndermek istiyorum.
Kabul Kriterleri:
- Sistem, sipariş 'hazır' olduğunda SMS servisi aracılığıyla müşteriye bildirim göndermelidir.
> **Kanıt (Doğrulandı — Tur 6, Tur 12):** "Gözlük hazır olunca müşteriye SMS gidiyo"

### US-6
Bir optisyen olarak, satış işlemini tamamlamak için müşteriden kalan ödemeyi almak ve gözlüğü teslim etmek istiyorum.
Kabul Kriterleri:
- Optisyen, ödeme ve stok kayıtlarını sisteme girebilmelidir.
- Teslimat sonrası sistem, ilgili kaydı güncelleyebilmelidir.
> **Kanıt (Doğrulandı — Tur 6):** "Gelip kalan ödemeyi yapıp gözlüğü teslim alıyo"

### US-7
Bir muhasebeci olarak, finansal kayıtları tutmak için e-Arşiv fatura kesmek ve Mikro muhasebe sistemine aktarmak istiyorum.
Kabul Kriterleri:
- Sistem, e-Arşiv fatura oluşturma fonksiyonuna sahip olmalıdır.
- Oluşturulan fatura verileri Mikro muhasebe sistemine aktarılmalıdır.
> **Kanıt (Doğrulandı — Tur 12):** "Faturalar da e-Arşiv kesilip Mikro'ya aktarılmalı"

### US-8
Bir mağaza müdürü olarak, indirim yetkisini kullanmak için optisyenin uyguladığı %10 üzeri indirim taleplerini onaylamak istiyorum.
Kabul Kriterleri:
- Sistem, optisyenin %10 üzeri indirim taleplerini mağaza müdürüne iletmelidir.
- Mağaza müdürü, bu talepleri onaylayarak indirim uygulamasını sağlayabilmelidir.
> **Kanıt (Doğrulandı — Tur 10):** "Çerçevede optisyen en fazla yüzde 10 indirim yapabilir, üstü için müdür onayı lazım."

### US-9
Bir optisyen olarak, müşteri beklentilerini yönetmek için standart ve özel cam türlerine göre teslimat sürelerini tanımlamak istiyorum.
Kabul Kriterleri:
- Standart stok camlar için teslim süresi 2 iş günü olarak ayarlanmalıdır.
- Özel üretim progresif camlar için teslim süresi 7 iş günüdür.
> **Kanıt (Doğrulandı — Tur 14):** "standart stok camlar 2 iş günü, özel üretim progresif camlar 7 iş günüdür"

### US-10
Bir optisyen olarak, reçete kayıtlarını güvenle saklamak için gözlük reçetelerini 5 yıl boyunca silinmeden saklamak istiyorum.
Kabul Kriterleri:
- Gözlük reçeteleri yasal zorunluluk gereği 5 yıl boyunca silinmeden saklanmalıdır.
> **Kanıt (Doğrulandı — Tur 14):** "kanunen gözlük reçetelerini 5 yıl saklamak zorundayız, kesin silinmesin."

### US-11
Bir mağaza müdürü olarak, yoğun saatlerde kesintisiz operasyon sağlamak için cumartesi yoğunluğunda iki şubede eşzamanlı kasa ve stok işlemlerini takılmadan çalıştırmak istiyorum.
Kabul Kriterleri:
- İki şubede eşzamanlı kasa ve stok işlemleri takılmadan çalışmalıdır.
> **Kanıt (Doğrulandı — Tur 16):** "Cumartesi günleri iki şubede birden yoğunluk oluyo, kasa ekranı takılmasın."

### US-12
Bir optisyen olarak, iki şube arasındaki çerçeve stok durumunu anlık görmek için satılan çerçeve stoğunu diğer şubede otomatik düşmek istiyorum.
Kabul Kriterleri:
- 2 şubemiz ve arkada ortak bir cam kesim atölyemiz var.
- Her şubede 2 optisyen yani satış danışmanı var.
> **Kanıt (Doğrulandı — Tur 2):** "Bir şubede satılan çerçeveyi öbür şube stokta sanıp müşteriye söz veriyo, çok sıkıntı çıkıyo."

### US-13
Bir optisyen olarak, müşteri gözlük reçetesindeki tüm ölçüleri sisteme girmek için sağ ve sol göz için sferik, silindirik, aks ve odak mesafesi (PD) değerlerini kaydetmek istiyorum.
Kabul Kriterleri:
- Sağ ve sol göz için ayrı ayrı sferik, silindirik, aks ve odak mesafesi (PD) değerleri.
- Müşteri adı soyadı, TC kimlik no, telefon, doktor adı ve reçete tarihi.
> **Kanıt (Doğrulandı — Tur 8):** "Sağ ve sol göz için ayrı ayrı sferik, silindirik, aks ve odak mesafesi (PD) değerleri."

## Gizli Gereksinimler
- **Eşzamanlılık ve Çakışma Kontrolü:** İki şubede eşzamanlı kasa ve stok işlemlerinin veri çakışması yaşamadan çalışması sağlanmalıdır. *(Kural: `eszamanlilik_cakisma`)*
- **Rol Bazlı Yetkilendirme (RBAC):** Atölye teknisyeninin, müşteri TC kimliği ve satış fiyatı gibi hassas bilgileri görmesi engellenmelidir. *(Kural: `rbac_yetkilendirme`)*
- **Yasal Belge Saklama ve Arşivleme:** Gözlük reçeteleri, yasal zorunluluk gereği 5 yıl boyunca silinmeden saklanmalıdır. *(Kural: `yasal_saklama_arsiv`)*
- **KVKK ve Kişisel Veri Güvenliği:** Müşteri TC kimlik no ve telefon gibi kişisel veriler, KVKK gereği güvenli bir şekilde saklanmalıdır. *(Kural: `kvkk_hassas_veri`)*
- **Denetim Kaydı (Audit Log):** İndirim gibi kritik finansal değişiklikler, kim tarafından ve ne zaman yapıldığı bilgisiyle loglanmalıdır. *(Kural: `denetim_kaydi_audit`)*
- **Düzenli Yedekleme ve Veri Kurtarma:** Tüm müşteri ve stok kayıtları, veri kaybına karşı düzenli ve otomatik olarak yedeklenmelidir. *(Kural: `yedekleme_kurtarma`)*
- **Dış Kullanıcı Erişim Güvenliği:** Sisteme dışarıdan erişim sağlayan veya veri paylaşımı için oluşturulan bağlantılar, tahmin edilemez tekil belirteç, doğrulama kodu veya güvenli oturum politikaları ile korunmalıdır. *(Kural: `hesap_ve_link_guvenligi`)*
