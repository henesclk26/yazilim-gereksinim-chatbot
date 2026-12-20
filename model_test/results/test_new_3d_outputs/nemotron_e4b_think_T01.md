## User Story Listesi

### US-1
Bir hasta olarak, web sitesi üzerinden randevu alabilmek için online randevu sistemi istiyorum.
Kabul Kriterleri:
- Hasta, web sitesi üzerinden müsait doktor ve şube seçerek randevu alabilmelidir.
- Hasta, kendi randevularını web sitesi üzerinden görüntüleyebilmelidir.
- Hasta, web sitesi üzerinden randevusunu iptal edebilmelidir.

### US-2
Bir hasta olarak, randevu iptali için en geç 24 saat öncesine kadar iptal edebilmek istiyorum.
Kabul Kriterleri:
- Sistem, randevu iptalinin 24 saat öncesine kadar yapılabilir olduğunu kontrol etmelidir.
- 24 saatten daha az süre kala yapılan iptal talebi reddedilmelidir.

### US-3
Bir sekreter olarak, randevu hatırlatması için sistemin otomatik SMS göndermesini istiyorum.
Kabul Kriterleri:
- Sistem, randevudan bir gün önce hastaya otomatik SMS göndermelidir.
- Sekreter, SMS hatırlatma özelliğini manuel olarak tetikleyebilmelidir.

### US-4
Bir sekreter olarak, üç kez randevuya gelmeyen hastalar için sistemin peşin depozito istemesi konusunda uyarı vermesini istiyorum.
Kabul Kriterleri:
- Sistem, hastanın randevuya gelmeme sayısını takip etmelidir.
- Üç kez gelmeyen hastanın kaydında sistem, depozito talep uyarısı göstermelidir.

### US-5
Bir sekreter olarak, farklı tedavi türlerine göre (muayene, dolgu, kanal tedavisi) dinamik randevu süreleri belirleyebilmek istiyorum.
Kabul Kriterleri:
- Sekreter, tedavi türüne göre (örneğin, muayene 15 dk, dolgu 30 dk) randevu süresini tanımlayabilmelidir.
- Doktor, gerektiğinde tanımlanmış randevu süresini uzatabilmelidir.

### US-6
Bir doktor olarak, yalnızca kendi hastalarının dosyasını görüntüleyebilmek istiyorum.
Kabul Kriterleri:
- Sistem, doktorun yetkisine göre sadece kendisine atanmış hastaların verilerini göstermelidir.
- Doktor, diğer doktorlara ait hasta bilgilerine erişememelidir.

### US-7
Bir sekreter olarak, hasta bilgilerini (Ad, Soyad, Telefon, TC Kimlik No, Alerjiler, Kronik Hastalıklar, Tedavi Geçmişi) sisteme girebilmek istiyorum.
Kabul Kriterleri:
- Sistem, belirtilen tüm hasta bilgilerini güvenli bir şekilde saklamalıdır.
- Sekreter, hasta bilgilerini düzenleyebilmelidir.

### US-8
Bir sekreter olarak, röntgen görüntülerini hasta dosyasından Dentsoft programı üzerinden açabilmek istiyorum.
Kabul Kriterleri:
- Sistem, hasta dosyasından Dentsoft programındaki ilgili röntgen görüntüsüne bağlantı kurabilmelidir.
- Görüntü açma işlemi, ilgili hasta kaydı üzerinden tetiklenmelidir.

### US-9
Bir muhasebe görevlisi olarak, sigortalı hastalar için kesilen faturaların e-Arşiv olarak oluşturulmasını ve Paraşüt sistemine aktarılmasını istiyorum.
Kabul Kriterleri:
- Sistem, anlaşmalı sigortalı hastalar için e-Arşiv fatura oluşturabilmelidir.
- Oluşturulan faturalar, Paraşüt muhasebe sistemine otomatik olarak aktarılmalıdır.

## Gizli Gereksinimler
- **KVKK ve Kişisel Veri Güvenliği:** TC Kimlik No, alerji ve kronik hastalık gibi hassas kişisel veriler KVKK'ya uygun şifreleme ve erişim kontrolü ile saklanmalıdır.
- **Yetkilendirme ve Rol Tabanlı Erişim:** Sekreter, Doktor ve Yönetici gibi roller tanımlanmalı; her rolün sadece görev tanımına uygun verilere erişimi sağlanmalıdır (Örn: Doktor sadece kendi hastası).
- **Denetim Kaydı (Audit Trail):** Kimin, ne zaman, hangi hasta kaydını (randevu değişikliği, bilgi güncelleme vb.) değiştirdiğine dair detaylı kayıt tutulmalıdır.
- **Eşzamanlı Kullanım Kontrolü:** 10-15 kullanıcının aynı anda randevu takvimini değiştirmesi durumunda çakışma (çift randevu) önlenmelidir.
- **Veri Yedekleme ve Felaket Kurtarma:** Tüm hasta ve randevu verileri düzenli olarak yedeklenmeli ve sistem kesintisi durumunda hızlı geri yükleme yapılabilmelidir.
- **Güvenli Ödeme İşlemleri:** Kartlı ödeme alımı için PCI DSS uyumlu güvenli ödeme entegrasyonu kullanılmalıdır.
- **Çok Şube Yönetimi:** Sistem, üç farklı şubenin (lokasyon) randevu takvimlerini ve operasyonel verilerini tek bir merkezi yapı üzerinden yönetebilmelidir.