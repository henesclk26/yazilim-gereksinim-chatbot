## User Story Listesi

### US-1
Bir operasyon uzmanı olarak, müşteri talep e-postası veya telefonu üzerinden gelen sevkiyat talebini sisteme kaydetmek için sevkiyat kaydı açmak istiyorum.
Kabul Kriterleri:
- Sevkiyat kaydı, müşteri iletişim bilgileri (telefon/e-posta) ile oluşturulabilir.
- Sevkiyat kaydı, operasyon uzmanı tarafından sisteme girilebilir.

### US-2
Bir dispeçer olarak, sevkiyatı atayabilmek için aracın kapasitesini ve şoförün o gün çalışıp çalışmadığını kontrol etmek istiyorum.
Kabul Kriterleri:
- Araç ataması yapılırken aracın mevcut kapasitesi kontrol edilir.
- Şoförün o günkü çalışma durumu (çalışıyor/çalışmıyor) sorgulanabilir.

### US-3
Bir dispeçer olarak, soğuk zincir gerektiren yükleri sadece frigorifik araca atayabilmek için araç tipini filtrelemek istiyorum.
Kabul Kriterleri:
- Sistem, araçların frigorifik olup olmadığını belirtebilmelidir.
- Soğuk zincir gerektiren sevkiyatlar sadece frigorifik araçlara atanabilir.

### US-4
Bir depocu olarak, sevkiyatı yüklerken barkodlu kolileri okutarak sisteme işlemek istiyorum.
Kabul Kriterleri:
- Depocu, barkod okuyucu ile koli bilgilerini sisteme girebilir.
- Yükleme işlemi, barkod okutma ile takip edilir.

### US-5
Bir depocu olarak, eksik veya hasarlı koli durumunda bu durumu sisteme kaydetmek için fotoğraf çekebilmek istiyorum.
Kabul Kriterleri:
- Depocu, koli durumu kaydı sırasında fotoğraf ekleyebilir.
- Kayıt, eksik/hasarlı koli bilgisini içerir.

### US-6
Bir şoför olarak, araç yola çıktığında ve teslimat tamamlandığında mobil uygulama üzerinden ilgili durumu (yola çıktım/teslim ettim) işaretlemek istiyorum.
Kabul Kriterleri:
- Şoför, Android mobil uygulama üzerinden durum güncellemesi yapabilir.
- Durum güncellemeleri (yola çıktım, teslim ettim) sisteme anlık yansır.

### US-7
Bir müşteri olarak, sevkiyatımın anlık konumunu takip linki üzerinden görebilmek istiyorum.
Kabul Kriterleri:
- Sistem, araç konumunu Mobiliz entegrasyonu ile almalıdır.
- Müşteri, kendisine özel takip linki ile aracı görebilmelidir.

### US-8
Bir alıcı olarak, teslimat sırasında kâğıt irsaliye yerine telefondan imza atarak teslimatı onaylamak istiyorum.
Kabul Kriterleri:
- Teslimat onayı, mobil uygulama üzerinden dijital imza ile yapılabilir.
- Kâğıt irsaliye kullanımı ortadan kalkar.

### US-9
Bir şoför olarak, teslimat denemesi başarısız olduğunda (alıcı yok), belirlenen deneme sayısına kadar tekrar deneme yapabilmek istiyorum.
Kabul Kriterleri:
- Sistem, alıcı yok durumunda belirlenen deneme sayısını (iki kez daha) takip eder.
- Belirlenen deneme sayısı aşıldığında yük otomatik olarak depoya iade durumuna geçer.

### US-10
Bir kullanıcı olarak, sevkiyat fiyatını kilo, desi ve mesafeye göre otomatik hesaplatmak istiyorum.
Kabul Kriterleri:
- Fiyatlandırma, kilo, desi ve mesafeye göre yapılmalıdır.
- Anlaşmalı müşteriler için özel fiyat listesi uygulanabilmelidir.

### US-11
Bir satış müdürü olarak, fiyat listesini sistem üzerinden değiştirebilmek istiyorum.
Kabul Kriterleri:
- Fiyat listesi değişikliği sadece satış müdürü tarafından yapılabilir.
- Değişiklikler anında tüm ilgili kullanıcılara yansır.

### US-12
Bir yönetim kullanıcısı olarak, aylık araç başına gelir, gecikmeli teslimat oranı ve hasar oranı raporlarını görebilmek istiyorum.
Kabul Kriterleri:
- Sistem, aylık bazda araç başına gelir raporu üretebilmelidir.
- Sistem, gecikmeli teslimat ve hasar oranlarını hesaplayıp raporlayabilmelidir.

## Gizli Gereksinimler
- **Yetkilendirme:** Fiyat listesi değişikliği sadece Satış Müdürü tarafından yapılabilmeli; müşteri sadece kendi sevkiyatlarını görebilmelidir (Rol tabanlı erişim kontrolü).
- **Veri Bütünlüğü/Denetim:** Tüm sevkiyat hareketleri (kayıt açma, araç atama, durum güncelleme, teslimat, iade) zaman damgası ve kullanıcı bilgisi ile denetim kaydı tutulmalıdır.
- **Eşzamanlı Kullanım/Çakışma Kontrolü:** Aynı anda birden fazla dispeçer veya depocu aynı sevkiyatı/aracı atamaya çalışırsa çakışma önlenmelidir.
- **Veri Güvenliği/KVKK:** Müşteri iletişim bilgileri (telefon, e-posta) kişisel veri olduğundan KVKK'ya uygun şekilde şifrelenmeli ve yalnızca yetkili personel tarafından erişilebilir olmalıdır.
- **Çevrimdışı Çalışma:** Şoförlerin yol güzergâhında internet çekmeyen bölgelerde bile durum güncellemesi yapabilmesi için mobil uygulama çevrimdışı veri senkronizasyonunu desteklemelidir.
- **Entegrasyon:** Oluşturulan fatura verileri (kilo, desi, mesafe, fiyat) Mikro muhasebe programına aktarılacak formatta (API/dosya) hazır olmalıdır.