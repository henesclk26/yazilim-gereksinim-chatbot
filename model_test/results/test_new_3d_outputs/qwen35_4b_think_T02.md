## User Story Listesi

### US-1
Bir operasyon uzmanı olarak, müşteri talebini telefon veya e-posta ile alıp sisteme kaydettiği için sevkiyat kaydı oluşturmak istiyorum.
Kabul Kriterleri:
- Talep bilgisi (müşteri, ürün, miktar) otomatik olarak sevkiyat kaydı oluşturur.
- Kayıt oluşturulduğunda sistem operasyon uzmanına onay talebi bildirir.

### US-2
Bir dispeçer olarak, yükün özelliklerine göre doğru araç ve şoförü atamak için rezervasyonu kontrol etmek istiyorum.
Kabul Kriterleri:
- Aracın kapasitesi, şoförün o gün çalışma durumu ve soğuk zincir gereksinimi (frigorifik) filtreleme yapılır.
- Uygun eşleşme bulunamazsa dispeçer manuel olarak araç/şoför ataması yapar.

### US-3
Bir depocu olarak, barkodlu kolileri okutup yükü kontrol etmek ve hasarı belgelemek istiyorum.
Kabul Kriterleri:
- Barkod okutma işlemi yükleme kaydını günceller.
- Eksik veya hasarlı koli tespit edildiğinde fotoğraf çekimi zorunludur ve kayıtta saklanır.

### US-4
Bir şoför olarak, araç konumunu takip etmek ve seyahat durumunu güncellemek istiyorum.
Kabul Kriterleri:
- Araç konumu Mobiliz uygulamasından otomatik olarak sisteme aktarılır.
- Şoför "Yola Çıktım" ve "Teslim Ettim" tuşlarını kullanarak durumu güncelleyebilir.

### US-5
Bir alıcı veya şoför olarak, teslimat sırasında dijital imza atmak ve yükü iade işlemi başlatmak istiyorum.
Kabul Kriterleri:
- Alıcı telefon üzerinden dijital imza atarsa kâğıt irsaliye sistemi devre dışı kalır.
- Alıcı yoksa şoför iki kez deneme yapar, başarısız olursa yük depoya iade edilir.

### US-6
Bir müşteri olarak, kendi sevkiyatlarını takip etmek ve konum bilgilerini görüntülemek istiyorum.
Kabul Kriterleri:
- Müşteri sadece kendi sevkiyatlarını görebilir.
- Araç konumu müşteriye özel bir takip linki üzerinden sunulur.

### US-7
Bir satış müdürü olarak, anlaşmalı müşteriler için özel fiyat listesi oluşturup güncellemek istiyorum.
Kabul Kriterleri:
- Fiyat listesi sadece satış müdürü tarafından değiştirilebilir.
- Güncellenen fiyatlar ilgili müşterilerin sevkiyatlarında otomatik olarak uygulanır.

### US-8
Bir yönetim yetkili olarak, işletme performansını ölçmek için raporları görüntülemek istiyorum.
Kabul Kriterleri:
- Araç başına gelir, gecikmeli teslimat oranı ve hasar oranı aylık olarak raporlanır.
- Raporlar yönetici panelinde erişilebilir durumda tutulur.

## Gizli Gereksinimler

- **KVKK ve Veri Güvenliği:** Müşteri bilgileri, kimlik numarası ve telefon numaraları gibi kişisel veriler KVKK uyumlu şekilde şifrelenmeli ve yalnızca yetkili kullanıcılar tarafından erişilebilmelidir.
- **Çevrimdışı Çalışma (Offline Mode):** Şoförlerin Android cihazları kullanması ve yol güzergahında internetin kesilmesi nedeniyle, sistemde veri girişini yapabilmek için çevrimdışı mod desteği sağlanmalıdır.
- **Denetim Kaydı:** Tüm yapılan işlemler (fiyat değişikliği, sevkiyat oluşturma, imza atma) kimlik bilgisiyle birlikte log olarak kaydedilmeli ve değiştirilemez şekilde saklanmalıdır.
- **Eşzamanlı Kullanım:** 60 şoför ve ofis çalışanlarının aynı anda sistemde aktif olması durumunda veritabanı çakışmalarına karşı güvenli kilitleme mekanizması bulunmalıdır.
- **Veri Yedekleme:** Sevkiyat, müşteri ve araç gibi kritik işlemler düzenli olarak yedeklenmeli ve veri kaybı durumunda geri dönüş sağlanabilmelidir.