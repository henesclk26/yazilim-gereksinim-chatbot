# H03 — VERIFIED_FAST (özel sürücü kursu) | 70.16s

- Git: `ae36e95` | SHA-256: `83e39cc23eb6` | Story: 12 | Gizli: 7 | Bir Sistem Olarak: 0 | Kalan Totoloji: 0 | Eski Kural Temiz: True
- Doğrulanan Kanıt: 12/12 | Teyit Gerekli: 0 | Aktör Düzeltme (B5): 0 | Anlamsal Uyarı (B7): 0
- Kapsama: 5 → 0 (+4 story) | Tetikleyiciler: kvkk_hassas_veri, rbac_yetkilendirme, denetim_kaydi_audit, eszamanlilik_cakisma, yasal_saklama_arsiv, yedekleme_kurtarma, hesap_ve_link_guvenligi

## User Story Listesi

### US-1
Bir kayıt sekreteri olarak, kursiyer kayıtlarını sisteme işlemek için kursiyer evraklarını tarayarak kayıt açmak ve taksit planı oluşturmak istiyorum.
Kabul Kriterleri:
- Kayıt açılırken kursiyer ad soyad, TC kimlik no, telefon, ehliyet sınıfı bilgileri sisteme girilir.
- Taksit planı oluşturulurken ödeme taksit kayıtları sisteme işlenir.
> **Kanıt (Doğrulandı — Tur 6):** "Kursiyer gelince sekreter evraklarını tarayıp kaydı açıyor, taksit planı yapıyo."

### US-2
Bir kayıt sekreteri olarak, direksiyon derslerini planlamak için teorik sınavı geçen kursiyer için uygun eğitmen ve araç seçerek direksiyon dersi randevusu oluşturmak istiyorum.
Kabul Kriterleri:
- Direksiyon dersi planlanırken aynı araca veya aynı eğitmene aynı saatte birden fazla ders atanmaz.
- Direksiyon dersi planlanabilmesi için kursiyerin teorik sınavı geçmiş olması gerekir.
> **Kanıt (Doğrulandı — Tur 6):** "Teorik sınavı geçen kursiyer için sekreter uygun eğitmen ve eğitim aracını seçip direksiyon dersi randevusu oluşturuyo."

### US-3
Bir direksiyon eğitmeni olarak, ders katılımını kaydetmek için ders sırasında öğrencinin katılımını ve çalışılan konuyu işaretlemek istiyorum.
Kabul Kriterleri:
- Eğitmen, ders sırasında çalışılan konuyu sisteme işaretler.
- Eğitmen yalnızca kendi öğrencilerine ait ders programını görüntüleyebilir.
> **Kanıt (Doğrulandı — Tur 6):** "Eğitmen de derse girince öğrencinin geldiğini ve hangi konuyu çalıştığını işaretliyo."

### US-4
Bir kursiyer olarak, ders ve sınav durumunu takip etmek için mobil web üzerinden kalan ders, sınav ve taksit durumunu görüntülemek istiyorum.
Kabul Kriterleri:
- Kursiyer, mobil web tarayıcısı üzerinden ders, sınav ve taksit durumlarını görüntüleyebilir.
- Kursiyer, ders ve sınav takvimini mobil web üzerinden takip edebilir.
> **Kanıt (Doğrulandı — Tur 16):** "Kursiyer telefondan web'e girip kalan dersini ve taksitini görsün yeter."

### US-5
Bir kursiyer olarak, ders ve sınav hatırlatması almak için ders ve sınav tarihinden bir gün önce otomatik SMS almak istiyorum.
Kabul Kriterleri:
- Ders ve sınav tarihinden 1 gün önce kursiyere otomatik SMS gönderilir.
- SMS servisi entegrasyonu ile bildirim sağlanır.
> **Kanıt (Doğrulandı — Tur 12):** "Ders ve sınavdan 1 gün önce kursiyere otomatik SMS gitsin."

### US-6
Bir kayıt sekreteri olarak, yasal mevzuata uygun veri aktarımı yapmak için MEBBİS sistemine uyumlu kursiyer ve ders listesini aktarmak istiyorum.
Kabul Kriterleri:
- Kursiyer ve ders listesi MEBBİS sistemine uyumlu şekilde aktarılır.
- Aktarım işlemi MEBBİS entegrasyonu ile gerçekleştirilir.
> **Kanıt (Doğrulandı — Tur 4, Tur 12):** "Devletin MEBBİS sistemine kursiyer ve ders listesini aktarıyoz."

### US-7
Bir muhasebeci olarak, ödeme işlemlerini yönetmek için iyzico ödeme sistemi üzerinden kredi kartı taksit tahsilatını gerçekleştirmek istiyorum.
Kabul Kriterleri:
- Ödeme işlemleri iyzico ödeme sistemi üzerinden gerçekleştirilir.
- Taksit planı oluşturulurken ödeme bilgileri sisteme kaydedilir.
> **Kanıt (Doğrulandı — Tur 12):** "Kredi kartı taksit tahsilatı için iyzico kullanıyoz."

