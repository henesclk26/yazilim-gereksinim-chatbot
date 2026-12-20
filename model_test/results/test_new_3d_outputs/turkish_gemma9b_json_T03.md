## User Story Listesi

### US-1
Bir öğretmen olarak, öğrenci devamsızlığını takip etmek için devamsızlık bildirimi almak ve güncellemek istiyorum.
Kabul Kriterleri:
- 10 gün devamsızlıkta veliye SMS, 20 gün devamsızlıkta müdüre e-posta otomatik gider.
- Öğretmen ders bazında devamsızlık işaretleyebilir.

### US-2
Bir veli olarak, çocuğumun notlarını ve performansını görmek için dönem notunu bileşenleriyle görüntüleyebilmek istiyorum.
Kabul Kriterleri:
- Dönem notu, sınav ortalamasının %70'i ve performans notunun %30'u olarak gösterilir.
- Not giriş dönemi kapandıktan sonra veli sadece görüntüleyebilir.

### US-3
Bir öğretmen olarak, ödev teslim süreçlerini yönetmek için öğrenci ödevlerini dosya yükleyerek değerlendirebilmek istiyorum.
Kabul Kriterleri:
- Öğretmen ödev için son teslim tarihini belirler.
- Öğrenci dosya yükler, öğretmen puan verir ve yorum ekler.

### US-4
Bir veli olarak, okul duyurularını ve bireysel mesajları almak için öğretmenle mesai saatleri içinde yazışabilmek istiyorum.
Kabul Kriterleri:
- Mesai saatleri dışında veli mesajları kuyruğa alınır, sabah ilk iş iletilmek üzere işaretlenir.
- Veliler yalnızca kendi çocuğunun bilgilerini görür.

### US-5
Bir muhasebe olarak, ücret tahsilatını takip etmek için kardeş indirimi uygulayarak taksit hatırlatması yapmak istiyorum.
Kabul Kriterleri:
- Aynı aileden ikinci öğrencide ücretin %10'u indirim uygulanır.
- Taksit vadesi geçen velilere 5. iş günü SMS hatırlatma gider.

### US-6
Bir sistem olarak, yüksek eşzamanlı erişimi karşılamak için karne dağıtım döneminde 450 eşzamanlı veli erişimini desteklemek istiyorum.
Kabul Kriterleri:
- Karne döneminde sunucu kapasitesi otomatik olarak 2 katına çıkarılır.
- Sistem 1000 eşzamanlı kullanıcıyı destekleyecek şekilde ölçeklenir.

### US-7
Bir öğretmen olarak, öğrenci performansını kaydetmek için dönemlik performans notu girebilmek istiyorum.
Kabul Kriterleri:
- Performans notu 0-100 arası sayısal değer olarak girilir.
- Not giriş dönemi sonunda öğretmen yalnızca düzeltme yapabilir.

### US-8
Bir idare olarak, öğrenci ödevlerini merkezi olarak yönetmek için öğretmenlerin yüklediği ödev dosyalarını depolayabilmek istiyorum.
Kabul Kriterleri:
- Ödev dosyaları maksimum 50MB boyutunda olmalıdır.
- Dosyalar 6 ay sonra otomatik silinir.

## Gizli Gereksinimler
- **KVKK Uyumluluğu:** Öğrenci ve veli kişisel verileri (ad, soyad, iletişim) şifrelenerek saklanır, yalnızca yetkili personel erişebilir.
- **Rol Bazlı Erişim Kontrolü:** Öğretmenler yalnızca kendi sınıfının, veliler yalnızca kendi çocuğunun verilerini görür.
- **Denetim Kaydı:** Not değişikliği, ücret işlemi gibi kritik işlemlerde kim, ne zaman, ne yaptı kaydı tutulur.
- **Düzenli Yedekleme:** Öğrenci kayıtları, notlar ve ücret bilgileri her gece yedeklenir, yedekler 30 gün saklanır.
- **Eşzamanlılık Kontrolü:** Aynı öğrencinin notu veya ücreti aynı anda birden fazla kullanıcı tarafından değiştirilemez.
- **Çevrimdışı Erişim:** Öğretmenler internet kesintisinde bile ders kaydı ve devamsızlık işaretleyebilmeli, sistem açılınca veriler senkronize edilmeli.
