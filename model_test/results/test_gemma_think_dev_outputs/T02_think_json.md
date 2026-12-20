# T02 — gemma4_e4b_think_json (warm=49.09s, think_chars=4376)

## User Story Listesi

### US-1
Bir Operasyon Uzmanı olarak, müşteri taleplerini sisteme kaydetmek için telefon veya e-posta ile gelen sevkiyat talebini sisteme girmek istiyorum.
Kabul Kriterleri:
- Sevkiyat kaydı, müşteri talebi üzerinden oluşturulmalıdır.
- Sevkiyat kaydı, operasyon uzmanı tarafından açılmalıdır.

### US-2
Bir Dispeçer olarak, sevkiyatı uygun araç ve şoföre atamak için sevkiyatı araç ve şoföre atama istiyorum.
Kabul Kriterleri:
- Atama yapılırken aracın kapasitesi kontrol edilmelidir.
- Soğuk zincir gerektiren yükler sadece frigorifik araca atanmalıdır.

### US-3
Bir Depocu olarak, yükleme sürecini doğru kaydetmek için barkodlu kolileri okutarak araca yüklemek istiyorum.
Kabul Kriterleri:
- Depocu, eksik veya hasarlı koli durumunda fotoğraf çekmelidir.
- Yükleme işlemi, barkod okutma ile doğrulanmalıdır.

### US-4
Bir Şoför olarak, sevkiyatın durumunu anlık bildirmek için mobil uygulama üzerinden sevkiyat durumunu güncellemek istiyorum.
Kabul Kriterleri:
- Şoför, 'yola çıktım' ve 'teslim ettim' durumlarını telefondan işaretlemelidir.
- Şoför, Mobiliz entegrasyonu ile konum bilgisini sisteme aktarmalıdır.

### US-5
Bir Müşteri olarak, sevkiyatının anlık konumunu takip etmek için sevkiyat takip linki üzerinden aracı görebilmek istiyorum.
Kabul Kriterleri:
- Müşteri, kendi sevkiyatlarına ait takip linkini kullanmalıdır.
- Takip linki, aracın Mobiliz konum verisini göstermelidir.

### US-6
Bir Alıcı olarak, teslimatı dijital olarak onaylamak için teslimat sırasında telefondan imza vermek istiyorum.
Kabul Kriterleri:
- Teslimat onayı, alıcının telefonundan dijital imza ile yapılmalıdır.
- İrsaliye, kağıt yerine dijital olarak oluşturulmalıdır.

### US-7
Bir Şoför olarak, teslimat başarısızlığını yönetmek için teslimat denemesi yapıp başarısız olursa iade sürecini başlatmak istiyorum.
Kabul Kriterleri:
- Şoför, alıcı yoksa toplam iki kez daha teslimat denemesi yapmalıdır.
- İkinci denemeden sonra yük otomatik olarak depoya iade edilmelidir.

### US-8
Bir Satış Müdürü olarak, fiyatlandırma kurallarını yönetmek için fiyat listelerini değiştirebilmek istiyorum.
Kabul Kriterleri:
- Fiyatlandırma, kilo, desi ve mesafeye göre hesaplanmalıdır.
- Anlaşmalı müşteriler için özel fiyat listeleri tanımlanabilmelidir.

### US-9
Bir Yönetici olarak, operasyonel performansı ölçmek için aylık performans raporlarını görüntülemek istiyorum.
Kabul Kriterleri:
- Raporlar; araç başına gelir, gecikmeli teslimat oranı ve hasar oranını içermelidir.
- Raporlar aylık periyotlarla oluşturulmalıdır.

### US-10
Bir Müşteri olarak, görünürlüğü kısıtlamak için sadece kendi sevkiyatlarını görebilmek istiyorum.
Kabul Kriterleri:
- Müşteri, sistemdeki tüm sevkiyatları değil, sadece kendi sevkiyatlarını görmelidir.

### US-11
Bir Sistem olarak, finansal süreçleri otomatikleştirmek için aylık faturaları muhasebe programına aktarmak istiyorum.
Kabul Kriterleri:
- Ay sonunda müşterilere toplu fatura kesilmelidir.
- Fatura verileri Mikro muhasebe programına aktarılmalıdır.

## Gizli Gereksinimler
- **KVKK ve Kişisel Veri Güvenliği:** Müşteri ve alıcıların isim, adres, telefon gibi kişisel verileri KVKK standartlarına uygun olarak şifrelenmeli ve yetkisiz erişime kapatılmalıdır.
- **Rol Bazlı Yetkilendirme (RBAC):** Operasyon Uzmanı, Dispeçer, Şoför, Satış Müdürü ve Müşteri rolleri arasında veri erişimi ve işlem yetkileri kesinlikle ayrılmalıdır.
- **Denetim Kaydı (Audit Log):** Sevkiyat durumu, araç ataması, fiyat değişikliği ve teslimat onayı gibi kritik tüm işlemlerin kim tarafından, ne zaman yapıldığı kayıt altına alınmalıdır.
- **Çevrimdışı Çalışma Yeteneği:** Şoförlerin yol güzergâhında internet çekmeyen bölgelerde sevkiyat durumlarını (teslim edildi/yola çıktım) kaydedebilmesi ve bağlantı geldiğinde senkronize edebilmesi gerekmektedir.
- **Eşzamanlılık ve Çakışma Kontrolü:** Birden fazla depodan veya şoförden aynı anda yapılan sevkiyat güncellemelerinde veri çakışmalarını önleyecek mekanizmalar kurulmalıdır.
- **Veri Bütünlüğü ve Yedekleme:** Sevkiyat, fiyat listesi ve müşteri verileri gibi kritik iş verileri, olası sistem arızalarına karşı düzenli ve otomatik yedekleme mekanizması ile korunmalıdır.

