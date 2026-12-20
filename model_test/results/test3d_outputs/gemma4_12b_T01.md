## User Story Listesi

### US-1
Bir hasta olarak, kliniğe gitmeden önce uygun boşlukları görüp randevu oluşturabilmek için web sitesi üzerinden online randevu almak istiyorum.
Kabul Kriterleri:
- Hasta; şube, doktor, tarih ve tedavi türü seçebilmelidir.
- Sistem, seçilen tedavi türüne göre uygun süreyi (örn: dolgu için 30 dk) otomatik olarak takvime yerleştirmelidir.
- Randevu oluşturulduğunda hasta onay mesajı almalıdır.

### US-2
Bir hasta olarak, randevumun detaylarını takip edebilmek için web sitesi üzerinden randevularımı görüntülemek ve iptal etmek istiyorum.
Kabul Kriterleri:
- Hasta, telefon numarası veya T.C. Kimlik No ile giriş yaparak randevularını listeleyebilmelidir.
- Randevu iptal işlemi, randevu saatinden en az 24 saat önce yapılmaya uygun olmalıdır.
- 24 saatten az kalan randevular için sistem iptal işlemini engellemelidir.

### US-3
Bir sekreter olarak, hastaların randevularını manuel takip etmek yerine otomatik hatırlatma yapmak için sistemin SMS göndermesini istiyorum.
Kabul Kriterleri:
- Sistem, randevu tarihinden 1 gün önce hastaya otomatik SMS göndermelidir.
- SMS içeriğinde randevu saati ve şube bilgisi yer almalıdır.

### US-4
Bir sekreter olarak, sık randevuya gelmeyen hastaları tespit edebilmek için sistemin "depozito" uyarısı vermesini istiyorum.
Kabul Kriterleri:
- Sistem, randevuya gelmeyen (no-show) hasta sayısını takip etmelidir.
- Üç kez randevuya gelmeyen hastalar için sistem sekreter ekranında "Depozito Gerekiyor" uyarısı göstermelidir.

### US-5
Bir sekreter olarak, hastaların tıbbi geçmişini hızlıca incelemek için hasta kartında alerji, kronik hastalık ve tedavi geçmişi bilgilerini görmek istiyorum.
Kabul Kriterleri:
- Hasta kartında; Ad, Soyad, Tel, TC No, Alerji, Kronik Hastalık ve Geçmiş Tedaviler alanları bulunmalıdır.
- Hasta kartı üzerinden geçmiş tedaviler kronolojik olarak listelenmelidir.

### US-6
Bir doktor olarak, hastanın röntgen görüntülerini dosya içinde aramak yerine doğrudan sistem üzerinden görüntülemek istiyorum.
Kabul Kriterleri:
- Sistem, Dentsoft yazılımındaki görüntülere erişebilecek bir entegrasyon veya linkleme yapısı sunmalıdır.
- Doktor, hasta dosyasını açtığında röntgen görüntülerini görüntüleyebilmelidir.

### US-7
Bir sekreter olarak, ödeme işlemlerini yönetmek ve muhasebe süreçlerini hızlandırmak için nakit/kart ödemesi alıp e-Arşiv fatura kesebilmek istiyorum.
Kabul Kriterleri:
- Sistem nakit ve kredi kartı ödeme tiplerini desteklemelidir.
- Sigortalı hastalar için fatura kesme modülü bulunmalıdır.
- Kesilen faturalar e-Arşiv olarak gönderilmeli ve Paraşüt platformuna aktarılmalıdır.

### US-8
Bir doktor olarak, hasta mahremiyetini korumak için sadece kendi hastalarımın dosyalarını görebilmek istiyorum.
Kabul Kriterleri:
- Sistem, doktor bazlı yetkilendirme yapmalıdır.
- Bir doktor, sadece kendi üzerine atanmış veya kendi baktığı hastaların kayıtlarını görüntüleyebilmelidir.

## Gizli Gereksinimler
- **KVKK ve Veri Güvenliği:** T.C. Kimlik No, telefon ve özellikle sağlık verileri (alerji, röntgen, tedavi geçmişi) yüksek güvenlikli şifreleme ile saklanmalı ve sadece yetkili personel (ilgili doktor/sekreter) tarafından erişilebilir olmalıdır.
- **Eşzamanlılık Kontrolü (Concurrency Control):** Üç farklı şubede 10-15 kişi aynı anda sisteme gireceği için, aynı dakika içinde aynı doktorun aynı saatine iki farklı sekreterin randevu yazmasını engelleyen bir kilit mekanizması olmalıdır.
- **Loglama ve Denetim Kaydı (Audit Log):** Sağlık verilerine erişim ve yapılan tıbbi müdahaleler (randevu iptali, dosya görüntüleme vb.) sistemde kullanıcı bazlı ve zaman damgalı olarak kayıt altına alınmalıdır.
- **Yedekleme ve Süreklilik:** Klinik operasyonunun durmaması için veritabanı günlük olarak yedeklenmeli ve sistemin yüksek erişilebilirlik (high availability) standartlarında çalışması sağlanmalıdır.
- **Entegrasyon Standartları:** Dentsoft ve Paraşüt sistemleri ile yapılacak entegrasyonların veri kaybı yaşamadan, gerçek zamanlı veya periyodik olarak senkronize olması gerekmektedir.