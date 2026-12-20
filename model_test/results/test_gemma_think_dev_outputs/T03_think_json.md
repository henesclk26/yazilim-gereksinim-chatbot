# T03 — gemma4_e4b_think_json (warm=58.83s, think_chars=6318)

## User Story Listesi

### US-1
Bir Öğretmen olarak, Öğrencinin devamsızlık durumunu takip etmek için Devamsızlık kaydı tutmak istiyorum.
Kabul Kriterleri:
- Devamsızlık 10 günü geçen öğrenci için veliye otomatik bildirim gönderilir.
- Devamsızlık 20 günü geçen öğrenci için müdüre otomatik bildirim gönderilir.

### US-2
Bir Öğretmen olarak, Dönem notunu hesaplamak için Sınav ve performans notlarını girmek istiyorum.
Kabul Kriterleri:
- Dönem notu, sınav ortalamasının %70'i ve performans notunun %30'u ile hesaplanır.
- Her dersten yılda iki sınav ve bir performans notu girilebilir.

### US-3
Bir Müdür Yardımcısı olarak, Dönem notlarını düzeltmek için Not girişi kilitlenmiş verileri değiştirmek istiyorum.
Kabul Kriterleri:
- Dönem not girişi tamamlandığında sistem otomatik olarak kilitlenir.
- Kilitlenme sonrası not değişikliği yalnızca müdür yardımcısı tarafından yapılabilir.

### US-4
Bir Öğretmen olarak, Öğrenci ödevlerini yönetmek için Ödev vermek, teslim almak ve puanlamak istiyorum.
Kabul Kriterleri:
- Öğrenci ödevini dosya yükleyerek sisteme teslim edebilir.
- Öğretmen, teslim edilen ödevleri puanlayabilir.

### US-5
Bir Öğrenci olarak, Akademik durumunu takip etmek için Notlarını ve devamsızlıklarını görüntülemek istiyorum.
Kabul Kriterleri:
- Öğrenci, sadece kendi notlarını ve devamsızlık bilgilerini görebilir.
- Kardeşler, tek bir hesap üzerinden tüm akademik verileri görüntüleyebilir.

### US-6
Bir Veli olarak, Okul ile iletişim kurmak için Duyuru ve bireysel mesaj almak istiyorum.
Kabul Kriterleri:
- Öğretmenle veli yazışmaları mesai saatleri dışında bildirim göndermemelidir.

### US-7
Bir Muhasebe olarak, Ücret tahsilatını takip etmek için Aylık taksitleri yönetmek istiyorum.
Kabul Kriterleri:
- Yıllık ücret 10 taksite bölünür ve her taksit her ayın 5'inde tahsil edilir.
- Geciken velilere otomatik hatırlatma gönderilir.

### US-8
Bir Muhasebe olarak, Kardeş indirimi uygulamak için Öğrenciye indirim tanımlamak istiyorum.
Kabul Kriterleri:
- Kardeş öğrencilere yıllık ücrete %10 indirim uygulanır.

### US-9
Bir Veli olarak, Ücret ödemesi yapmak için Online ödeme gerçekleştirmek istiyorum.
Kabul Kriterleri:
- Ödeme işlemi iyzico entegrasyonu ile yapılmalıdır.

### US-10
Bir İdare olarak, Notları resmi sisteme aktarmak için Notları dış sisteme göndermek istiyorum.
Kabul Kriterleri:
- Sistemdeki notlar MEB e-Okul'a aktarılabilir olmalıdır.

### US-11
Bir Veli olarak, Karne gününde sisteme erişmek için Eşzamanlı giriş yapmak istiyorum.
Kabul Kriterleri:
- 450 velinin aynı anda sisteme giriş yapması durumunda sistem çökmemelidir.

## Gizli Gereksinimler
- **KVKK ve Kişisel Veri Güvenliği:** Öğrenci ve velilere ait tüm kişisel veriler (isim, adres, notlar, devamsızlık) KVKK mevzuatına uygun olarak şifrelenmeli ve yetkisiz erişime kapatılmalıdır.
- **Rol Bazlı Yetkilendirme (RBAC):** Sistem, Öğrenci, Veli, Öğretmen, Muhasebe ve İdare rolleri arasında kesin yetki ayrımı yapmalı; örneğin, öğrenci sadece kendi verilerini görmelidir.
- **Denetim Kaydı (Audit Log):** Notlar, devamsızlıklar veya ücret bilgileri gibi kritik veriler üzerinde yapılan her değişiklik (özellikle müdür yardımcısı tarafından yapılan düzeltmeler) tarih ve kullanıcı bilgisiyle kaydedilmelidir.
- **Yüksek Eşzamanlılık ve Performans:** Özellikle karne günleri gibi yoğun dönemlerde 450 velinin aynı anda sisteme erişmesi durumunda sistemin performans kaybı yaşamadan stabil çalışması sağlanmalıdır.
- **Veri Bütünlüğü ve Yedekleme:** Öğrenci notları, devamsızlık kayıtları ve finansal işlemler gibi kritik veriler, veri kaybını önlemek amacıyla düzenli ve otomatik yedekleme mekanizması ile korunmalıdır.
- **Hesap Güvenliği ve Kimlik Doğrulama:** Veli ve öğrenci hesapları için güçlü şifre politikaları uygulanmalı ve yetkisiz hesap erişimlerini engellemek için iki faktörlü kimlik doğrulama (2FA) gibi güvenlik önlemleri değerlendirilmelidir.

