## User Story Listesi

### US-1
Bir hasta olarak, randevu tarihini unutmamak için otomatik SMS hatırlatma almak istiyorum.
Kabul Kriterleri:
- Sistem, randevu tarihinden 1 gün önce otomatik olarak SMS gönderir.
- SMS mesajında randevu tarihi ve saat bilgisi yer alır.

### US-2
Bir sekreter olarak, üç kez gelmeyen hastadan peşin depozito talep etmek için sistemsel uyarı almak istiyorum.
Kabul Kriterleri:
- Hasta 3. defa randevuya gelmediğinde sistem sekreteri uyarır.
- Depozito talebi oluşturulduğunda ilgili hasta dosyasına işaretlenir.

### US-3
Bir sekreter veya doktor olarak, hastanın kişisel bilgilerini ve tıbbi geçmişini tutmak için veri giriş ekranı kullanmak istiyorum.
Kabul Kriterleri:
- Ad, soyad, telefon, TC kimlik numarası alanları eksiksiz girilebilir.
- Alerji, kronik hastalık, tedavi geçmişi ve röntgen görüntüleri bilgileri kayıt altına alınır.

### US-4
Bir doktor veya sekreter olarak, röntgen görüntülerini Dentsoft'tan hasta dosyasında açmak için entegrasyon yapmak istiyorum.
Kabul Kriterleri:
- Dentsoft'taki görüntüler hasta dosyasından erişilebilir hale getirilir.
- Görüntüler doğrudan sistemde görüntülenebilir ve kaydedilebilir.

### US-5
Bir sekreter veya doktor olarak, ödeme ve fatura bilgilerini tutmak için ödeme ekranı kullanmak istiyorum.
Kabul Kriterleri:
- Nakit, kart ve sigorta seçenekleri ile ödeme alınabilir.
- Sigorta faturası e-Arşiv'e gönderilir ve Paraşüt sistemine aktarılır.

### US-6
Bir hasta olarak, randevu almak, görüntülemek ve iptal etmek için web sitesi üzerinden erişim sağlamak istiyorum.
Kabul Kriterleri:
- Hasta web sitesine giriş yaparak randevu oluşturabilir.
- Randevular listelenip iptal edilebilir.

### US-7
Bir doktor olarak, sadece kendi hastalarının dosyalarını görüntülemek için erişim kontrolü sağlamak istiyorum.
Kabul Kriterleri:
- Doktorlar sadece kendi atadığı randevuları ve hastaları görebilir.
- Başka bir doktora ait hasta dosyasına erişim engellenir.

### US-8
Bir hasta veya sekreter olarak, en geç 24 saat öncesine kadar randevu iptali yapabilmesi için sistemsel kural uygulamak istiyorum.
Kabul Kriterleri:
- Randevu iptali 24 saat önceden yapılabilmektedir.
- 24 saat sonrası iptal talebi reddedilir veya otomatik olarak iptal edilmez.

## Gizli Gereksinimler
- **KVKK ve Güvenlik:** Hastaların kişisel verileri (TC kimlik numarası, telefon) KVKK uyumlu şekilde saklanmalı ve sadece yetkili kullanıcılar erişebilir; şifreleme zorunludur.
- **Performans ve Eşzamanlılık:** Sistem aynı anda 15 kullanıcının randevu işlemlerini yapmasını desteklemeli ve çökmemelidir.
- **Veri Yedekleme:** Hasta dosyaları ve finansal veriler düzenli olarak yedeklenmeli ve geri yüklenmelidir.
- **Denetim Kaydı:** Tüm sistemde yapılan değişiklikler (randevu iptali, veri girişi) kimin ne zaman yaptığını kaydetmelidir.
- **Web Sitesi Erişilebilirliği:** Hasta web sitesinin randevu işlemleri için 7/24 erişilebilir olmalıdır.