# H03 — VERIFIED_DEEP (özel sürücü kursu) | 69.75s

- SHA-256: `ff7cee75fdff` | Story: 13 | Gizli: 7 | Bir Sistem Olarak: 0 | Kalan Totoloji: 0 | Eski Kural Temiz: True
- Doğrulanan Kanıt: 13/13 | Kapsama: 4 → 0 (+4 story) | Tetikleyiciler: kvkk_hassas_veri, rbac_yetkilendirme, denetim_kaydi_audit, eszamanlilik_cakisma, yasal_saklama_arsiv, yedekleme_kurtarma, hesap_ve_link_guvenligi

## User Story Listesi

### US-1
Bir kayıt sekreteri olarak, kursiyer kayıtlarını sisteme işlemek için kursiyer evraklarını tarayarak kayıt açmak istiyorum.
Kabul Kriterleri:
- Kayıt açılırken kursiyer ad soyad, TC kimlik no, telefon ve ehliyet sınıfı bilgileri girilir.
- Kayıt açılırken kursiyer için taksit planı oluşturulur.
> **Kanıt (Doğrulandı — Tur 6):** "Kursiyer gelince sekreter evraklarını tarayıp kaydı açıyor, taksit planı yapıyo."

### US-2
Bir kayıt sekreteri olarak, kursiyer dosyasını eksiksiz oluşturmak için kursiyer dosyasına gerekli tüm belgeleri yüklemek istiyorum.
Kabul Kriterleri:
- Kursiyer dosyası; sağlık raporu, adli sicil kaydı ve öğrenim belgesi gibi belgeleri içermelidir.
- Sistem, kursiyerin yazılı ve direksiyon sınav haklarını takip etmelidir.
> **Kanıt (Doğrulandı — Tur 8):** "Ad soyad, TC kimlik no, telefon, ehliyet sınıfı (B, A2, C gibi), sağlık raporu, adli sicil kaydı, öğrenim belgesi, biyometrik fotoğraf, yazılı ve direksiyon sınav hakları bi de ödeme taksitleri."

### US-3
Bir kayıt sekreteri olarak, direksiyon derslerini planlamak için teorik sınavı geçen kursiyer için uygun eğitmen ve araç seçmek istiyorum.
Kabul Kriterleri:
- Direksiyon dersi planlanırken aynı araca veya aynı eğitmene aynı saatte birden fazla ders atanamaz.
- Direksiyon dersi planlanabilmesi için kursiyerin teorik sınavı geçmiş olması gerekir.
> **Kanıt (Doğrulandı — Tur 6):** "Teorik sınavı geçen kursiyer için sekreter uygun eğitmen ve eğitim aracını seçip direksiyon dersi randevusu oluşturuyo."

### US-4
Bir direksiyon eğitmeni olarak, ders takibini gerçekleştirmek için derse katılımını ve çalışılan konuyu işaretlemek istiyorum.
Kabul Kriterleri:
- Eğitmen, ders sırasında öğrencinin katılımını sisteme işleyebilmelidir.
- Eğitmen, ders sırasında çalışılan konuyu sisteme işaretleyebilmelidir.
> **Kanıt (Doğrulandı — Tur 6):** "Eğitmen de derse girince öğrencinin geldiğini ve hangi konuyu çalıştığını işaretliyo."

### US-5
Bir kursiyer olarak, ders ve ödeme durumunu takip etmek için mobil web üzerinden ders, sınav ve taksit durumunu görüntülemek istiyorum.
Kabul Kriterleri:
- Kursiyer, mobil web tarayıcısı üzerinden sisteme erişebilmelidir.
- Kursiyer, kalan ders saatlerini ve ödeme taksit kayıtlarını görüntüleyebilmelidir.
> **Kanıt (Doğrulandı — Tur 16):** "Kursiyer telefondan web'e girip kalan dersini ve taksitini görsün yeter, ayrı uygulama şart değil."

### US-6
Bir kurs müdürü olarak, kursiyer ders haklarını yönetmek için b sınıfı için zorunlu direksiyon ders saatlerini belirlemek istiyorum.
Kabul Kriterleri:
- B sınıfı kursiyerleri için zorunlu direksiyon ders saati 16 olarak belirlenmiştir.
- Sistem, zorunlu ders saatine ulaşılmadan kursiyere ehliyet verilmesini engellemelidir.
> **Kanıt (Doğrulandı — Tur 14):** "Pardon demin 14 saat dedim de yeni planlamada B sınıfı 16 saat yapıyoz biz."

### US-7
Bir kursiyer olarak, ders iptali durumunu yönetmek için ders iptali durumunda ders hakkının yanıp yanmadığını kontrol etmek istiyorum.
Kabul Kriterleri:
- Direksiyon dersi en geç 24 saat önce iptal edilmezse ders hakkı yanmış olarak kaydedilmelidir.
> **Kanıt (Doğrulandı — Tur 14):** "Öğrenci direksiyon dersini en geç 24 saat önce iptal etmezse o ders hakkı yanmış sayılsın, habersiz gelmeyen çok oluyo."

### US-8
Bir kursiyer olarak, ders ve sınav hatırlatması almak için ders ve sınav tarihinden bir gün önce otomatik SMS almak istiyorum.
Kabul Kriterleri:
- Ders ve sınav tarihinden 1 gün önce kursiyere otomatik SMS gönderilmelidir.
- SMS servisi entegrasyonu üzerinden bildirim sağlanmalıdır.
> **Kanıt (Doğrulandı — Tur 12):** "Ders ve sınavdan 1 gün önce kursiyere otomatik SMS gitsin."

