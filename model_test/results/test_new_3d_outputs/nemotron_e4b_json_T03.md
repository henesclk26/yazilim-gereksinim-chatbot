## User Story Listesi

### US-1
Bir öğretmen olarak, her derste yoklama almak için yoklama kaydı yapmak istiyorum.
Kabul Kriterleri:
- Öğretmen, her derste yoklama alabilmeli.
- Sistem, 10 günü geçen devamsızlıkta veliye otomatik bildirim göndermeli.

### US-2
Bir öğretmen olarak, ödev vermek ve puanlamak için öğrenci ödevini dosya olarak teslim edebilmeli istiyorum.
Kabul Kriterleri:
- Öğretmen, ödev için puan girebilmeli.
- Öğrenci, ödevini dosya olarak yükleyebilmeli.

### US-3
Bir öğrenci olarak, not ve devamsızlık takibini yapmak için not ve devamsızlık bilgilerini görüntülemek istiyorum.
Kabul Kriterleri:
- Öğrenci, sadece kendi notlarını ve devamsızlıklarını görmeli.
- Öğrenci, ödev takibini yapabilmeli.

### US-4
Bir öğrenci olarak, not hesaplamasını takip etmek için dönem notunu görüntülemek istiyorum.
Kabul Kriterleri:
- Dönem notu, sınav ortalamasının %70'i ve performans notunun %30'u ile hesaplanmalı.
- Dönem kapanınca not girişi kilitlenmeli.

### US-5
Bir müdür yardımcısı olarak, dönem notu değişikliklerini onaylamak için dönem notu kilitlendikten sonra notu değiştirebilmeli istiyorum.
Kabul Kriterleri:
- Not girişi kilitlendikten sonra sadece müdür yardımcısı değişiklik yapabilmeli.

### US-6
Bir veli olarak, okul duyurularını ve bireysel mesajları almak için öğretmenle mesai saatleri dışında mesajlaşabilmeli istiyorum.
Kabul Kriterleri:
- Veli, okul duyurularını görüntüleyebilmeli.
- Mesai saatleri dışında bildirim gönderimi engellenmeli.

### US-7
Bir muhasebe olarak, ücret tahsilatını takip etmek için tahsilat durumunu izlemek istiyorum.
Kabul Kriterleri:
- Yıllık ücret 10 taksitte, her ayın 5'inde tahsil edilmeli.
- Kardeş indirimi %10 uygulanmalı.

### US-8
Bir muhasebe olarak, gecikmiş ödemeleri takip etmek için gecikmiş velilere hatırlatma göndermek istiyorum.
Kabul Kriterleri:
- Geciken velilere otomatik hatırlatma gönderilmeli.
- Ödeme entegrasyonu iyzico üzerinden yapılmalı.

### US-9
Bir veli olarak, çocuğunun bilgilerini tek hesapta yönetmek için kardeş çocuklarının bilgilerini tek bir hesapta görüntülemek istiyorum.
Kabul Kriterleri:
- Veli, yalnızca kendi çocuğunun bilgilerini görmeli.
- Kardeşler tek bir hesap altında yönetilmeli.

### US-10
Bir idare olarak, notları resmi sisteme aktarmak için notları MEB e-Okul'a aktarabilmeli istiyorum.
Kabul Kriterleri:
- Notlar, MEB e-Okul'a aktarılabilir olmalı.
- Sistem yıl boyunca, özellikle sınav haftalarında açık kalmalı.

## Gizli Gereksinimler
- **Rol Bazlı Yetkilendirme:** Öğrenci, veli, öğretmen, idare ve muhasebe rollerinin yetki ve erişim kısıtlamaları (örn. öğrenci sadece kendi verisini görmeli) kesinlikle uygulanmalıdır.
- **KVKK ve Kişisel Veri Güvenliği:** Öğrenci ve veli kişisel verileri (isim, kimlik vb.) KVKK mevzuatına uygun olarak şifrelenmeli ve yetkisiz erişime karşı korunmalıdır.
- **Denetim Kaydı (Audit Log):** Not girişi kilitleme, not değişikliği (müdür yardımcısı tarafından) ve tahsilat işlemleri gibi kritik eylemlerin kim tarafından, ne zaman yapıldığı kayıt altına alınmalıdır.
- **Eşzamanlılık ve Çakışma Kontrolü:** Karne günü gibi yoğun dönemlerde (450 veli aynı anda giriş yaparken) veri tutarlılığını sağlamak için çakışma kontrol mekanizmaları zorunludur.
- **Veri Bütünlüğü ve Yedekleme:** Tüm öğrenci, not, devamsızlık ve finansal veriler düzenli ve güvenli bir şekilde yedeklenmeli, veri kaybı riski minimize edilmelidir.
- **Çevrimdışı/Güvenli Erişim:** Özellikle sınav haftaları gibi kritik dönemlerde sistemin kesintisiz çalışması hedeflenmeli; bağlantı kesintilerinde veri kaybını önleyecek mekanizmalar (varsa) düşünülmelidir.
