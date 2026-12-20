## User Story Listesi

### US-1
Bir operasyon uzmanı olarak, müşteri talebini dijitalleştirmek için telefon veya e-posta üzerinden gelen siparişleri sisteme kaydetmek istiyorum.
Kabul Kriterleri:
- Sistem, telefon numarası veya e-posta adresi girilerek yeni sevkiyat kaydını oluşturabilmeyi sağlar.
- Oluşturulan sevkiyatın başlangıç durumu 'Açık' olarak işaretlenir ve operasyon uzmanı tarafından düzenlenebilir hale gelir.

### US-2
Bir dispeçer olarak, doğru araç ve şoför atamasını yapmak için kapasite, çalışma durumu ve soğuk zincir gereksinimlerini kontrol etmek istiyorum.
Kabul Kriterleri:
- Sistem, seçilen aracın mevcut yük kapasitesinin sevkiyat ağırlığını karşılayıp karşılamadığını doğrular.
- Soğuk zincir gerektiren yükler için sadece frigorifik (soğutmalı) araçlar önerilir veya zorunlu olarak atanır.
- Şoförün o gün çalışma durumu (çalışıyor/çalışmıyor) kontrol edilir ve uygun olmayan şoförlere atama yapılmaz.

### US-3
Bir depocu olarak, yükleme işlemini doğrulamak için barkod okuyucu ile koli bilgilerini sisteme aktarmak istiyorum.
Kabul Kriterleri:
- Barkodlu koliler tarandığında sevkiyat kaydına otomatik olarak eklenir.
- Eksik veya hasarlı koli durumunda şoförün çektiği fotoğraf yüklenerek kayıt altına alınır.

### US-4
Bir şoför olarak, sefer ilerlemesini takip etmek için yola çıkma ve teslimat durumlarını telefondan güncellemek istiyorum.
Kabul Kriterleri:
- Mobil uygulama üzerinden 'Yola Çıktım' ve 'Teslim Ettim' butonları mevcuttur.
- Araç konumu, mevcut mobiliz entegrasyonu veya GPS verisi üzerinden sisteme aktarılır.

### US-5
Bir müşteri olarak, sevkiyatın nerede olduğunu görmek için takip linki üzerinden araç konumunu ve durumu görüntülemek istiyorum.
Kabul Kriterleri:
- Müşteriye özel bir takip linki oluşturularak konum ve durum bilgisi sunulur.
- Link üzerinden sadece ilgili müşterinin sevkiyatları görüntülenir, diğerlerinin verileri gizli tutulur.

### US-6
Bir şoför olarak, teslimatta alıcının dijital imzasını almak için telefondan imza işlemini gerçekleştirmek istiyorum.
Kabul Kriterleri:
- Mobil cihaz üzerinde dijital imza (parmak izi veya ekran çizimi) alınabilir.
- Alıcı yoksa sistem şoföre iki kez daha deneme hakkı tanır, üçüncü denemede ise yük depoya iade edilir.

### US-7
Bir satış müdürü olarak, faturaları doğru hesaplamak ve Mikro muhasebe programına aktarmak için fiyatlandırma ve fatura işlemlerini yönetmek istiyorum.
Kabul Kriterleri:
- Fiyatlandırma, kilo, desi ve mesafeye göre otomatik hesaplanır; anlaşmalı müşteriler için özel fiyat listesi uygulanır.
- Ay sonunda oluşturulan toplu faturalar Mikro muhasebe programına uyumlu formatta aktarılır.

### US-8
Bir yönetim kademesi olarak, operasyonel verileri analiz etmek için araç başına gelir, gecikmeli teslimat ve hasar oranlarını raporlamak istiyorum.
Kabul Kriterleri:
- Sistem aylık periyotlarda 'Araç Başına Gelir', 'Gecikmeli Teslimat Oranı' ve 'Hasar Oranı' raporlarını sunar.
- Raporlar, seçilen tarih aralığına göre filtrelenerek indirilebilir veya görüntülenebilir.

### US-9
Bir satış müdürü olarak, anlaşmalı müşterilerin fiyat listesini güncellemek için yetkili bir erişim sağlamak istiyorum.
Kabul Kriterleri:
- Fiyat listesi düzenleme işlemi sadece Satış Müdürü rolüne sahip kullanıcılar tarafından yapılabilir.
- Fiyat değişikliği kaydı tutulur ve geçmiş versiyonlar görüntülenebilir.

### US-10
Bir müşteri olarak, verilerimin gizliliğini sağlamak için sadece kendi sevkiyatlarımı görebilmek istiyorum.
Kabul Kriterleri:
- Müşteri portalı veya takip sayfasında veri izole edilir; müşterinin kimliği dışında diğer müşterilerin bilgileri görünmez.
- Yetkilendirme sistemi, kullanıcıların sadece yetkili olduğu modüllere erişmesini sağlar.

## Gizli Gereksinimler
- **Çevrimdışı Çalışma (Offline Mode):** Şoförlerin internet çekmeyen yerlerde çalışması gerektiği belirtildiği için, mobil uygulama internet bağlantısı yoksa bile veri girişi yapabilmeli ve bağlantı sağlandığında verileri buluta senkronize etmelidir.
- **KVKK ve Veri Güvenliği:** Müşteri adresleri, şoför kimlik bilgileri ve telefon numaraları gibi kişisel verilerin KVKK kapsamında saklanması, şifrelenmesi ve yetkisiz erişimlere karşı korunması gereklidir.
- **Denetim Kaydı (Audit Log):** Fiyat listesi değişiklikleri, sevkiyat durum güncellemeleri ve kullanıcı giriş/çıkış işlemlerinin kim tarafından ne zaman yapıldığının kaydedilmesi, hata ayıklama ve sorumluluk takibi için kritiktir.
- **Veri Yedekleme:** Lojistik operasyonlarının kesintisiz devamı için sistemdeki kritik verilerin (sevkiyatlar, faturalar) düzenli aralıklarla yedeklenmesi ve geri yükleme mekanizması bulunmalıdır.
- **Eşzamanlı Kullanım (Concurrency):** Birden fazla şoförün aynı anda sevkiyat durumu güncellemesi veya depocunun aynı anda yükleme işlemi yapması durumunda veri çakışmalarının önlenmesi ve tutarlılığın korunması gerekir.