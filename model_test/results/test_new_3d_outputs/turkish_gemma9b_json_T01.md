## User Story Listesi

### US-1
Bir hasta olarak, randevu almak için telefonla beklememek için web sitesinden kendi randevusunu seçip onaylamak istiyorum.
Kabul Kriterleri:
- Hasta, web sitesinden uygun tarih ve saat seçebilir
- Seçilen randevu otomatik olarak doktor ve şube takviminde bloke olur
- Hasta SMS ile randevu onayı alır

### US-2
Bir hasta olarak, randevu değişikliğini kolay yapmak için randevuyu web sitesinden veya SMS ile iptal etmek/ertelemek istiyorum.
Kabul Kriterleri:
- Hasta, web sitesinden randevu iptali yapabilir
- SMS ile 'iptal' yazıp gönderince randevu iptal olur
- İptal edilen randevu 24 saat içinde başka hasta alabilir

### US-3
Bir sekreter olarak, doktor takvimini doğru yönetmek için doktorun çalışma günlerini ve saatlerini sisteme tek seferde girmek istiyorum.
Kabul Kriterleri:
- Doktorun haftalık çalışma programı tek bir ekrandan girilir
- Program girildiğinde ilgili şube ve doktor için uygun saatler otomatik işaretlenir
- Doktor programı değiştiğinde eski randevular otomatik iptal olmaz

### US-4
Bir sekreter olarak, randevu çakışmasını önlemek için aynı anda aynı doktor için birden fazla randevu oluşturmayı engellemek istiyorum.
Kabul Kriterleri:
- Sistem, aynı doktor için aynı saat aralığına iki randevu oluşturmaz
- Sekreter aynı saatte randevu oluşturmaya çalışırsa uyarı alır
- Acil durumlar için 'çakışan randevu' izni sadece şef sekreter verebilir

### US-5
Bir sekreter olarak, no-show hastaları takip etmek için üç kez gelmeyen hastayı sistemin otomatik işaretlemesi istiyorum.
Kabul Kriterleri:
- Sistem, gelmeyen hastayı otomatik olarak 'no-show' olarak işaretler
- Üç no-show sonrası hasta profili otomatik olarak 'depozito gerekli' durumuna geçer
- Sekreter, hasta kaydını açtığında bu durumu görür ve depozito talep edebilir

### US-6
Bir sekreter olarak, hasta geçmişine hızlı erişmek için TC kimlik numarası veya telefonla hasta kaydını açmak istiyorum.
Kabul Kriterleri:
- Sekreter, hasta TC kimlik numarasını girince tüm geçmiş randevular ve tedaviler listelenir
- Önceki röntgen görüntüleri Dentsoft'tan doğrudan görüntülenebilir
- Alerji ve kronik hastalık bilgileri tedavi ekranında görünür

### US-7
Bir doktor olarak, tedavi süresini esnek yönetmek için muayene sırasında randevu süresini manuel olarak uzatabilmek istiyorum.
Kabul Kriterleri:
- Doktor, hasta kaydındayken randevu süresini elle artırabilir
- Uzatılan süre, sonraki randevular için otomatik olarak blokelenir
- Sistem, uzatma yapıldığında sonraki doktora otomatik uyarı gönderir

### US-8
Bir sekreter olarak, ödeme işlemini hızlandırmak için sigortalı hastalar için otomatik fatura oluşturmak istiyorum.
Kabul Kriterleri:
- Sigortalı hasta kaydında anlaşmalı kurum seçilirse otomatik fatura oluşturulur
- Fatura e-Arşiv formatında hazırlanır ve muhasebe sistemine (Paraşüt) aktarılır
- Nakit/kart ödemeleri için fiş otomatik kesilir ve hasta SMS ile bilgilenir

### US-9
Bir sekreter olarak, çoklu şube yönetimi için şube değiştirmeden tüm şubelerdeki randevuları görmek istiyorum.
Kabul Kriterleri:
- Sekreter, 'tüm şubeler' görünümünü açınca tüm randevular tek ekranda listelenir
- Belirli bir doktorun tüm şubelerdeki programı aynı anda görülebilir
- Şube bazlı raporlar (günlük doluluk oranı gibi) alınabilir

### US-10
Bir sekreter olarak, eşzamanlı kullanımda veri kaybını önlemek için aynı anda yapılan değişikliklerde çakışmayı engellemek istiyorum.
Kabul Kriterleri:
- İki sekreter aynı hasta kaydını aynı anda açarsa biri 'kilitli' uyarısı alır
- Değişiklik yapıldığında sistem otomatik olarak kaydeder (autosave)
- Sunucu bağlantısı kesilirse son değişiklikler otomatik senkronize edilir

## Gizli Gereksinimler
- **KVKK Uyumluluğu:** Hasta verileri (TC kimlik, iletişim bilgileri) şifrelenerek saklanır ve yalnızca yetkili sekreterler/doktorlar erişebilir. Veri silme talepleri 30 gün içinde işlenir.
- **Rol Bazlı Erişim Kontrolü:** Sekreter, doktor ve hasta rollerine göre farklı menüler ve yetkiler tanımlanır. Doktorlar sadece kendi hastalarının kayıtlarını görebilir.
- **Denetim Kaydı (Audit Log):** Tüm kullanıcı işlemleri (randevu değişikliği, hasta güncelleme) kim, ne zaman, ne yaptı şeklinde loglanır. Loglar 1 yıl saklanır.
- **Çevrimdışı Çalışma Desteği:** İnternet kesintisinde sekreterler randevu oluşturabilir/iptal edebilir. Sistem çevrimiçi olduğunda tüm değişiklikler otomatik senkronize edilir.
- **Veri Bütünlüğü ve Yedekleme:** Hasta verileri ve randevu bilgileri her gün 00:00'da otomatik yedeklenir. Yedekler en az 7 gün saklanır.
- **Sistem Güvenliği ve Versiyonlama:** Uygulama güncellemeleri canlı sistemde test ortamında denenir. Kritik hatalarda önceki çalışır versiyona otomatik geri dönüş yapılabilir.
