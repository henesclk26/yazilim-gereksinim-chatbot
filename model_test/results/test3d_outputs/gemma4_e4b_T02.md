Harika. Bir kıdemli yazılım iş analisti olarak, bu dağınık operasyonları yapılandırılmış bir yazılım gereksinim setine dönüştüreceğim.

---

## User Story Listesi

### US-1
Bir operasyon uzmanı olarak, müşteri taleplerini (telefon veya e-posta ile gelen) sisteme kaydetmek için yeni bir sevkiyat kaydı oluşturmak istiyorum.
Kabul Kriterleri:
- Sevkiyat kaydı, müşteri talebi üzerinden sisteme girilebilmelidir.
- Sevkiyat kaydı, gerekli temel bilgileri (gönderici, alıcı, içerik vb.) içermelidir.

### US-2
Bir dispeçer olarak, sevkiyatı gerçekleştirebilmek için uygun bir araç ve şoför atayabilmek istiyorum.
Kabul Kriterleri:
- Araç ataması yapılırken aracın mevcut kapasitesi kontrol edilmelidir.
- Araç ataması yapılırken şoförün o gün çalışıp çalışmadığı kontrol edilmelidir.
- Soğuk zincir gerektiren yükler, yalnızca frigorifik araçlara atanabilmelidir.

### US-3
Bir depocu olarak, sevkiyat için gelen kolileri sisteme işlemek istiyorum.
Kabul Kriterleri:
- Depocu, gelen kolileri barkod okutarak sisteme işleyebilmelidir.
- Koliler üzerinde eksik veya hasarlı durumlar tespit edildiğinde, bu durumu belgelemek için fotoğraf ekleyebilmelidir.

### US-4
Bir şoför olarak, sevkiyatın durumunu güncelleyebilmek istiyorum.
Kabul Kriterleri:
- Şoför, mobil uygulama üzerinden sevkiyat için 'Yola Çıktım' durumunu işaretleyebilmelidir.
- Şoför, mobil uygulama üzerinden sevkiyat tamamlandığında 'Teslim Ettim' durumunu işaretleyebilmelidir.

### US-5
Bir alıcı olarak, sevkiyetimin anlık konumunu takip edebilmek istiyorum.
Kabul Kriterleri:
- Alıcı, kendisine özel bir takip linki üzerinden aracın güncel konumunu görebilmelidir.
- Araç konumu, mobiliz entegrasyonu ile alınmalıdır.

### US-6
Bir şoför olarak, teslimat sürecini dijital olarak tamamlamak istiyorum.
Kabul Kriterleri:
- Şoför, teslimat sırasında alıcıdan dijital imza alabilmelidir.
- Teslimat başarılı olduğunda, fiziksel irsaliye gereksiz hale gelmelidir.

### US-7
Bir şoför olarak, teslimat denemelerini yönetebilmek istiyorum.
Kabul Kriterleri:
- Şoför, teslimat başarısız olduğunda, belirlenen sayıda (iki kez) tekrar deneme yapabilmelidir.
- Belirtilen deneme sayısı sonunda teslimat yapılamazsa, sevkiyat otomatik olarak depoya iade edilmelidir.

### US-8
Bir müşteri olarak, sadece kendi gönderdiğim sevkiyatların durumunu görebilmek istiyorum.
Kabul Kriterleri:
- Müşteri girişi yapıldığında, sadece kendi adına oluşturulmuş sevkiyatlar listelenmelidir.

### US-9
Bir satış müdürü olarak, fiyatlandırma listelerini yönetebilmek istiyorum.
Kabul Kriterleri:
- Satış müdürü, yeni fiyat listeleri tanımlayabilmelidir.
- Satış müdürü, mevcut fiyat listelerini güncelleyebilmelidir.

### US-10
Bir operasyon yöneticisi olarak, sevkiyatların maliyet ve performansını analiz etmek istiyorum.
Kabul Kriterleri:
- Sistem, aylık bazda araç başına toplam geliri raporlayabilmelidir.
- Sistem, gecikmeli teslimat oranını hesaplayıp raporlayabilmelidir.
- Sistem, sevkiyatlar üzerindeki hasar oranını hesaplayıp raporlayabilmelidir.

### US-11
Bir muhasebe uzmanı olarak, sevkiyat verilerini finansal sisteme aktarmak istiyorum.
Kabul Kriterleri:
- Sistem, ay sonunda tamamlanan sevkiyat verilerini toplu olarak dış bir muhasebe programına aktarabilmelidir.
- Fatura kesimi, kilo, desi ve mesafeye dayalı fiyatlandırma kurallarına göre otomatik yapılabilmelidir.

## Gizli Gereksinimler
- **Yetkilendirme ve Rol Bazlı Erişim:** Sistem, 15 ofis çalışanı ve 60 şoför gibi farklı roller için detaylı yetkilendirme mekanizmasına sahip olmalıdır (Örn: Şoför sadece kendi sevkiyatını görebilir, Satış Müdürü fiyat listesini değiştirebilir).
- **Veri Bütünlüğü ve İzlenebilirlik (Audit Trail):** Sevkiyat, araç ataması, yükleme, teslimat gibi kritik adımlarda kimin ne zaman hangi işlemi yaptığı kayıt altına alınmalıdır (Denetim Kaydı).
- **Mobil Bağlantı Güvenilirliği:** Şoförlerin internet çekmeyen bölgelerde çalışabileceği göz önüne alındığında, mobil uygulama, çevrimdışı veri girişi yapabilmeli ve bağlantı geldiğinde bu verileri senkronize edebilmelidir.
- **Kişisel Veri Güvenliği (KVKK):** Şoför ve alıcıların kimlik bilgileri, iletişim bilgileri gibi kişisel veriler, yetkisiz erişime karşı şifrelenerek saklanmalıdır.
- **Veri Yedekleme ve Kurtarma:** Tüm operasyonel veriler (sevkiyat kayıtları, konum verileri, fatura bilgileri) düzenli olarak yedeklenmeli ve olası bir veri kaybında geri yüklenebilmelidir.
- **Eşzamanlı Kullanım Kontrolü:** Birden fazla dispeçerin aynı anda bir araca veya sevkiyata atama yapmaya çalışması durumunda veri çakışması önlenmelidir.