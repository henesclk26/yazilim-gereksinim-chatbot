## User Story Listesi

### US-1
Bir operasyon uzmanı olarak, gelen müşteri taleplerini (telefon/e-posta) kaydetmek ve sevkiyat sürecini başlatmak için talep formu oluşturma özelliği istiyorum.
Kabul Kriterleri:
- Talep kaydı açılırken müşteri adı, adres, ürün türü ve öncelik seviyesi zorunlu alanlardır.
- Talep kaydedildiğinde otomatik olarak bir sevkiyat ID'si oluşturulur ve ilgili departmana bildirim gönderilir.

### US-2
Bir dispeçer olarak, mevcut araç kapasitesini, şoför çalışma durumunu ve yük türünü (soğuk zincir) dikkate alarak doğru araca ve şoföre atama yapmak istiyorum.
Kabul Kriterleri:
- Sistem, soğuk zincir gerektiren yükleri sadece frigorifik araçlara otomatik yönlendirir.
- Şoförün o gün çalışma durumu (çalışıyor/çalışmıyor) ve aracın mevcut doluluk oranı atama kriteri olarak kullanılır.

### US-3
Bir depocu olarak, yükleme sırasında barkod okuma, eksik/hasarlı koli tespiti ve fotoğraf kaydı yapmak istiyorum.
Kabul Kriterleri:
- Barkodlu koliler tarandığında sistem otomatik olarak sevkiyat listesine eklenir.
- Eksik veya hasarlı koli durumunda şoförün çektiği fotoğraf yüklenmeden işlem tamamlanamaz ve durum "hasarlı" olarak işaretlenir.

### US-4
Bir şoför olarak, yola çıkış ve teslimat anlarını kaydetmek için mobil uygulama üzerinden butonlara basarak durumu güncellemek istiyorum.
Kabul Kriterleri:
- Şoför, "Yola Çıktım" ve "Teslim Edildi" butonlarına bastığında konum verisi (GPS) otomatik olarak sisteme işlenir.
- Mobil uygulama, internet bağlantısı olmayan bölgelerde ofline modda çalışır ve bağlantı sağlandığında verileri yayar.

### US-5
Bir alıcı veya şoför olarak, teslimatta dijital imza atmak ve kâğıt irsaliyeden kurtulmak istiyorum.
Kabul Kriterleri:
- Alıcı mobil cihaz üzerinden dijital imza atarak teslimatı onaylar.
- İrsaliye fiziksel kağıda basılmaz; tüm işlem elektronik olarak arşivlenir.

### US-6
Bir şoför olarak, alıcı yoksa yükü iade etmek için tekrar deneme ve sonuç kaydı yapmak istiyorum.
Kabul Kriterleri:
- Alıcı yoksa sistem otomatik olarak ikinci ve üçüncü deneme uyarısı verir.
- İki kez başarısız denemeden sonra "Yük Depoya İade Edildi" işlemi zorunlu hale gelir ve sevkiyat durumu güncellenir.

### US-7
Bir satış müdürü olarak, anlaşmalı müşteriler için özel fiyat listelerini oluşturmak ve değiştirmek istiyorum.
Kabul Kriterleri:
- Fiyat listesi sadece "Satış Müdürü" rolüne sahip kullanıcılar tarafından düzenlenebilir.
- Değişiklikler onaylandıktan sonra ilgili sevkiyat hesaplamalarında anında yansır.

### US-8
Bir müşteri temsilcisi olarak, kendi sevkiyatlarını takip etmek ve konum bilgilerini görüntülemek istiyorum.
Kabul Kriterleri:
- Müşteri portalı sadece kendi ID'siyle oluşturulan sevkiyatları listeler.
- Diğer müşterilerin sevkiyat verileri erişilemezdir (veritabanı seviyesinde izole edilir).

### US-9
Bir yönetici olarak, aylık araç başına gelir, gecikmeli teslimat oranı ve hasar oranı raporlarını almak istiyorum.
Kabul Kriterleri:
- Raporlar periyodik olarak (ay sonu) otomatik olarak oluşturulur ve PDF/Excel formatında indirilebilir.
- Raporlar, seçili tarih aralığına göre filtreleme özelliği sunar.

### US-10
Bir muhasebe uzmanı olarak, ay sonunda kesilen faturaları Mikro Muhasebe programına aktarmak istiyorum.
Kabul Kriterleri:
- Sistem, fatura verilerini (müşteri, tutar, KDV, ürün kodları) standart formatla dışa aktarır.
- Aktarma işlemi sırasında veri bütünlüğü kontrolü yapılır ve hata varsa kullanıcıya bildirim gönderilir.

## Gizli Gereksinimler

- **Yetkilendirme ve Rol Yönetimi:** Sistemde "Operasyon Uzmanı", "Dispeçer", "Depocu", "Şoför", "Müşteri", "Satış Müdürü" gibi roller tanımlanmalı ve her rolün sadece kendi yetkisi dahilindeki verileri (örn. fiyat listesi düzenleme, müşteri görünürlüğü) görebilmesi sağlanmalıdır.
- **KVKK ve Kişisel Veri Güvenliği:** Şoför isimleri, telefon numaraları, müşteri adresleri ve konum verileri KVKK uyumlu şekilde şifrelenmeli; kişisel verilerin işlenmesi sadece yetkili personeller tarafından yapılmalı ve erişim logları tutulmalıdır.
- **Çevrimdışı Çalışma (Offline Mode):** Şoförlerin kullandığı Android cihazlar, tünel, otoyol veya kırsal bölgelerde internet çekmediği için uygulama yerel veritabanı kullanarak çalışmalı; bağlantı sağlandığında verileri otomatik senkronize etmelidir.
- **Denetim Kaydı (Audit Log):** Sevkiyat süreçlerindeki tüm kritik işlemler (talep açma, atama yapma, teslimat onayı, fiyat değişikliği) kim tarafından, ne zaman ve hangi IP adresinden yapıldığı sistemde saklanarak denetim izi oluşturulmalıdır.
- **Veri Arşivleme ve Yedekleme:** Günlük sevkiyat verileri, müşteri bilgileri ve finansal kayıtlar yasal süreler (örn. 10 yıl) boyunca arşivlenmeli; sistemsel hatalara karşı düzenli otomatik yedeklemeler alınmalıdır.
- **Konum Verisi Doğruluğu:** Mobil uygulama üzerinden alınan GPS konum verilerinin, araç hızı ve hareket durumu dikkate alınarak doğrulanması (spoofing koruması) sağlanmalı; sabit duran araçlar için konum güncellemesi otomatik olarak engellenmelidir.
- **Fiyatlandırma Motoru:** Fiyat hesaplama motoru, kütük (kilo), desi (boyut) ve mesafe verilerini dinamik olarak çarparak hem standart müşteriler hem de anlaşmalı müşteriler için özel fiyat listelerine göre doğru tutarı hesaplamalıdır.