## User Story Listesi

### US-1
Bir Müşteri olarak, sevkiyat talebi oluşturmak için telefon veya e-posta ile sevkiyat talebi göndermek istiyorum.
Kabul Kriterleri:
- Talep, müşteri tarafından sisteme iletilmelidir.
- Operasyon uzmanı bu talebi sisteme kaydetmelidir.

### US-2
Bir Operasyon Uzmanı olarak, sevkiyat kaydını oluşturmak için müşteri taleplerini sisteme işlemek istiyorum.
Kabul Kriterleri:
- Sevkiyat kaydı, müşteri talebi üzerinden açılmalıdır.
- Sevkiyat kaydı, ilgili operasyon uzmanı tarafından oluşturulmalıdır.

### US-3
Bir Dispeçer olarak, sevkiyat için uygun araç ve şoför atamak için sevkiyatı araç ve şoföre atamak istiyorum.
Kabul Kriterleri:
- Atama yapılırken aracın kapasitesi kontrol edilmelidir.
- Soğuk zincir gerektiren yükler sadece frigorifik araca atanmalıdır.

### US-4
Bir Depocu olarak, yükleme sürecini doğru kaydetmek için barkodlu kolileri okutarak araca yüklemek istiyorum.
Kabul Kriterleri:
- Her koli barkodu okutularak sisteme işlenmelidir.
- Eksik veya hasarlı koli durumları fotoğraf ile belgelenmelidir.

### US-5
Bir Şoför olarak, sevkiyatın durumunu anlık bildirmek için mobil uygulama üzerinden sevkiyat durumunu güncellemek istiyorum.
Kabul Kriterleri:
- Şoför, 'yola çıktım' ve 'teslim ettim' durumlarını telefondan işaretlemelidir.
- Araç konumu Mobiliz entegrasyonu ile alınmalıdır.

### US-6
Bir Müşteri olarak, sevkiyatın anlık konumunu takip etmek için web üzerinden sevkiyatın konumunu takip etmek istiyorum.
Kabul Kriterleri:
- Müşteri, kendisine özel takip linki ile aracı görebilmelidir.
- Takip, Mobiliz konum verileri üzerinden sağlanmalıdır.

### US-7
Bir Şoför olarak, teslimat sürecini tamamlamak için alıcıdan dijital imza almak istiyorum.
Kabul Kriterleri:
- Teslimat onayı, alıcının telefondan dijital imza ile yapılmalıdır.
- İrsaliye, fiziksel kâğıt yerine dijital olarak oluşturulmalıdır.

### US-8
Bir Şoför olarak, teslimat başarısızlığını yönetmek için teslimat denemesi yapıp durumu güncellemek istiyorum.
Kabul Kriterleri:
- Alıcı yoksa şoför en fazla iki kez daha deneme yapabilmelidir.
- İki deneme sonrası yük, sistem üzerinden depoya iade edilmelidir.

### US-9
Bir Sistem olarak, sevkiyat maliyetini hesaplamak için kilo, desi ve mesafeye göre fiyatlandırma yapmak istiyorum.
Kabul Kriterleri:
- Fiyatlandırma, sevkiyatın kilo, desi ve mesafesine göre yapılmalıdır.
- Anlaşmalı müşteriler için özel fiyat listesi uygulanmalıdır.

### US-10
Bir Yönetici olarak, operasyonel performansı izlemek için aylık performans raporları görüntülemek istiyorum.
Kabul Kriterleri:
- Raporlar; araç başına gelir, gecikmeli teslimat oranı ve hasar oranını içermelidir.
- Raporlar aylık bazda oluşturulmalıdır.

### US-11
Bir Satış Müdürü olarak, fiyatlandırma politikalarını yönetmek için fiyat listelerini güncellemek istiyorum.
Kabul Kriterleri:
- Fiyat listesi güncellemeleri sadece Satış Müdürü tarafından yapılabilmelidir.

### US-12
Bir Muhasebe Departmanı olarak, finansal kayıtları tutmak için aylık toplu faturaları oluşturup aktarmak istiyorum.
Kabul Kriterleri:
- Ay sonunda müşterilere toplu fatura kesilmelidir.
- Oluşturulan faturalar Mikro muhasebe programına aktarılmalıdır.

## Gizli Gereksinimler
- **Rol Bazlı Yetkilendirme (RBAC):** Ofis çalışanları (15 kişi), şoförler (60 kişi) ve Satış Müdürü gibi roller için yetki matrisi tanımlanmalı; örneğin, şoförler sadece kendi sevkiyatlarını görebilmelidir.
- **Çevrimdışı Çalışma ve Senkronizasyon:** Şoförlerin yol güzergâhında internet çekmediği durumlarda (Android cihazlar), teslimat ve durum güncellemelerini cihazda kaydetmesi ve bağlantı geldiğinde otomatik senkronize etmesi gerekmektedir.
- **Veri Bütünlüğü ve Çakışma Kontrolü:** Birden fazla kullanıcının (örneğin, operasyon uzmanı ve dispeçer) aynı sevkiyat kaydını eş zamanlı düzenlemesi durumunda veri çakışmalarını önleyecek mekanizma kurulmalıdır.
- **Denetim Kaydı (Audit Log):** Sevkiyat atamaları, fiyat listesi değişiklikleri ve teslimat durum güncellemeleri gibi kritik işlemlerin kim tarafından, ne zaman yapıldığı kayıt altına alınmalıdır.
- **Kişisel Veri Güvenliği ve KVKK:** Müşteri ve şoförlerin iletişim bilgileri (telefon, isim) KVKK gereği şifrelenerek saklanmalı ve yetkisiz erişime kapatılmalıdır.
- **Sistem Versiyonlama ve Geçmiş Takibi:** Fiyat listeleri ve operasyonel kurallar (örneğin, deneme sayısı) güncellendiğinde, eski versiyonların geçmişe dönük raporlama ve denetim amacıyla erişilebilir olması sağlanmalıdır.
