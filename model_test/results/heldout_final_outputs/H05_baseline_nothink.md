# H05 — BASELINE_NOTHINK (optik ve gözlük mağazası (2 şubeli + ortak atölye)) | 30.98s

- Git: `pre-git` | SHA-256: `a82ef1da8b23` | Story: 11 | Gizli: 6 | Bir Sistem Olarak: 1 | Kalan Totoloji: 1 | Eski Kural Temiz: False

## User Story Listesi

### US-1
Bir Optisyen olarak, müşteri gözlük reçetesini sisteme girmek için müşteri bilgilerini ve reçete detaylarını kaydetmek istiyorum.
Kabul Kriterleri:
- Müşteri adı, soyadı, TC kimlik no, telefon, doktor adı ve reçete tarihi girilebilmeli.
- Sağ ve sol göz için sferik, silindirik, aks ve odak mesafesi (PD) değerleri ayrı ayrı kaydedilebilmeli.

### US-2
Bir Optisyen olarak, SGK provizyonunu sorgulamak için müşteri reçetesi ile SGK Medula optik ekranı üzerinden provizyon sorgulaması yapabilmek istiyorum.
Kabul Kriterleri:
- SGK Medula entegrasyonu ile reçete ve provizyon verisi aktarılabilmeli.

### US-3
Bir Optisyen olarak, siparişi oluşturmak için seçilen çerçeve ve cam bilgilerini sisteme girerek atölyeye sipariş göndermek istiyorum.
Kabul Kriterleri:
- Seçilen çerçeve kodu ve cam markası/kaplaması siparişe dahil edilmeli.
- Sipariş, atölye sistemine düşürülmelidir.

### US-4
Bir Atölye Teknisyeni olarak, siparişi tamamlamak için camı kesip çerçeveye takma işlemini gerçekleştirmek istiyorum.
Kabul Kriterleri:
- Teknisyen sadece cam ölçülerini ve çerçeve kodunu görmelidir.
- İşlem tamamlandığında sipariş durumu 'hazır' olarak işaretlenmelidir.

### US-5
Bir Müşteri olarak, gözlüğünü teslim almak için gözlük hazır olduğunda otomatik SMS bildirimi almak istiyorum.
Kabul Kriterleri:
- Atölye tarafından 'hazır' işaretlendiğinde müşteriye otomatik SMS gönderilmelidir.
- Müşteri gelip kalan ödemeyi yapabilmelidir.

### US-6
Bir Optisyen olarak, stok durumunu kontrol etmek için tüm şubelerin çerçeve stok durumunu anlık olarak görebilmek istiyorum.
Kabul Kriterleri:
- Bir şubede satılan çerçeve, diğer şubelerin stoklarında otomatik olarak düşmelidir.
- Çerçeve stok takibi Excel yerine sistem üzerinden yapılmalıdır.

### US-7
Bir Optisyen olarak, indirim uygulamak için seçilen çerçeve üzerinde indirim yapabilmek istiyorum.
Kabul Kriterleri:
- Optisyen standart olarak en fazla %10 indirim uygulayabilmelidir.
- Bu oranın üstündeki indirimler için mağaza müdürünün onayı alınmalıdır.

### US-8
Bir Mağaza Müdürü olarak, belirli koşullarda indirim onaylamak için optisyenin uyguladığı %10 üzeri indirim taleplerini onaylayabilmek istiyorum.
Kabul Kriterleri:
- İndirim talebi, sistem üzerinden müdür onayı ile onaylanmalıdır.

### US-9
Bir Optisyen olarak, reçete geçerliliğini kontrol etmek için reçete tarihi üzerinden sistem uyarı alabilmek istiyorum.
Kabul Kriterleri:
- Reçete tarihi 10 günü geçmişse sistem optisyeni uyarmalıdır.
- Standart teslim süresi 3 iş günü olarak belirlenmelidir.

### US-10
Bir Sistem olarak, teslimat süresini belirlemek için sipariş türüne göre farklı teslimat süreleri uygulamak istiyorum.
Kabul Kriterleri:
- Standart stok camlar için teslimat süresi 2 iş günü olmalıdır.
- Özel üretim progresif camlar için teslimat süresi 7 iş günü olmalıdır.

### US-11
Bir Muhasebeci olarak, finansal kayıt tutmak için satış faturalarını e-Arşiv olarak kesip Mikro sistemine aktarmak istiyorum.
Kabul Kriterleri:
- Tüm satışlar için e-Arşiv fatura oluşturulmalıdır.
- Oluşturulan faturalar Mikro muhasebe sistemine aktarılmalıdır.

## Gizli Gereksinimler
- **Performans ve Ölçeklenebilirlik:** Cumartesi günleri iki şubede aynı anda yoğunluk yaşansa bile kasa ekranlarında performans düşüşü veya takılma yaşanmamalıdır. *(Kural: `baseline_serbest`)*
- **Veri Bütünlüğü ve Senkronizasyon:** Şubeler arası stok güncellemeleri (satış/iade) anlık ve tutarlı bir şekilde senkronize edilmelidir. *(Kural: `baseline_serbest`)*
- **Yasal Uyumluluk (Arşivleme):** Kanunen zorunlu olan gözlük reçeteleri, silinme talebi olsa dahi en az 5 yıl boyunca güvenli bir şekilde saklanmalıdır. *(Kural: `baseline_serbest`)*
- **Güvenlik ve Yetkilendirme (RBAC):** Atölye teknisyenlerinin, müşteri gizliliğini korumak adına TC kimlik numarası ve satış fiyatı gibi hassas ticari verileri görmesi kesinlikle engellenmelidir. *(Kural: `baseline_serbest`)*
- **Entegrasyon Güvenilirliği:** SGK Medula entegrasyonunda kesinti veya veri aktarım hatası durumunda, bu durumun ilgili optisyene anlık olarak bildirilmesi gerekir. *(Kural: `baseline_serbest`)*
- **Kullanıcı Deneyimi (UX) ve Hız:** Optisyenlerin reçete giriş ve sipariş verme süreçleri, mevcut manuel (klasör/Excel) yöntemlerine kıyasla minimum tıklama ve maksimum hızda tamamlanmalıdır. *(Kural: `baseline_serbest`)*
