## User Story Listesi

### US-1
Bir öğretmen olarak, her derste öğrenci devamsını kaydetmek için yoklama alabilmek istiyorum.
Kabul Kriterleri:
- Öğretmen ders başı veya sonunda yoklama işaretleyebilir ve verisi anında kaydedilir.
- Yoklama verisi tarih ve saat bilgisiyle birlikte saklanır.

### US-2
Bir veli olarak, çocuğumun devamsızlık süresi dolduğunda bilgilendirilmek için otomatik bildirim almak istiyorum.
Kabul Kriterleri:
- Devamsızlık 10 gün geçince veliye SMS gönderilir.
- Devamsızlık 20 gün geçince müdüre bildirimi gider.

### US-3
Bir öğretmen olarak, dönem sonu notunu doğru hesaplamak ve kilitlemek için sistem desteği istiyorum.
Kabul Kriterleri:
- Dönem notu sınav ortalamasının %70'i ile performansın %30'u üzerinden otomatik hesaplanır.
- Dönem kapanınca not girişi kilitlenir ve sadece müdür yardımcısı değiştirebilir.

### US-4
Bir öğrenci/öğretmen olarak, ödev yükleyip puanlamak için dosya paylaşımı istiyorum.
Kabul Kriterleri:
- Öğrenci ödev dosyasını sisteme yükleyebilir.
- Öğretmen dosyayı görüntüleyip puanlayabilir ve geri bildirim yapabilir.

### US-5
Bir öğretmen/veli olarak, duyuru ve mesajlaşma yapmak için iletişim kanalı istiyorum.
Kabul Kriterleri:
- Duyurular ve bireysel mesajlar gönderilebilir.
- Mesai saatleri dışında bildirim gönderilmez.

### US-6
Bir veli/muhasebe personeli olarak, ücret tahsilatını takip etmek için ödeme takibi istiyorum.
Kabul Kriterleri:
- Yıllık ücret 10 taksit halinde ayın 5'inde alınır ve takip edilir.
- Kardeş indirimi %10 otomatik uygulanır.
- Geciken velilere hatırlatma mesajı gider.

### US-7
Bir sistem yöneticisi olarak, dış sistemlerle veri aktarımı yapmak için entegrasyon istiyorum.
Kabul Kriterleri:
- Notlar MEB e-Okul formatında dışa aktarılabilir.
- Ödeme işlemi iyzico üzerinden yapılır.
- Bildirimler SMS kanalıyla gönderilir.

### US-8
Bir kullanıcı olarak, yoğun saatlerde sisteme erişebilmek için performanslı sistem istiyorum.
Kabul Kriterleri:
- Karne gününde 450 veli aynı anda giriş yapabilir.
- Sistem bu yük altında çökmez ve yanıt süresi kabul edilebilir seviyededir.

### US-9
Bir veli olarak, sadece kendi çocuğumun verilerini görebilmek için yetkilendirme istiyorum.
Kabul Kriterleri:
- Veli hesabı sadece kendi öğrencilerinin verilerini gösterir.
- Kardeşler tek hesap altında yönetilebilir ve birbirlerinin verileri görünmez.

## Gizli Gereksinimler
- **KVKK/Veri Koruma:** Öğrenci, veli ve personel kişisel bilgileri (TC kimlik no, adres vb.) şifrelenmiş olarak saklanmalı ve sadece yetkili kişiler erişebilmelidir.
- **Denetim Kaydı (Audit Log):** Not değişikliği veya kilit açma gibi kritik işlemler kim tarafından, ne zaman yapıldı bilgisi ile loglanmalıdır.
- **Veri Yedekleme:** Sınav ve dönem verileri gibi kritik bilgiler düzenli aralıklarla yedeklenerek veri kaybı riskine karşı korunmalıdır.
- **Güvenlik Politikası:** Kullanıcı girişleri için güçlü şifre politikası ve oturum süresi yönetimi (otomatik çıkış) güvenlik açısından gereklidir.
- **Veri Arşivleme:** Geçmiş dönemlerin verileri aktif kullanım alanından arşivlenerek sistem performansı korunmalıdır.
- **İletişim Saatleri Tanımı:** "Mesai saatleri" kavramı sisteme tanımlanmalı (örn. 09:00 - 18:00) ve bildirim motoru bu sınırları kontrol etmelidir.