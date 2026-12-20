## User Story Listesi

### US-1
Bir müşteri olarak, sevkiyat talebini kolayca oluşturmak için telefon veya e-posta üzerinden sevkiyat kaydını açabilmek istiyorum.
Kabul Kriterleri:
- Operasyon uzmanı, talep gönderiminden 1 dakika içinde sevkiyat kaydını oluşturmamalı.
- Sadece kendi sevkiyatlarını görebilen müşteriler için özel bir filtreleme özelliği kullanılmalı.

### US-2
Bir operasyon uzmanı olarak, doğru araç ve şoför atamasını yapmak için aracın kapasitesine, şoförün o gün çalışıp çalışmadığına ve soğuk zincir gereksinimine göre yükü dağıtabilmek istiyorum.
Kabul Kriterleri:
- Soğuk zincir gerektiren yükler sadece frigorifik araçlara atanmalı.
- Şoförün o gün çalışma durumu (çalışıyor/çalışmıyor) sisteme göre otomatik olarak kontrol edilmeli.

### US-3
Bir depocu olarak, yükleme sırasında eksiklikleri ve hasarları belgelemek için barkodlu kolileri okutup, sorun varsa fotoğrafını çekip yükü araca yükleyebilmek istiyorum.
Kabul Kriterleri:
- Eksik veya hasarlı koli tespit edildiğinde depocu otomatik olarak fotoğraf yükleme ekranına yönlendirilmeli.
- Barkod okuyucu ile kolinin sisteme kaydı 3 saniye içinde tamamlanmalı.

### US-4
Bir şoför olarak, sevkiyat sürecini takip etmek ve durumu güncellemek için Mobiliz uygulaması üzerinden yola çıkış, teslimat ve durum bildirimlerini yapabilmek istiyorum.
Kabul Kriterleri:
- Şoförler Android telefonlar kullanacak şekilde sistem uyumlu olmalı.
- Yol güzergâhında internet çekmeyen yerlerde çevrimdışı modda veriler tarayıcıya kaydedilmeli.

### US-5
Bir alıcı olarak, teslimat sırasında imza atmak ve yükü teslim almak için telefon üzerinden dijital imza atarak kâğıt irsaliyeyi ortadan kaldırmak istiyorum.
Kabul Kriterleri:
- Alıcı yoksa şoför sistem tarafından otomatik olarak 2 kez daha denemeli.
- İmza işlemi başarılı olursa yük depoya iade edilmeyeceği sisteme işaretlenmeli.

### US-6
Bir satış müdürü olarak, müşterilere özel fiyatlandırma sunmak için anlaşmalı müşterilerin özel fiyat listesini görüntüleyebilmek ve değiştirebilmek istiyorum.
Kabul Kriterleri:
- Fiyat listesi sadece satış müdürü tarafından değiştirilebilir.
- Özel fiyat listesi kilo, desi ve mesafe bazlı hesaplama formülüne göre otomatik uygulanmalı.

### US-7
Bir yönetim olarak, işletmenin performansını analiz etmek için araç başına gelir, gecikmeli teslimat oranı ve hasar oranı raporlarını aylık olarak görüntüleyebilmek istiyorum.
Kabul Kriterleri:
- Raporlar ay sonu otomatik olarak oluşturulmalı.
- Gecikmeli teslimat oranı %5'i geçerse yönetim panelinde uyarı verilmeli.

### US-8
Bir muhasebe olarak, müşterilere toplu fatura kesmek için ay sonunda müşteriye toplu fatura oluşturup Mikro muhasebe programına aktarabilmek istiyorum.
Kabul Kriterleri:
- Fatura oluşturma işlemi ay sonuna kadar 24 saat içinde tamamlanmalı.
- Mikro muhasebe programı ile entegrasyon, fatura numarası ve tutarı otomatik olarak aktarmalı.

## Gizli Gereksinimler
- **KVKK ve Kişisel Veri Güvenliği:** Müşterilerin kimlik bilgileri, şoförlerin kişisel verileri ve yükün içeriği KVKK'ya uygun şekilde şifrelenerek saklanmalı ve yalnızca yetkili kullanıcılar erişebilmelidir.
- **Rol Bazlı Yetkilendirme:** Sistemde müşteri, operasyon uzmanı, depocu, şoför, satış müdürü ve yönetim gibi roller için ayrı ayrı yetki matrisi tanımlanmalı ve kullanıcılar bu rolere göre erişim izni almalı.
- **Denetim Kaydı (Audit Log):** Tüm sevkiyat kayıtlarında, fiyat değişikliklerinde ve imza işlemlerinde kimin ne zaman ne işlem yaptığını kayıt eden detaylı bir denetim logu tutulmalı.
- **Çevrimdışı Mod ve Veri Bütünlüğü:** Şoförlerin Android telefonlarında internet kesintisi yaşandığında veriler tarayıcıya güvenli bir şekilde kaydedilmeli ve bağlantı sağlandığında sistemle senkronize edilmeli.
- **Versiyonlama ve Güncelleme Yönetimi:** Sistemdeki fiyat listeleri, yollar ve kurallar için versiyon kontrolü sağlanmalı; eski verilerin geçersiz kılınması veya geri çağrılması mümkün olmalı.
- **Hesap ve Link Güvenliği:** Müşteriler ve şoförler için hesap oluşturma, şifre sıfırlama ve takip linklerinin geçici kullanım süreleri ile güvenliğin sağlanması zorunludur.
