## User Story Listesi

### US-1
Bir sekreter olarak, randevu alabilmek için telefon veya web sitesi üzerinden randevu kaydı oluşturmak istiyorum.
Kabul Kriterleri:
- Her şubede iki sekreter randevu alabilir.
- 12 doktorun farklı şubelerdeki çalışma düzeni sisteme girilebilir.

### US-2
Bir hasta olarak, randevu alabilmek için web sitesi üzerinden randevu oluşturmak istiyorum.
Kabul Kriterleri:
- Hasta, kendi randevularını web sitesi üzerinden görüntüleyebilir.
- Hasta, web sitesi üzerinden randevusunu iptal edebilir.

### US-3
Bir doktor olarak, sadece kendi hastalarının dosyasını görebilmek için rol bazlı dosya erişimi sağlamak istiyorum.
Kabul Kriterleri:
- Doktor, yalnızca kendi hastalarına ait kayıtları görüntüleyebilir.
- Sistem, doktorun çalışma takvimine göre erişimi kısıtlamalıdır.

### US-4
Bir sekreter olarak, randevu hatırlatması yapmak için randevu öncesi otomatik SMS göndermek istiyorum.
Kabul Kriterleri:
- Randevu öncesi 1 gün önceden SMS gönderimi yapılmalıdır.
- Otomatik SMS hatırlatma özelliği aktif olmalıdır.

### US-5
Bir sekreter olarak, devamsız hastaları takip etmek için üç kez gelmeyen hastaya peşin depozito uyarısı vermek istiyorum.
Kabul Kriterleri:
- Üç kez randevuya gelmeyen hasta kaydı sistem tarafından tespit edilmelidir.
- Sistem, sekretere depozito isteme uyarısı vermelidir.

### US-6
Bir sekreter olarak, randevu iptalini yönetmek için randevu iptalini 24 saat öncesine kadar sisteme kaydetmek istiyorum.
Kabul Kriterleri:
- Randevu iptali en geç 24 saat öncesine kadar yapılabilmelidir.
- İptal tarihi sistemde doğru şekilde kaydedilmelidir.

### US-7
Bir sekreter olarak, randevu süresini ayarlamak için tedavi tipine göre dinamik randevu süresi belirlemek istiyorum.
Kabul Kriterleri:
- Muayene randevusu 15 dakika olmalıdır.
- Dolgu randevusu 30 dakika olmalıdır.

### US-8
Bir sekreter olarak, hasta bilgilerini yönetmek için Ad, soyad, telefon, TC kimlik numarası, alerjiler, kronik hastalıklar ve tedavi geçmişi kaydetmek istiyorum.
Kabul Kriterleri:
- TC kimlik numarası zorunlu veri alanıdır.
- Alerjiler ve kronik hastalıklar hasta profiline kaydedilmelidir.

### US-9
Bir sekreter olarak, röntgen görüntüsüne erişmek için Dentsoft programındaki röntgen görüntüsünü hasta dosyasından açmak istiyorum.
Kabul Kriterleri:
- Dentsoft entegrasyonu sağlanmalıdır.
- Görüntü, hasta dosyasından erişilebilir olmalıdır.

### US-10
Bir sekreter olarak, finansal işlemleri yönetmek için nakit ve kart ödemelerini kaydetmek ve sigorta faturalarını e-Arşiv olarak oluşturmak istiyorum.
Kabul Kriterleri:
- Anlaşmalı sigortalı hastalar için fatura kesimi yapılmalıdır.
- Faturalar e-Arşiv formatında oluşturulmalıdır.

### US-11
Bir sekreter olarak, muhasebe entegrasyonu sağlamak için Paraşüt muhasebe yazılımına fatura verilerini aktarmak istiyorum.
Kabul Kriterleri:
- Paraşüt entegrasyonu sağlanmalıdır.
- Finansal veriler otomatik olarak aktarılmalıdır.

## Gizli Gereksinimler
- **KVKK ve Hassas Veri Güvenliği:** TC kimlik numarası, alerjiler ve kronik hastalıklar gibi hassas sağlık verileri KVKK'ya uygun şifreleme ile saklanmalı ve yetkisiz erişime kapatılmalıdır.
- **Rol Bazlı Yetkilendirme:** Doktorlar sadece kendi hastalarının verisine, sekreterler ise tüm şube/hasta verisine erişebilmeli; yetki matrisi net tanımlanmalıdır.
- **Denetim Kaydı (Audit Log):** Kim, ne zaman, hangi hastanın kaydını değiştirdi (örneğin, randevu iptali, depozito uyarısı) bu eylemlerin tam kaydı tutulmalıdır.
- **Eşzamanlılık ve Çakışma Kontrolü:** 10-15 kişinin aynı anda kullandığı ortamda, aynı doktorun aynı saatteki randevusunun çakışmaması için kilitlenme mekanizması olmalıdır.
- **Veri Bütünlüğü ve Yedekleme:** Tüm hasta, randevu ve finansal veriler düzenli ve otomatik olarak yedeklenmeli; veri kaybı durumunda geri yükleme yapılabilmelidir.
- **Çevrimdışı/Senkronizasyon Riski:** Şubeler arası veya internet kesintisi durumunda veri girişi yapılabilmeli ve bağlantı geldiğinde otomatik olarak senkronize edilmelidir.