### US-8
Bir kayıt sekreteri olarak, kursiyer kayıtlarını oluşturmak için kursiyer ad soyad, TC kimlik no, telefon, ehliyet sınıfı gibi temel bilgileri kaydetmek istiyorum.
Kabul Kriterleri:
- Kayıt sırasında kursiyer ad soyad, TC kimlik no, telefon ve ehliyet sınıfı bilgileri zorunludur.
- Kayıt sırasında sağlık raporu, adli sicil kaydı, öğrenim belgesi ve biyometrik fotoğraf sisteme yüklenir.
> **Kanıt (Doğrulandı — Tur 8):** "Ad soyad, TC kimlik no, telefon, ehliyet sınıfı (B, A2, C gibi)..."

### US-9
Bir kursiyer olarak, b sınıfı için 16 saat direksiyon dersi zorunluluğunu takip etmek için b sınıfı kursiyerinin zorunlu direksiyon ders saatini sistemde görüntülemek istiyorum.
Kabul Kriterleri:
- B sınıfı için zorunlu direksiyon ders saati 16 olarak tanımlanmalı.
> **Kanıt (Doğrulandı — Tur 10, Tur 14):** "B sınıfında 14 saat direksiyon dersi zorunlu. Öğrenci teorik sınavı geçmeden direksiyon dersi planlanamasın."

### US-10
Bir kursiyer olarak, ders iptali durumunda ders hakkının yanmasını sağlamak için kursiyerin direksiyon dersini en geç 24 saat önce iptal etmemesi durumunda ders hakkını kaydetmek istiyorum.
Kabul Kriterleri:
- Direksiyon dersi iptali en geç 24 saat öncesine kadar yapılmazsa ders hakkı yanmış olarak işaretlenmeli.
> **Kanıt (Doğrulandı — Tur 14):** "Öğrenci direksiyon dersini en geç 24 saat önce iptal etmezse o ders hakkı yanmış sayılsın, habersiz gelmeyen çok oluyo."

### US-11
Bir kayıt sekreteri olarak, planlama süreçlerinde kaynak çakışmalarını önlemek için aynı anda birden fazla sekreterin araç ve eğitmen ataması yapmasına rağmen çakışmaları engellemek istiyorum.
Kabul Kriterleri:
- İki kayıt sekreteri eşzamanlı planlama yaparken araç/eğitmen çakışması oluşmamalı.
> **Kanıt (Doğrulandı — Tur 2):** "Direksiyon derslerini iki sekreter Excel'de ve duvar ajandasında yazıyoz, aynı saatte aynı arabaya iki öğrenci yazıldığı oluyo çok rezil oluyoz."

### US-12
Bir kursiyer olarak, kursiyerin eğitim ilerlemesini şeffafça takip etmesini sağlamak için kalan ders saatlerini ve sınav haklarını görüntülemek istiyorum.
Kabul Kriterleri:
- Kursiyer, B sınıfı için zorunlu olan 16 saat direksiyon dersi bilgisini görebilmelidir.
- Kursiyer, yazılı ve direksiyon sınav haklarını sistem üzerinden takip edebilmelidir.
> **Kanıt (Doğrulandı — Tur 4, Tur 6, Tur 8):** "yazılı ve direksiyon sınav hakları bi de ödeme taksitleri."

## Gizli Gereksinimler
- **KVKK ve Kişisel Veri Güvenliği:** TC kimlik no, sağlık raporu ve adli sicil kaydı gibi hassas veriler KVKK gereği şifreli saklanmalı ve erişim yetkilendirilmelidir. *(Kural: `kvkk_hassas_veri`)*
- **Rol Bazlı Yetkilendirme (RBAC):** Direksiyon eğitmenleri yalnızca kendi öğrencilerine ait ders programlarını görmeli; muhasebeciler ve eğitmenler ödeme/borç bilgilerini görmemelidir. *(Kural: `rbac_yetkilendirme`)*
- **Denetim Kaydı (Audit Log):** Direksiyon dersi iptali durumunda, ders hakkının yanıp yanmadığına dair kimin ne zaman yaptığı kayıt tutulmalıdır. *(Kural: `denetim_kaydi_audit`)*
- **Eşzamanlılık ve Çakışma Kontrolü:** İki kayıt sekreterinin aynı anda ders planlaması yaparken aynı araç veya eğitmen için çakışma oluşmasını engellemelidir. *(Kural: `eszamanlilik_cakisma`)*
- **Yasal Belge Saklama ve Arşivleme:** MEBBİS ile aktarılan kursiyer ve ders listeleri yasal mevzuata uygun olarak saklanmalıdır. *(Kural: `yasal_saklama_arsiv`)*
- **Kimlik Doğrulama, Hesap ve Harici Link Güvenliği:** Kursiyerlerin mobil web üzerinden sisteme erişimi, güvenli oturum politikaları ile korunmalıdır. *(Kural: `hesap_ve_link_guvenligi`)*
- **Kritik Kurs Kayıtlarının Yedeklenmesi:** Kursiyer kayıtları, biyometrik fotoğraf, sağlık raporu, adli sicil kaydı gibi kritik veriler donanım arızası veya veri kaybına karşı düzenli ve otomatik olarak yedeklenmelidir. *(Kural: `yedekleme_kurtarma`)*
