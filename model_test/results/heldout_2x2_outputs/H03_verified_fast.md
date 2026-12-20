# H03 — VERIFIED_FAST (özel sürücü kursu) | 48.96s

- SHA-256: `ff7cee75fdff` | Story: 13 | Gizli: 7 | Bir Sistem Olarak: 0 | Kalan Totoloji: 0 | Eski Kural Temiz: True
- Doğrulanan Kanıt: 13/13 | Kapsama: 5 → 0 (+5 story) | Tetikleyiciler: kvkk_hassas_veri, rbac_yetkilendirme, denetim_kaydi_audit, eszamanlilik_cakisma, yasal_saklama_arsiv, yedekleme_kurtarma, hesap_ve_link_guvenligi

## User Story Listesi

### US-1
Bir kayıt sekreteri olarak, kursiyer kayıt işlemlerini başlatmak için kursiyer evraklarını tarayarak kayıt açmak istiyorum.
Kabul Kriterleri:
- Kayıt açılırken kursiyer ad soyad, TC kimlik no, telefon, ehliyet sınıfı bilgileri sisteme girilir.
- Kayıt açılırken kursiyer sağlık raporu, adli sicil kaydı, öğrenim belgesi ve biyometrik fotoğraf sisteme yüklenir.
> **Kanıt (Doğrulandı — Tur 6):** "Kursiyer gelince sekreter evraklarını tarayıp kaydı açıyor"

### US-2
Bir kayıt sekreteri olarak, kursiyer için ödeme planı oluşturmak için kayıt sırasında taksit planını oluşturmak istiyorum.
Kabul Kriterleri:
- Taksit planı oluşturulurken iyzico ödeme sistemi ile entegrasyon sağlanır.
> **Kanıt (Doğrulandı — Tur 6):** "Kursiyer gelince sekreter evraklarını tarayıp kaydı açıyor, taksit planı yapıyo."

### US-3
Bir kayıt sekreteri olarak, direksiyon dersi planlamak için teorik sınavı geçen kursiyer için eğitmen ve araç seçip ders randevusu oluşturmak istiyorum.
Kabul Kriterleri:
- Direksiyon dersi planlanırken aynı araca veya aynı eğitmene aynı saatte birden fazla ders atanmaz.
- B sınıfı kursiyer için zorunlu direksiyon ders saati 16 saattir.
> **Kanıt (Doğrulandı — Tur 6):** "Teorik sınavı geçen kursiyer için sekreter uygun eğitmen ve eğitim aracını seçip direksiyon dersi randevusu oluşturuyo."

### US-4
Bir direksiyon eğitmeni olarak, ders katılımını kaydetmek için ders sırasında öğrencinin katılımını ve çalışılan konuyu işaretlemek istiyorum.
Kabul Kriterleri:
- Eğitmen, yalnızca kendi öğrencilerine ait ders programını görüntüleyebilir.
> **Kanıt (Doğrulandı — Tur 6):** "Eğitmen de derse girince öğrencinin geldiğini ve hangi konuyu çalıştığını işaretliyo."

### US-5
Bir kursiyer olarak, ders ve sınav durumunu takip etmek için mobil web üzerinden ders, sınav ve taksit durumunu görüntülemek istiyorum.
Kabul Kriterleri:
- Kursiyer, mobil web tarayıcısı üzerinden sistemin tüm fonksiyonlarını kullanabilmelidir.
> **Kanıt (Doğrulandı — Tur 16):** "Kursiyer telefondan web'e girip kalan dersini ve taksitini görsün yeter, ayrı uygulama şart değil."

### US-6
Bir kursiyer olarak, ders iptali durumunu yönetmek için ders iptali durumunda ders hakkının yanıp yanmadığını kontrol etmek istiyorum.
Kabul Kriterleri:
- Direksiyon dersi en geç 24 saat önce iptal edilmezse ders hakkı yanmış olarak kaydedilir.
> **Kanıt (Doğrulandı — Tur 14):** "Öğrenci direksiyon dersini en geç 24 saat önce iptal etmezse o ders hakkı yanmış sayılsın, habersiz gelmeyen çok oluyo."

### US-7
Bir kursiyer olarak, sınav ve ders listesini devlet sistemine aktarmak için MEBBİS sistemine uyumlu kursiyer ve ders listesini aktarmak istiyorum.
Kabul Kriterleri:
- Sistem, MEBBİS uyumlu veri aktarımı yapabilmelidir.
> **Kanıt (Doğrulandı — Tur 12):** "Devletin MEBBİS sistemine kursiyer ve ders listesini aktarıyoz, oraya uyumlu dışa aktarım ya da bağlantı olsa süper olur."

### US-8
Bir kursiyer olarak, ders ve sınav hatırlatması almak için ders ve sınav tarihinden bir gün önce otomatik SMS almak istiyorum.
Kabul Kriterleri:
- SMS servisi entegrasyonu ile ders ve sınav hatırlatmaları gönderilir.
> **Kanıt (Doğrulandı — Tur 12):** "Ders ve sınavdan 1 gün önce kursiyere otomatik SMS gitsin."

