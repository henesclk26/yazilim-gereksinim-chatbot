## User Story Listesi

### US-1
Bir öğretmen olarak, ders başlangıcında hızlıca sınıf durumunu kaydetmek için yoklama sayısını tek tıkla işaretleyerek ve gerekirse not alanı ekleyerek kayıt yapmak istiyorum.
Kabul Kriterleri:
- Devamsızlık 10 günü dolduğunda veliye otomatik bildirim gönderilir.
- Devamsızlık 20 günü dolduğunda müdüre otomatik bildirim gönderilir.

### US-2
Bir öğretmen olarak, ödev yüklemesini ve teslim tarihini yönetmek için PDF veya resim dosyasını yükleyip teslim tarihini belirlemek istiyorum.
Kabul Kriterleri:
- Öğrenci, ödev dosyasını sistem üzerinden teslim edebilir.
- Öğretmen, öğrencinin teslim ettiği dosyayı görüntüleyip puanlayabilir.

### US-3
Bir öğretmen olarak, dönem sonu not hesaplamasını doğru yapmak için yılda iki sınav ve bir performans notunu girerek dönem ortalamasını otomatik hesaplatmak istiyorum.
Kabul Kriterleri:
- Dönem notu, sınav ortalamasının %70'i ile performansın %30'u çarpımıyla hesaplanır.
- Dönem kapanınca not girişi kilitlenir ve sadece müdür yardımcısı değiştirebilir.

### US-4
Bir veli olarak, çocuğun akademik durumunu takip etmek için sadece kendi çocuğunun notlarını, devamsızlıklarını ve ödevlerini görüntülemek istiyorum.
Kabul Kriterleri:
- Veli, kardeşlerinin bilgilerine erişemez.
- Sistem yıl boyunca 7/24 erişilebilir durumda olur.

### US-5
Bir veli olarak, okuldaki duyuruları ve önemli mesajları kaçırmamak için duyuruları okuyup öğretmenle mesai saatleri dışında bildirim almamak istiyorum.
Kabul Kriterleri:
- Mesai saatleri dışında gelen bildirimler sessizce kaydedilir veya ertelenir.
- Duyurular ve bireysel mesajlar veliye iletilir.

### US-6
Bir veli olarak, çocuğun devamsızlık hatırlatmalarını almak için SMS veya uygulama içi bildirim yoluyla devamsızlık uyarısı almak istiyorum.
Kabul Kriterleri:
- Devamsızlık 10 günü dolduğunda veliye SMS gönderilir.
- Devamsızlık 20 günü dolduğunda müdüre bilgi gider.

### US-7
Bir muhasebe personeli olarak, öğrenci ücret tahsilatını ve indirimleri yönetmek için yıllık ücreti 10 taksitte ayın 5'inde tahsil etmek ve kardeş indirimi uygulamak istiyorum.
Kabul Kriterleri:
- Kardeş sayısı 2'den fazla ise %10 indirim uygulanır.
- Geciken velilere otomatik hatırlatma mesajı gönderilir.

### US-8
Bir müdür olarak, okulun genel finansal durumunu ve riskleri kontrol etmek için tahsilat takibini ve gecikmeleri görüntüleyerek müdahale etmek istiyorum.
Kabul Kriterleri:
- Muhasebe personeli tarafından oluşturulan tahsilat raporları erişilebilir.
- Geciken velilere gönderilen hatırlatmalar kaydedilir.

### US-9
Bir sistem olarak, karne haftasında yoğun kullanıcı yüküne dayanıklı olmak için 450 velinin aynı anda sisteme giriş yapmasını ve işlem yapmasını desteklemek istiyorum.
Kabul Kriterleri:
- Karne haftasında sistem çökmez ve tüm işlemler tamamlanır.
- Sistem sınav haftaları dahil yıl boyunca kesintisiz çalışır.

### US-10
Bir müdür yardımcısı olarak, hatalı girilen dönem notlarını düzeltmek için dönem kapanmasından sonra kilitli olan notları sadece yetkili olarak düzenlemek istiyorum.
Kabul Kriterleri:
- Dönem kapanınca not girişi kilitlenir.
- Sadece müdür yardımcısı kilitli notları değiştirebilir.

### US-11
Bir öğrenci olarak, akademik ilerlemesini ve ödevlerini takip etmek için notlarını, devamsızlıklarını ve ödev durumlarını görüntülemek istiyorum.
Kabul Kriterleri:
- Öğrenci, notlarını ve devamsızlıklarını kendi hesabından görebilir.
- Öğretmen tarafından verilen ödevlerin durumu takip edilebilir.

### US-12
Bir sistem olarak, MEB e-Okul ile veri alışverişi yapmak için dönem sonu notları MEB e-Okul'a aktarılabilir hale gelmek istiyorum.
Kabul Kriterleri:
- Dönem bitiminde notlar MEB e-Okul sistemine entegre edilir.
- Entegrasyon için gerekli veri formatı standartlara uygun olur.

## Gizli Gereksinimler
- **KVKK ve Kişisel Veri Güvenliği:** Öğrenci, veli ve öğretmen kişisel verileri (TC kimlik numarası, adres, telefon) KVKK'ya uygun şekilde şifrelenerek saklanmalı ve yalnızca yetkili kullanıcılar görmelidir.
- **Düzenli Yedekleme:** Sistem not, devamsızlık ve finansal verileri veri kaybına karşı düzenli olarak yedeklemelidir.
- **Rol Bazlı Yetkilendirme:** Her kullanıcı (öğretmen, veli, idare) sadece kendi yetkisi ve rolü çerçevesinde işlem yapabilmeli ve diğerlerinin verilerine erişemez.
- **Denetim Kaydı (Audit Log):** Not değişiklikleri, devamsızlık kayıtları ve finansal işlemler gibi kritik işlemlerin kim tarafından ne zaman yapıldığı detaylı olarak kaydedilmelidir.
- **Eşzamanlılık ve Çakışma Kontrolü:** Karne günlerinde 450 velinin aynı anda sisteme girişi sırasında veri çakışmaları önlenmeli ve işlem bütünlüğü korunmalıdır.
- **Yıl Sonu Devri ve Veri Aktarımı:** Sistem yıl boyunca açık kalmalı, özellikle sınav haftalarında kesintisiz çalışmalı ve MEB e-Okul'a veri aktarımı için gerekli altyapı hazır olmalıdır.
