# H05 — VERIFIED_DEEP (optik ve gözlük mağazası (2 şubeli + ortak atölye)) | 78.67s

- SHA-256: `a82ef1da8b23` | Story: 9 | Gizli: 7 | Bir Sistem Olarak: 0 | Kalan Totoloji: 0 | Eski Kural Temiz: True
- Doğrulanan Kanıt: 9/9 | Kapsama: 0 → 0 (+0 story) | Tetikleyiciler: kvkk_hassas_veri, rbac_yetkilendirme, denetim_kaydi_audit, eszamanlilik_cakisma, yasal_saklama_arsiv, yedekleme_kurtarma, hesap_ve_link_guvenligi

## User Story Listesi

### US-1
Bir optisyen olarak, SGK provizyon bilgisini alarak faturalandırma sürecini hızlandırmak için reçeteyi sisteme kaydetme ve SGK Medula üzerinden provizyon sorgulama istiyorum.
Kabul Kriterleri:
- SGK Medula entegrasyonu ile provizyon sorgulaması yapılabilmeli.
- Reçete tarihi 10 günü geçmişse sistem optisyeni SGK geçersizliği konusunda uyarmalı.
> **Kanıt (Doğrulandı — Tur 6):** "Optisyen müşterinin reçetesini sisteme girip SGK provizyonunu sorguluyo"

### US-2
Bir optisyen olarak, müşteriye uygun çerçeveyi seçip atölye siparişini oluşturmak için çerçeve barkodunu okutarak atölyeye sipariş düşürmek istiyorum.
Kabul Kriterleri:
- Çerçeve barkod okuyucu ile sisteme tanımlanmalı.
- Standart stok camlar için teslim süresi 2 iş günü olmalı.
> **Kanıt (Doğrulandı — Tur 6):** "çerçeve ve cam seçip siparişi atölyeye düşürüyo"

### US-3
Bir mağaza müdürü olarak, satışlarda belirlenen indirim limitini aşan talepleri onaylamak için optisyenin yaptığı indirim taleplerini inceleyip onaylamak istiyorum.
Kabul Kriterleri:
- Optisyen çerçevede en fazla yüzde 10 indirim yapabilmeli.
- Yüzde 10 üzeri indirimler mağaza müdürü onayı gerektirmeli.
> **Kanıt (Doğrulandı — Tur 10):** "Çerçevede optisyen en fazla yüzde 10 indirim yapabilir, üstü için müdür onayı lazım."

### US-4
Bir cam kesim teknisyeni olarak, sipariş edilen gözlüğü hazırlayıp müşteriye teslimata hazır hale getirmek için camı kesip montajı tamamladıktan sonra siparişi hazır işaretlemek istiyorum.
Kabul Kriterleri:
- Özel üretim progresif camlar için teslim süresi 7 iş günü olmalı.
- Atölye teknisyeni yalnızca cam ölçülerini ve çerçeve kodunu görmeli.
> **Kanıt (Doğrulandı — Tur 6):** "Atölyedeki teknisyen camı kesip çerçeveye takınca 'hazır' işaretliyo"

### US-5
Bir optisyen olarak, müşterinin reçete bilgilerini ve göz ölçülerini eksiksiz kaydetmek için müşterinin adını, TC kimlik numarasını ve tüm göz ölçülerini kaydetmek istiyorum.
Kabul Kriterleri:
- Müşteri ad soyad, TC kimlik no, telefon, doktor adı ve reçete tarihi kaydedilmeli.
- Sağ/sol göz sferik, silindirik, aks ve odak mesafesi (PD) ölçümleri tutulmalı.
> **Kanıt (Doğrulandı — Tur 8):** "Müşteri adı soyadı, TC kimlik no, telefon, doktor adı ve reçete tarihi. Sağ ve sol göz için ayrı ayrı sferik, silindirik, aks ve odak mesafesi (PD) değerleri."

### US-6
Bir mağaza müdürü olarak, şube operasyonlarındaki stok tutarsızlık riskini minimize etmek için iki şube arasındaki çerçeve stok seviyelerini gerçek zamanlı olarak güncellemek istiyorum.
Kabul Kriterleri:
- İki şube arasında anlık ortak çerçeve stok düşümü sağlanmalı.
- Cumartesi günlerinde iki şubede eşzamanlı kasa ve stok işlemleri takılmadan çalışmalı.
> **Kanıt (Doğrulandı — Tur 2):** "Bir şubede satılan çerçeveyi öbür şube stokta sanıp müşteriye söz veriyo, çok sıkıntı çıkıyo."

