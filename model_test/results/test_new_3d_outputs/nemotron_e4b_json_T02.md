## User Story Listesi

### US-1
Bir müşteri olarak, sevkiyat talebi göndermek için telefon veya e-posta ile talep iletmek istiyorum.
Kabul Kriterleri:
- Talep, telefon veya e-posta ile iletilebilir.
- Operasyon uzmanı sevkiyat kaydını açar.

### US-2
Bir operasyon uzmanı olarak, sevkiyat kaydı açmak için müşteri talebini sisteme girmek istiyorum.
Kabul Kriterleri:
- Sevkiyat kaydı, müşteri talebi üzerinden oluşturulur.
- Dispeçer araç ve şoför ataması yapar.

### US-3
Bir dispeçer olarak, araç ve şoför ataması yapmak için araç kapasitesi ve şoför çalışma durumunu kontrol etmek istiyorum.
Kabul Kriterleri:
- Soğuk zincir yükleri sadece frigorifik araca atanabilir.
- Toplam 40 araç ve 3 depo bulunmaktadır.

### US-4
Bir depocu olarak, yükleme işlemini gerçekleştirmek için barkodlu kolileri okutarak araca yüklemek istiyorum.
Kabul Kriterleri:
- Yükleme sırasında eksik veya hasarlı koli fotoğrafı çekilebilir.
- İşlem 3 depoda gerçekleştirilir.

### US-5
Bir müşteri olarak, aracın konumunu takip etmek için takip linki üzerinden araç konumunu görmek istiyorum.
Kabul Kriterleri:
- Konum bilgisi Mobiliz entegrasyonu ile alınır.
- Müşteri sadece kendi sevkiyatlarını görebilir.

### US-6
Bir şoför olarak, sevkiyat durumunu güncellemek için telefondan 'yola çıktım' ve 'teslim ettim' durumlarını bildirmek istiyorum.
Kabul Kriterleri:
- Şoförler Android telefon kullanır.
- Teslimat denemesi en fazla iki kez daha yapılabilir.

### US-7
Bir alıcı olarak, teslimatı onaylamak için telefondan imza atmak istiyorum.
Kabul Kriterleri:
- Kâğıt irsaliye kalkar.
- Alıcı yoksa yük depoya iade edilir.

### US-8
Bir satış müdürü olarak, fiyat listesini yönetmek için özel fiyat listesini değiştirmek istiyorum.
Kabul Kriterleri:
- Fiyatlandırma kilo, desi ve mesafeye göre yapılır.
- Anlaşmalı müşteriler özel fiyat listesine sahiptir.

### US-9
Bir yönetim olarak, performans raporlarını görmek için aylık araç başına gelir, gecikmeli teslimat ve hasar oranı raporlarını incelemek istiyorum.
Kabul Kriterleri:
- Raporlar aylık olarak oluşturulur.
- Faturalandırma ay sonunda toplu olarak yapılır.

## Gizli Gereksinimler
- **KVKK ve Kişisel Veri Güvenliği:** Müşteri ve alıcı bilgileri (imza, iletişim) KVKK'ya uygun şifrelenmeli ve yetkisiz erişime kapatılmalıdır.
- **Rol Bazlı Yetkilendirme:** Müşteri sadece kendi sevkiyatlarını, Satış Müdürü sadece fiyat listesini değiştirebilmelidir; bu yetkiler kesinlikle ayrıştırılmalıdır.
- **Denetim Kaydı (Audit Log):** Tüm sevkiyat durumu değişiklikleri (yola çıkış, teslimat, iade) ve fiyat listesi değişiklikleri kim tarafından, ne zaman yapıldığı ile kayıt altına alınmalıdır.
- **Çevrimdışı Çalışma ve Senkronizasyon:** Şoförlerin internet çekmeyen güzergâhlarda 'yola çıktım'/'teslim ettim' gibi verileri kaydetmesi ve bağlantı geldiğinde Mobiliz/sistem ile otomatik senkronize etmesi gerekir.
- **Eşzamanlılık ve Çakışma Kontrolü:** Aynı anda birden fazla dispeçer veya operasyon uzmanı aynı sevkiyat kaydını düzenlemeye çalıştığında veri çakışması önlenmelidir.
- **Veri Bütünlüğü ve Entegrasyon Güvenliği:** Mikro muhasebe programına aktarılan fatura verilerinin (kilo, desi, mesafe bazlı) doğruluğu garanti edilmeli ve entegrasyon güvenli API'ler üzerinden yapılmalıdır.
