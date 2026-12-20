## User Story Listesi

### US-1
Bir müşteri olarak, sevkiyat talebini hızlıca oluşturmak için telefon veya e-posta ile gelen talepleri operasyon uzmanının sisteme kaydetmesi istiyorum.
Kabul Kriterleri:
- Operasyon uzmanı, müşteri taleplerini manuel olarak sevkiyat kaydına dönüştürür.
- Kayıt sırasında talep kanalı (telefon/e-posta) bilgisi saklanır.

### US-2
Bir dispeçer olarak, doğru araca ve şoföre sevkiyat atamak için aracın kapasitesine ve şoförün çalışma durumuna göre otomatik öneri sunmak istiyorum.
Kabul Kriterleri:
- Sistem, soğuk zincir gerektiren yükleri sadece frigorifik araçlara yönlendirir.
- Şoförün o gün çalışıp çalışmadığına göre atama engellenir.

### US-3
Bir depocu olarak, yüklemeyi doğru ve hasarsız tamamlamak için barkodlu kolileri okuyup eksiklikleri fotoğraflayarak kaydetmek istiyorum.
Kabul Kriterleri:
- Barkod okuma işlemi araca yükleme işlemini başlatır.
- Eksik veya hasarlı koli durumunda şoför tarafından çekilen fotoğraf yüklenir.

### US-4
Bir şoför olarak, mobil cihazdan konumunu ve durumu takip etmek için Mobiliz uygulaması üzerinden araç konumunu alıp yola çıkma ve teslimat onaylarını kaydetmek istiyorum.
Kabul Kriterleri:
- Şoför, 'yola çıktım' ve 'teslim ettim' butonlarına basarak durumu günceller.
- Mobiliz entegrasyonu aracın konumunu sisteme aktarır.

### US-5
Bir alıcı olarak, mobil cihazdan imza atarak teslimatı onaylamak için telefon ekranında dijital imza ile irsaliyeyi kabul etmek istiyorum.
Kabul Kriterleri:
- Alıcı yoksa şoför iki kez daha deneme hakkına sahiptir.
- İki denemeden sonra alınamazsa yük depoya iade edilir.

### US-6
Bir satış müdürü olarak, müşteri bazlı fiyat politikalarını güncellemek için anlaşmalı müşteriler için özel fiyat listesini düzenlemek istiyorum.
Kabul Kriterleri:
- Fiyat listesi sadece satış müdürü tarafından değiştirilebilir.
- Değişiklikler ilgili müşterinin faturalarında yansır.

### US-7
Bir operasyon uzmanı olarak, ay sonu faturalandırma işlemini otomatize etmek için toplu fatura kesimini Mikro muhasebe programına aktarmak istiyorum.
Kabul Kriterleri:
- Fatura verileri (kilo, desi, mesafe) doğru hesaplanır.
- Hesaplanan faturalar Mikro'ya entegrasyon yoluyla aktarılır.

### US-8
Bir yönetim olarak, performans raporlarını aylık olarak incelemek için araç başına gelir, gecikmeli teslimat ve hasar oranlarını görüntülemek istiyorum.
Kabul Kriterleri:
- Raporlar araç bazında ayrı ayrı sunulur.
- Gecikmeli teslimat ve hasar oranları yüzdelik olarak hesaplanır.

### US-9
Bir müşteri olarak, sadece kendi sevkiyatlarını görebilmek için takip linki üzerinden sadece kendi yükünü görüntülemek istiyorum.
Kabul Kriterleri:
- Müşteri takip sayfasında sadece kendi sevkiyat numaraları listelenir.
- Diğer müşterilerin sevkiyatları gizli tutulur.

### US-10
Bir şoför olarak, internet çekmeyen yerlerde de sistemi kullanabilmek için güzergâhında internet olmayan yerlerde offline modda veri girişi yapmak istiyorum.
Kabul Kriterleri:
- Şoförler Android telefonlar kullanır.
- İnternet kesildiğinde girişler cihazda tutulur ve bağlantı sağlandığında otomatik senkronize edilir.

### US-11
Bir operasyon uzmanı olarak, soğuk zincir yüklerini doğru araçlara yönlendirmek için yük türüne göre (soğuk zincir) sadece frigorifik araç seçimi yapmak istiyorum.
Kabul Kriterleri:
- Sistem, soğuk zincir gerektiren yükler için sadece frigorifik araçları önerir.
- Diğer yükler normal veya standart araçlara atanır.

### US-12
Bir dispeçer olarak, 40 araca ve 3 depoya dağılımı optimize etmek için mevcut 40 araç ve 3 depo kapasitesini dikkate alarak sevkiyat planlamak istiyorum.
Kabul Kriterleri:
- Sistem, mevcut 40 araç ve 3 depo yapısını temel alır.
- Araç kapasitesi ve depo konumu atamada kısıt olarak kullanılır.

## Gizli Gereksinimler
- **Çevrimdışı Veri Senkronizasyonu:** Şoförlerin internetin olmadığı yerlerde çalışması (Tur 18) nedeniyle, mobil uygulama verileri yerel olarak tutulup, bağlantı sağlandığında sunucuya otomatik yedeklenmelidir.
- **Değişiklik Denetim Kaydı:** Fiyat listesi ve sevkiyat kayıtlarının kim tarafından ne zaman değiştirildiği (Tur 14, Tur 20) yasal olarak kayıt altına alınmalıdır.
- **Rol Bazlı Yetkilendirme:** Satış müdürü fiyat listesi değiştirebilirken (Tur 20), operasyon personeli sevkiyat açabilir (Tur 4). Rol yetkileri sistematik olarak tanımlanmalıdır.
- **Kaynak Çakışma Kilidi:** Aynı anda birden fazla şoförün aynı depoyu veya aracı kullanması (Tur 5, Tur 7) durumunda stok ve araç durumu kilitlemelidir.
- **Yasal Arşivleme:** İrsaliye fotoğrafları ve faturaların (Tur 8, Tur 14) vergi mevzuatına uygun olarak uzun süre saklanması gerekir.
- **Veri İzolasyonu:** Müşterilerin sadece kendi sevkiyatlarını görebilmesi (Tur 20) için veritabanı seviyesinde çoklu kiracılık (multi-tenancy) yapısı gereklidir.
