## User Story Listesi

### US-1
Bir operasyon uzmanı olarak, gelen talepleri sisteme hızlıca kaydedebilmek için yeni sevkiyat kaydı oluşturmak istiyorum.
Kabul Kriterleri:
- Sevkiyat kaydı oluşturulurken müşteri bilgileri, yük detayları (kilo, desi, tip) ve teslimat adresi alınmalıdır.
- Kayıt oluşturulduğunda sistem otomatik olarak bir takip numarası üretmelidir.

### US-2
Bir dispeçer olarak, uygun aracı ve şoförü hızlıca atayabilmek için araç kapasitesi, şoför uygunluğu ve yük tipine göre filtreleme yapmak istiyorum.
Kabul Kriterleri:
- Araç seçimi yapılırken kapasite bilgisi kontrol edilmelidir.
- Şoförün o günkü çalışma durumu sistem üzerinden kontrol edilmelidir.
- Soğuk zincir gerektiren yükler için sistem sadece "Frigorifik" araç seçeneğini aktif etmelidir.

### US-3
Bir depocu olarak, yükleme sırasında hata payını sıfıra indirmek için barkod okutarak koli yükleme işlemi yapmak istiyorum.
Kabul Kriterleri:
- Depocu barkod okuttuğunda ilgili koli sistemde "Yüklendi" olarak işaretlenmelidir.
- Eksik veya hasarlı koli tespit edildiğinde sistem fotoğraf çekme ekranını açmalıdır.
- Fotoğraf çekilen koli için sistemde "Hasarlı/Eksik" notu düşülmelidir.

### US-4
Bir müşteri olarak, gönderdiğim parselin nerede olduğunu görmek için dinamik bir takip linki üzerinden araç konumunu izlemek istiyorum.
Kabul Kriterleri:
- Müşteriye gönderilen link üzerinden sadece kendi sevkiyatına ait konum bilgisi görünmelidir.
- Konum verileri Mobiliz sisteminden çekilerek harita üzerinde gösterilmelidir.

### US-5
Bir şoför olarak, internetin zayıf olduğu bölgelerde operasyonu sürdürebilmek için "Yola Çıktım" ve "Teslim Ettim" gibi durum güncellemelerini yapmak istiyorum.
Kabul Kriterleri:
- Şoför "Yola Çıktım" butonuna bastığında durum güncellenmelidir.
- Şoför "Teslim Ettim" butonuna bastığında sistem alıcı imzasını ve teslimat saatini kaydetmelidir.
- İnternet kesintisi durumunda veriler yerel hafızada tutulmalı, bağlantı geldiğinde otomatik olarak senkronize edilmelidir.

### US-6
Bir alıcı olarak, kâğıt işleriyle uğraşmadan teslimat onayını vermek için telefonum üzerinden dijital imza atmak istiyorum.
Kabul Kriterleri:
- Alıcıya gönderilen link üzerinden dijital imza alanı açılmalıdır.
- İmza atıldığında teslimat durumu "Tamamlandı" olarak güncellenmelidir.

### US-7
Bir şoför olarak, teslim edilemeyen yükleri yönetebilmek için "Teslim Edilemedi" durumunu ve deneme sayısını takip etmek istiyorum.
Kabul Kriterleri:
- Teslimat başarısız olduğunda sistem "Deneme Sayısı"nı 1 artırmalıdır.
- Deneme sayısı 2'ye ulaştığında ve üçüncü denemede başarısızlık durumunda sistem otomatik olarak "Depoya İade" statüsünü tetiklemelidir.

### US-8
Bir satış müdürü olarak, müşterilere sunulan fiyatları yönetebilmek için özel fiyat listelerini düzenlemek istiyorum.
Kabul Kriterleri:
- Satış müdürü yetkisi olmayan kullanıcılar fiyat listelerini göremez veya değiştiremez.
- Anlaşmalı müşteriler için tanımlanan özel fiyatlar, fiyatlandırma motoru tarafından öncelikli olarak kullanılmalıdır.

### US-9
Bir muhasebe sorumlusu olarak, ay sonu işlemlerini hızlandırmak için müşterilere ait toplu faturaları Mikro muhasebe programına aktarmak istiyorum.
Kabul Kriterleri:
- Sistem, kilo, desi ve mesafe bazlı hesaplama yaparak toplu fatura oluşturmalıdır.
- Oluşturulan faturalar Mikro muhasebe programı ile entegre çalışarak aktarılmalıdır.

### US-10
Bir yönetici olarak, operasyonel verimliliği ölçebilmek için araç bazlı gelir, gecikme ve hasar oranlarını içeren aylık raporlar almak istiyorum.
Kabul Kriterleri:
- Raporlar aylık periyotlarla otomatik üretilmelidir.
- Raporlar; araç bazlı gelir, gecikmeli teslimat oranı ve hasar oranı metriklerini içermelidir.

## Gizli Gereksinimler
- **KVKK ve Veri Gizliliği:** Müşteri telefon numaraları, adresleri ve alıcı imzaları KVKK kapsamında korunmalı; sadece yetkili personel (operasyon, muhasebe) erişebilmelidir.
- **Çevrimdışı Çalışma (Offline Mode):** Şoförlerin internetin çekmediği bölgelerde çalışabildiği belirtildiği için, mobil uygulama "Store and Forward" (Kaydet ve İlet) mantığıyla çalışmalı, internet geldiğinde verileri sunucuya göndermelidir.
- **Yetkilendirme (RBAC):** Sistemde farklı kullanıcı rolleri (Operasyon, Dispeçer, Depocu, Şoför, Satış Müdürü, Yönetici) tanımlanmalı ve her rolün sadece kendi yetki alanındaki verilere erişimi olmalıdır.
- **Denetim Kaydı (Audit Log):** Fiyat listesi değişiklikleri ve sevkiyat durum güncellemeleri gibi kritik işlemlerin kim tarafından, ne zaman yapıldığı sistemde kayıt altına alınmalıdır.
- **Eşzamanlılık Kontrolü:** Bir araç aynı anda iki farklı sevkiyat için rezerve edilememeli, sistem çakışmaları önleyecek şekilde kilit mekanizmasına sahip olmalıdır.
- **Entegrasyon Standartları:** Mikro muhasebe programı ile yapılacak veri aktarımı için standart bir API veya dosya formatı (XML/JSON/Excel) belirlenmelidir.