### US-9
Bir kursiyer olarak, ders ve sınavdan 1 gün önce bilgilendirilmek için ders ve sınav hatırlatma SMS'i göndermek istiyorum.
Kabul Kriterleri:
- SMS bildirimi, ders ve sınav tarihinden tam 1 gün önce tetiklenmelidir.
> **Kanıt (Doğrulandı — Tur 12):** "ders ve sınavdan 1 gün önce kursiyere otomatik SMS gitsin."

### US-10
Bir kursiyer olarak, ödemeleri taksitlendirmek için iyzico üzerinden kredi kartı taksit tahsilatı yapmak istiyorum.
Kabul Kriterleri:
- Taksit tahsilatı işlemi iyzico entegrasyonu ile gerçekleştirilmelidir.
> **Kanıt (Doğrulandı — Tur 12):** "Kredi kartı taksit tahsilatı için iyzico kullanıyoz,"

### US-11
Bir kayıt sekreteri olarak, çakışmaları önlemek için aynı anda araç/eğitmen çakışmasını engellemek istiyorum.
Kabul Kriterleri:
- İki kayıt sekreteri eşzamanlı planlama yaparken araç/eğitmen çakışması oluşmamalıdır.
> **Kanıt (Doğrulandı — Tur 2):** "aynı saatte aynı arabaya iki öğrenci yazıldığı oluyo çok rezil oluyoz."

### US-12
Bir kayıt sekreteri olarak, kursiyer bilgilerini kaydetmek için kursiyer ad soyad, TC kimlik no, telefon, ehliyet sınıfı kaydetmek istiyorum.
Kabul Kriterleri:
- Kursiyer kaydında Ad Soyad, TC Kimlik No, Telefon ve Ehliyet Sınıfı (B/A2/C) bilgileri eksiksiz tutulmalıdır.
> **Kanıt (Doğrulandı — Tur 8):** "Ad soyad, TC kimlik no, telefon, ehliyet sınıfı (B, A2, C gibi), sağlık raporu, adli sicil kaydı, öğrenim belgesi, biyometrik fotoğraf, yazılı ve direksiyon sınav hakları bi de ödeme taksitleri."

### US-13
Bir direksiyon eğitmeni olarak, ders saatlerini ve sınav haklarını takip etmek için kursiyer dosyasındaki yazılı ve direksiyon sınav haklarını görüntülemek istiyorum.
Kabul Kriterleri:
- B sınıfında 16 saat direksiyon dersi zorunlu.
- Öğrenci teorik sınavı geçmeden direksiyon dersi planlanamasın.
> **Kanıt (Doğrulandı — Tur 4, Tur 6, Tur 8):** "yazılı ve direksiyon sınav hakları bi de ödeme taksitleri."

## Gizli Gereksinimler
- **KVKK ve Hassas Veri Güvenliği:** TC kimlik no, sağlık raporu, adli sicil kaydı gibi hassas kişisel veriler KVKK gereği şifrelenerek saklanmalı ve erişimi sıkı denetim altında tutulmalıdır. *(Kural: `kvkk_hassas_veri`)*
- **Rol Bazlı Erişim Kontrolü (RBAC):** Eğitmenlerin yalnızca kendi öğrencilerine ait ders programlarını görmesi, muhasebe ve ödeme bilgilerine erişiminin engellenmesi gerekmektedir. *(Kural: `rbac_yetkilendirme`)*
- **İşlem Denetim Kaydı (Audit Log):** Ders iptali gibi kritik işlemlerin, ders hakkının yanması gibi durumların kim tarafından ve ne zaman yapıldığı kayıt altına alınmalıdır. *(Kural: `denetim_kaydi_audit`)*
- **Eşzamanlı Kaynak Çakışma Önleme:** İki sekreterin aynı anda ders planlaması yaparken aynı araç veya eğitmenin aynı saatte atanmasını engelleyecek mekanizma kurulmalıdır. *(Kural: `eszamanlilik_cakisma`)*
- **Yasal Belge Arşivleme ve Mevzuata Uygunluk:** MEBBİS entegrasyonu ve finansal kayıtlar, yasal mevzuatlar gerektirdiği süre boyunca silinemez biçimde arşivlenmelidir. *(Kural: `yasal_saklama_arsiv`)*
- **Dış Kullanıcı Güvenliği ve Erişim:** Kursiyerlerin mobil web üzerinden sisteme erişimi, güvenli oturum yönetimi ve kimlik doğrulama mekanizmaları ile korunmalıdır. *(Kural: `hesap_ve_link_guvenligi`)*
- **Veri Bütünlüğü ve Felaket Kurtarma:** Sistem, müşteri verilerini (kayıtlar, finansal işlemler, ders/fotoğraf kayıtları) donanım arızası veya veri kaybına karşı düzenli ve otomatik olarak yedeklemeli ve bu yedeklerden hızlı kurtarma (Disaster Recovery) yeteneğine sahip olmalıdır. *(Kural: `yedekleme_kurtarma`)*