### US-7
Bir muhasebeci olarak, satış işlemlerini yasal mevzuata uygun şekilde faturalandırmak ve muhasebeleştirmek için e-Arşiv fatura kesip Mikro muhasebe sistemine aktarmak istiyorum.
Kabul Kriterleri:
- e-Arşiv fatura kesimi yapılmalı.
- Satış kayıtları Mikro muhasebe sistemine aktarılmalı.
> **Kanıt (Doğrulandı — Tur 12):** "faturalar da e-Arşiv kesilip Mikro'ya aktarılmalı."

### US-8
Bir optisyen olarak, müşteri memnuniyetini artırmak için gözlük hazır olduğunda müşteriye otomatik bildirim göndermek istiyorum.
Kabul Kriterleri:
- Gözlük hazır olduğunda müşteriye otomatik SMS gönderilmeli.
- Müşteri kalan ödemeyi yaparak gözlüğü teslim almalı.
> **Kanıt (Doğrulandı — Tur 12):** "gözlük hazır olunca otomatik SMS gitsin"

### US-9
Bir optisyen olarak, yasal zorunluluk gereği reçete kayıtlarını güvenli bir şekilde saklamak için gözlük reçetelerini yasal zorunluluk gereği 5 yıl boyunca silinmeden saklamak istiyorum.
Kabul Kriterleri:
- Gözlük reçeteleri yasal zorunluluk gereği 5 yıl boyunca silinmeden saklanmalı.
- Reçete kayıtları 5 yıl boyunca veri kaybı olmadan saklanmalı.
> **Kanıt (Doğrulandı — Tur 14):** "kanunen gözlük reçetelerini 5 yıl saklamak zorundayız, kesin silinmesin."

## Gizli Gereksinimler
- **Kişisel ve Hassas Veri Güvenliği (KVKK):** Müşterinin TC kimlik numarası, sağlık verileri (reçete, ölçümler) ve telefon bilgileri KVKK gereği şifrelenerek saklanmalı ve erişimi sıkı denetim altında tutulmalıdır. *(Kural: `kvkk_hassas_veri`)*
- **Rol Bazlı Erişim Kontrolü (RBAC):** Sistemdeki kullanıcı rolleri (Optisyen, Teknisyen, Müdür, Muhasebeci) arasında veri erişim sınırları kesin olarak ayrıştırılmalıdır. Örneğin, teknisyen satış fiyatı ve TC kimlik no gibi hassas verilere erişemez. *(Kural: `rbac_yetkilendirme`)*
- **Denetim Kaydı (Audit Log) Zorunluluğu:** Fiyat, indirim, reçete kaydı, teslimat ve onay gibi kritik işlemler kim tarafından, ne zaman ve hangi değerden hangi değere değiştirildiğine dair değiştirilemez loglanmalıdır. *(Kural: `denetim_kaydi_audit`)*
- **Eşzamanlılık ve Stok Çakışma Kontrolü:** İki şubede eşzamanlı stok düşümü ve kasa işlemleri yapılırken veri tabanı kilitlemeleri ile çifte rezervasyon veya veri çakışması engellenmelidir. *(Kural: `eszamanlilik_cakisma`)*
- **Yasal Belge Saklama ve Arşivleme:** Mevzuat gereği gözlük reçeteleri ve e-Arşiv faturaları, yasal süre boyunca silinmez ve güvenli bir şekilde arşivlenmelidir. *(Kural: `yasal_saklama_arsiv`)*
- **Düzenli Yedekleme ve Felaket Kurtarma:** Tüm operasyonel veriler (stok, müşteri, fatura, reçete) donanım arızası veya veri kaybına karşı düzenli ve otomatik olarak yedeklenmelidir. *(Kural: `yedekleme_kurtarma`)*
- **Dış Kullanıcı Erişim Güvenliği:** Müşteri, hasta veya veli gibi dış paydaşların sisteme erişimi (örneğin sipariş takibi veya onay linkleri aracılığıyla) yalnızca tekil, tahmin edilemez tokenlar, SMS/OTP veya güçlü parola politikaları ile korunmalıdır. *(Kural: `hesap_ve_link_guvenligi`)*