### US-9
Bir kurs müdürü olarak, MEBBİS ile veri paylaşımı yapmak için MEBBİS sistemine uyumlu kursiyer ve ders listesini aktarmak istiyorum.
Kabul Kriterleri:
- Sistem, MEBBİS uyumlu veri aktarımı/entegrasyonu sağlamalıdır.
- Aktarımda kursiyer ve ders listesi verileri kullanılmalıdır.
> **Kanıt (Doğrulandı — Tur 12):** "Devletin MEBBİS sistemine kursiyer ve ders listesini aktarıyoz, oraya uyumlu dışa aktarım ya da bağlantı olsa süper olur."

### US-10
Bir kayıt sekreteri olarak, kursiyer bilgilerini sisteme girmek için kursiyer ad soyad, TC kimlik no, telefon ve ehliyet sınıfı (B/A2/C) bilgilerini kaydetmek istiyorum.
Kabul Kriterleri:
- Kursiyer ad soyad, TC kimlik no, telefon ve ehliyet sınıfı (B/A2/C) bilgileri eksiksiz kaydedilmeli.
> **Kanıt (Doğrulandı — Tur 6):** "Kursiyer gelince sekreter evraklarını tarayıp kaydı açıyo,"

### US-11
Bir kayıt sekreteri olarak, ödeme taksitlerini yönetmek için iyzico ödeme sistemi üzerinden kredi kartı taksit tahsilatını gerçekleştirmek istiyorum.
Kabul Kriterleri:
- İyzico ödeme sistemi entegrasyonu ile kredi kartı taksit tahsilatı yapılabilmeli.
> **Kanıt (Doğrulandı — Tur 12):** "Kredi kartı taksit tahsilatı için iyzico kullanıyoz,"

### US-12
Bir kayıt sekreteri olarak, planlama tutarlılığını sağlamak için çakışan kaynak atamalarını engellemek istiyorum.
Kabul Kriterleri:
- İki sekreter eşzamanlı planlama yaparken aynı araca veya aynı eğitmene aynı saatte ders atanmasını engelleyecek mekanizma çalışmalı.
> **Kanıt (Doğrulandı — Tur 2):** "Direksiyon derslerini iki sekreter Excel'de ve duvar ajandasında yazıyoz, aynı saatte aynı arabaya iki öğrenci yazıldığı oluyo çok rezil oluyoz."

### US-13
Bir kursiyer olarak, ders ve taksit durumunu görmek için telefondan kalan ders sayısını ve ödeme taksitlerini görüntülemek istiyorum.
Kabul Kriterleri:
- Kursiyer, mobil cihazlar üzerinden kalan ders sayısını ve ödeme taksitlerini görüntüleyebilmeli.
> **Kanıt (Doğrulandı — Tur 16):** "Kursiyer telefondan web'e girip kalan dersini ve taksitini görsün yeter, ayrı uygulama şart değil."

## Gizli Gereksinimler
- **KVKK ve Kişisel Veri Güvenliği:** TC kimlik no, sağlık raporu ve adli sicil kaydı gibi hassas veriler KVKK uyarınca şifrelenerek saklanmalı ve erişimi sıkı denetim altında tutulmalıdır. *(Kural: `kvkk_hassas_veri`)*
- **Rol Bazlı Yetkilendirme (RBAC):** Eğitmenler, sadece kendi öğrencilerine ait ders programlarını görmeli; muhasebe ve ödeme borç bilgilerine erişim yetkisi kesinlikle olmamalıdır. *(Kural: `rbac_yetkilendirme`)*
- **Denetim Kaydı (Audit Log):** Ders iptali veya ders hakkının yanması gibi kritik operasyonel değişiklikler, kim tarafından ve ne zaman yapıldığı bilgisiyle loglanmalıdır. *(Kural: `denetim_kaydi_audit`)*
- **Eşzamanlılık ve Çakışma Kontrolü:** İki sekreterin aynı anda planlama yaparken aynı araca veya aynı eğitmene çakışma yapmasını önlemek için eşzamanlılık kontrol mekanizması kurulmalıdır. *(Kural: `eszamanlilik_cakisma`)*
- **Yasal Belge Saklama ve Arşivleme:** MEBBİS entegrasyonu ve muhasebe süreçleri gereği, kursiyer ve ders listesi gibi resmi veriler mevzuat gereği yasal süre boyunca silinemez biçimde arşivlenmelidir. *(Kural: `yasal_saklama_arsiv`)*
- **Kimlik Doğrulama, Hesap ve Harici Link Güvenliği:** Kursiyerlerin mobil web üzerinden sisteme erişimi, güvenli oturum yönetimi ve yetkilendirme mekanizmaları ile korunmalıdır. *(Kural: `hesap_ve_link_guvenligi`)*
- **Veri Bütünlüğü ve Felaket Kurtarma:** Sistem, müşteri verilerini (kayıtlar, finansal işlemler, ders/fotoğraf kayıtları) donanım arızası veya veri kaybına karşı düzenli ve otomatik olarak yedeklemeli ve bu yedeklerden hızlı kurtarma (Disaster Recovery) yeteneğine sahip olmalıdır. *(Kural: `yedekleme_kurtarma`)*
