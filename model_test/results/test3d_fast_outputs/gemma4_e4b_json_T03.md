## User Story Listesi

### US-1
Bir Öğretmen olarak, her derste öğrenci yoklamasını almak için sınıf bazında yoklama kaydı tutmak istiyorum.
Kabul Kriterleri:
- Öğretmen, ders bazında yoklama alabilmelidir.
- Devamsızlık 10 günü geçtiğinde veliye otomatik bildirim gönderilmelidir.

### US-2
Bir Öğretmen olarak, öğrenci ödevlerini takip etmek ve puanlamak için öğrencinin ödev dosyasını yükleyip puanlayabilmek istiyorum.
Kabul Kriterleri:
- Öğretmen, öğrencinin ödevini puanlayabilmelidir.
- Öğrenci, ödevini sisteme dosya olarak yükleyebilmelidir.

### US-3
Bir Öğrenci olarak, kendi notlarını ve devamsızlık durumunu görmek için sadece kendi notlarını ve devamsızlık bilgilerini görüntülemek istiyorum.
Kabul Kriterleri:
- Öğrenci, kendi notlarını ve devamsızlık durumunu görebilmelidir.
- Öğrenci, ödevlerini takip edebilmelidir.

### US-4
Bir Öğretmen olarak, dönem notunu hesaplamak için sınav ve performans notlarını kullanarak dönem notunu belirlemek istiyorum.
Kabul Kriterleri:
- Dönem notu, sınav ortalamasının %70'i ve performans notunun %30'u ile hesaplanmalıdır.
- Dönem not girişi tamamlandıktan sonra kilitlenmelidir.

### US-5
Bir Müdür Yardımcısı olarak, dönem notlarını düzenlemek için dönem not girişi kilitlendikten sonra notları değiştirebilmek istiyorum.
Kabul Kriterleri:
- Not girişi kilitlendikten sonra sadece müdür yardımcısı notları güncelleyebilmelidir.

### US-6
Bir Muhasebe olarak, öğrenci ücret tahsilatını takip etmek için yıllık ücretin taksit takibini yapmak istiyorum.
Kabul Kriterleri:
- Yıllık ücret 10 taksite bölünerek her ayın 5'inde tahsil edilmelidir.
- Kardeş indirimi %10 uygulanabilmelidir.

### US-7
Bir Muhasebe olarak, gecikmiş ödemeleri takip etmek için gecikmiş velilere otomatik hatırlatma göndermek istiyorum.
Kabul Kriterleri:
- Ödeme takibi yapılmalı ve geciken velilere hatırlatma gönderilmelidir.

### US-8
Bir Veli olarak, okul duyurularını ve bireysel mesajları almak için okuldan duyuru ve bireysel mesaj alabilmek istiyorum.
Kabul Kriterleri:
- Veli, okul tarafından gönderilen duyuruları görebilmelidir.
- Veli, öğretmenle mesai saatleri dışında mesaj gönderememelidir.

### US-9
Bir Veli olarak, öğrenci bilgilerini yönetmek için birden fazla çocuğun tek bir hesap altında görünmesini sağlamak istiyorum.
Kabul Kriterleri:
- Veli, tek bir hesap üzerinden birden fazla çocuğunun bilgilerine erişebilmelidir.

### US-10
Bir Sistem olarak, notları MEB e-Okul'a aktarmak için sisteme girilen notları MEB e-Okul'a aktarabilmek istiyorum.
Kabul Kriterleri:
- Not verileri MEB e-Okul formatına uygun olarak aktarılabilmelidir.

## Gizli Gereksinimler
- **Rol Bazlı Yetkilendirme:** Öğrenci, veli, öğretmen, idare ve muhasebe rolleri için erişim yetkileri (örneğin, öğrenci sadece kendi verilerini görebilmeli) kesin olarak tanımlanmalıdır.
- **Eşzamanlılık ve Performans:** Karne gününde 450 velinin aynı anda sisteme erişmesi durumunda sistemin çökmemesi için yüksek eşzamanlılık kapasitesi sağlanmalıdır.
- **Denetim Kaydı (Audit Log):** Not girişi, devamsızlık kaydı ve ücret tahsilatı gibi kritik işlemlerin kim tarafından, ne zaman yapıldığı kayıt altına alınmalıdır.
- **Veri Güvenliği ve Gizlilik (KVKK):** Öğrenci ve velilere ait tüm kişisel veriler (isim, iletişim, notlar) KVKK standartlarına uygun olarak şifrelenmeli ve yetkisiz erişime karşı korunmalıdır.
- **İletişim Güvenliği:** Öğretmen-veli yazışmalarında, mesai saatleri dışındaki bildirimlerin otomatik olarak engellenmesi için zaman bazlı kısıtlamalar uygulanmalıdır.
- **Entegrasyon Güvenliği:** iyzico ödeme entegrasyonu ve SMS bildirim servisi ile veri alışverişi yapılırken API anahtarları ve bağlantı güvenliği en üst düzeyde tutulmalıdır.
