Harika. Bir kıdemli yazılım iş analisti olarak, bu transkriptteki tüm açık gereksinimleri yapılandırılmış User Story'lere dönüştüreceğim ve sektör bilgimi kullanarak kritik gizli gereksinimleri belirleyeceğim.

İşte analizim:

## User Story Listesi

### US-1
Bir öğretmen olarak, dersler için yoklama alabilmek için ders bazlı yoklama kaydı girebilmek istiyorum.
Kabul Kriterleri:
- Öğretmen, ders bazında öğrenci yoklama durumunu (geldi/gelmedi) işaretleyebilmelidir.
- Sistem, yoklama kayıtlarını tutmalıdır.

### US-2
Bir sistem olarak, bir öğrencinin devamsızlık süresi belirli eşikleri aştığında ilgili paydaşlara otomatik bildirim göndermeliyim.
Kabul Kriterleri:
- Öğrencinin devamsızlığı 10 günü geçtiğinde veliye otomatik bildirim gönderilmelidir.
- Öğrencinin devamsızlığı 20 günü geçtiğinde müdüre otomatik bildirim gönderilmelidir.

### US-3
Bir öğretmen olarak, bir ders için öğrenci notu girebilmek için sınav ve performans notlarını sisteme girebilmeliyim.
Kabul Kriterleri:
- Öğretmen, her ders için yılda iki sınav notu ve bir performans notu girebilmelidir.
- Dönem notu, sınav ortalamasının %70'i ile performans notunun %30'u ağırlığıyla hesaplanmalıdır.

### US-4
Bir sistem olarak, dönem notları kesinleştikten sonra not girişini kısıtlamalı ve yetkili kişilerin bu kısıtlamayı yönetmesini sağlamalıyım.
Kabul Kriterleri:
- Dönem notları girildikten sonra genel not girişi kilitlenmelidir.
- Sadece müdür yardımcısı, kilitlenmiş notları düzenleyebilmelidir.

### US-5
Bir öğretmen olarak, öğrencilere ödev verebilmek ve öğrencilerden ödev teslim alabilmek için dosya yükleyerek ödev yönetebilmeliyim.
Kabul Kriterleri:
- Öğretmen, ödev tanımlarken dosya yükleyebilmelidir.
- Öğrenci, ödev teslim ederken dosya yükleyebilmelidir.
- Öğretmen, teslim edilen ödevleri puanlayabilmelidir.

### US-6
Bir veli olarak, okul duyurularını ve öğretmenlerimle bireysel mesajlaşma yoluyla iletişim kurabilmeliyim.
Kabul Kriterleri:
- Veli, okul tarafından yapılan genel duyuruları görebilmelidir.
- Veli, ilgili öğretmenle birebir mesajlaşma başlatabilmelidir.

### US-7
Bir sistem olarak, veli-öğretmen mesajlaşmalarında mesai saatleri dışındaki bildirim gönderimini engellemeliyim.
Kabul Kriterleri:
- Mesajlaşma sistemi, belirlenen mesai saatleri dışında otomatik bildirim göndermemelidir.

### US-8
Bir muhasebe görevlisi olarak, velilerin taksit ödemelerini takip edebilmek ve geciken ödemeler için hatırlatma yapabilmeliyim.
Kabul Kriterleri:
- Sistem, yıllık ücretin 10 taksit halinde aylık ödeme takibini yapabilmelidir.
- Sistem, geciken velilere otomatik hatırlatma gönderebilmelidir.
- Sistem, kardeş indirimi (%10) uygulayabilmelidir.

### US-9
Bir muhasebe görevlisi olarak, ödeme işlemleri için iyzico entegrasyonunu kullanabilmeliyim.
Kabul Kriterleri:
- Sistem, iyzico ödeme altyapısı üzerinden online ödeme alabilmelidir.

### US-10
Bir sistem olarak, öğrenci verilerini MEB e-Okul sistemine aktarabilmeliyim.
Kabul Kriterleri:
- Sistem, gerekli veri formatına uygun olarak MEB e-Okul'a veri aktarımı yapabilmelidir.

### US-11
Bir veli olarak, kendi çocuğumun notlarını ve devamsızlık durumunu görebilmeliyim.
Kabul Kriterleri:
- Veli, sisteme giriş yaptığında yalnızca kendi çocuğunun bilgilerini görmelidir.
- Veli, çocuğunun not dökümünü ve devamsızlık raporunu görüntüleyebilmelidir.

### US-12
Bir veli olarak, birden fazla çocuğum varsa, bu çocukların bilgilerini tek bir hesap üzerinden yönetebilmeliyim.
Kabul Kriterleri:
- Veli, ana hesap altında birden fazla öğrenci profili yönetebilmelidir.

### US-13
Bir sistem olarak, yoğun kullanım dönemlerinde (örneğin karne günü) sistemin performansını korumalı ve çökmemeliyim.
Kabul Kriterleri:
- Sistem, eşzamanlı yüksek kullanıcı yükünü (örneğin 450 veli) stabil bir şekilde yönetebilmelidir.

## Gizli Gereksinimler

*   **Yetkilendirme ve Rol Bazlı Erişim (RBAC):** Öğretmen, idare, muhasebe, veli ve öğrenci rolleri için kesin yetki sınırları tanımlanmalıdır. Örneğin, öğrenci sadece kendi notlarını görebilir, öğretmen not girebilir, muhasebe ödeme durumunu görebilir.
*   **Kişisel Veri Güvenliği (KVKK):** Öğrenci ve velilere ait tüm kişisel veriler (isim, iletişim, öğrenci numarası vb.) KVKK mevzuatına tam uyumlu olarak şifrelenmeli ve yetkisiz erişime karşı korunmalıdır.
*   **Denetim Kaydı (Audit Log):** Kritik işlemler (not girişi, devamsızlık kaydı, ödeme onayı, veri silme/değiştirme) kim tarafından, ne zaman yapıldığı ve hangi verinin değiştirildiği kayıt altına alınmalıdır.
*   **Veri Bütünlüğü ve Tutarlılık:** Notlar, devamsızlık ve ödeme bilgileri gibi kritik veriler arasında tutarlılık sağlanmalıdır. Örneğin, bir öğrencinin devamsızlık kaydı silinirse, bu durumun tüm raporlarda doğru yansıtılması gerekir.
*   **Eşzamanlı Kullanım Kontrolü:** Özellikle not girişi gibi kritik alanlarda, birden fazla kullanıcının aynı anda veri değiştirmesi durumunda veri çakışmalarını önleyecek mekanizmalar (optimistic/pessimistic locking) uygulanmalıdır.
*   **Sistem Erişilebilirliği ve Süreklilik:** Sistem, okulun eğitim takvimi boyunca (özellikle sınav ve karne dönemlerinde) kesintisiz ve yüksek erişilebilir durumda olmalıdır (SLA gerekliliği).
*   **Veri Yedekleme ve Kurtarma:** Tüm sistem verileri (öğrenci kayıtları, notlar, ödeme bilgileri) düzenli olarak yedeklenmeli ve olası bir felaket durumunda hızlı bir şekilde geri yüklenebilmelidir (Disaster Recovery Plan).