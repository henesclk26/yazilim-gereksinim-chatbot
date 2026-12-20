# H03 — VERIFIED_DEEP (özel sürücü kursu) | 85.73s

- Git: `ae36e95` | SHA-256: `83e39cc23eb6` | Story: 12 | Gizli: 7 | Bir Sistem Olarak: 0 | Kalan Totoloji: 0 | Eski Kural Temiz: True
- Doğrulanan Kanıt: 12/12 | Teyit Gerekli: 0 | Aktör Düzeltme (B5): 0 | Anlamsal Uyarı (B7): 0
- Kapsama: 4 → 1 (+2 story) | Tetikleyiciler: kvkk_hassas_veri, rbac_yetkilendirme, denetim_kaydi_audit, eszamanlilik_cakisma, yasal_saklama_arsiv, yedekleme_kurtarma, hesap_ve_link_guvenligi

## User Story Listesi

### US-1
Bir kayıt sekreteri olarak, kursiyer kayıt işlemlerini başlatmak için kursiyer evraklarını tarayarak kayıt açmak istiyorum.
Kabul Kriterleri:
- Kayıt açılırken kursiyer ad soyad, TC kimlik no ve telefon bilgileri sisteme işlenir.
- Kayıt açılırken kursiyer için taksit planı oluşturulur.
> **Kanıt (Doğrulandı — Tur 6):** "Kursiyer gelince sekreter evraklarını tarayıp kaydı açıyor, taksit planı yapıyo."

### US-2
Bir kayıt sekreteri olarak, direksiyon derslerini planlamak için teorik sınavı geçen kursiyer için uygun eğitmen ve araç seçmek istiyorum.
Kabul Kriterleri:
- Direksiyon dersi planlanırken aynı araca veya aynı eğitmene aynı saatte birden fazla ders atanamaz.
- Direksiyon dersi planlanmadan önce kursiyerin teorik sınavı geçmiş olması gerekir.
> **Kanıt (Doğrulandı — Tur 6):** "Teorik sınavı geçen kursiyer için sekreter uygun eğitmen ve eğitim aracını seçip direksiyon dersi randevusu oluşturuyo."

### US-3
Bir direksiyon eğitmeni olarak, dersin gerçekleştiğini kaydetmek için derse katılımını ve çalışılan konuyu işaretlemek istiyorum.
Kabul Kriterleri:
- Eğitmen, ders sırasında çalışılan konuyu sisteme işler.
- Eğitmen, dersin gerçekleştiği zaman bilgisini sisteme kaydeder.
> **Kanıt (Doğrulandı — Tur 6):** "Eğitmen de derse girince öğrencinin geldiğini ve hangi konuyu çalıştığını işaretliyo."

### US-4
Bir kursiyer olarak, ders ve sınav durumunu takip etmek için mobil web üzerinden kalan ders ve taksit durumunu görüntülemek istiyorum.
Kabul Kriterleri:
- Kursiyer, mobil web tarayıcısı üzerinden sisteme erişebilir.
- Kursiyer, kalan ders saatlerini ve ödeme taksitlerini görüntüleyebilir.
> **Kanıt (Doğrulandı — Tur 16):** "Kursiyer telefondan web'e girip kalan dersini ve taksitini görsün yeter, ayrı uygulama şart değil."

### US-5
Bir muhasebeci olarak, taksit tahsilatlarını yönetmek için iyzico ödeme sistemi üzerinden kredi kartı taksit tahsilatını gerçekleştirmek istiyorum.
Kabul Kriterleri:
- Ödeme işlemleri iyzico ödeme sistemi ile entegre çalışır.
- Taksit planı, kursiyer kaydı ile ilişkilendirilir.
> **Kanıt (Doğrulandı — Tur 12):** "Kredi kartı taksit tahsilatı için iyzico kullanıyoz."

### US-6
Bir kurs müdürü olarak, resmi kurumlara veri aktarmak için MEBBİS sistemine uyumlu kursiyer ve ders listesini aktarmak istiyorum.
Kabul Kriterleri:
- MEBBİS uyumlu veri aktarım/entegrasyonu sağlanır.
- Aktarım, kursiyer ve ders listelerini içerir.
> **Kanıt (Doğrulandı — Tur 4, Tur 12):** "Devletin MEBBİS sistemine kursiyer ve ders listesini aktarıyoz."

### US-7
Bir kursiyer olarak, ders ve sınav hatırlatması almak için ders ve sınavdan bir gün önce otomatik SMS almak istiyorum.
Kabul Kriterleri:
- SMS servisi ile ders ve sınav hatırlatması gönderilir.
- Bildirim, ders/sınavdan tam 24 saat önce ulaşır.
> **Kanıt (Doğrulandı — Tur 12):** "Ders ve sınavdan 1 gün önce kursiyere otomatik SMS gitsin."

### US-8
Bir kayıt sekreteri olarak, kayıt sırasında zorunlu şartları kontrol etmek için kursiyer için B sınıfı zorunlu 16 saat direksiyon dersi tanımlamak istiyorum.
Kabul Kriterleri:
- B sınıfı kursiyer için zorunlu direksiyon ders saati 16 olarak belirlenir.
- Direksiyon dersi, kursiyerin teorik sınavı geçmesine bağlıdır.
> **Kanıt (Doğrulandı — Tur 14):** "Pardon demin 14 saat dedim de yeni planlamada B sınıfı 16 saat yapıyoz biz."

### US-9
Bir kayıt sekreteri olarak, ders iptali durumunu yönetmek için direksiyon dersi en geç 24 saat önce iptal edilmezse ders hakkını kaydetmek istiyorum.
Kabul Kriterleri:
- Ders iptali 24 saat öncesine kadar yapılmazsa ders hakkı yanar.
- İptal durumu sistemde denetlenebilir şekilde loglanır.
> **Kanıt (Doğrulandı — Tur 14):** "Öğrenci direksiyon dersini en geç 24 saat önce iptal etmezse o ders hakkı yanmış sayılsın."

### US-10
Bir direksiyon eğitmeni olarak, yetki sınırlarını korumak için yalnızca kendi öğrencilerine ait ders programını görüntülemek istiyorum.
Kabul Kriterleri:
- Eğitmen, kendi öğrencileri dışındaki ders programlarını göremez.
- Eğitmen, kursiyerlerin ödeme ve borç bilgilerine erişemez.
> **Kanıt (Doğrulandı — Tur 16):** "Eğitmenler sadece kendi öğrencilerinin ders programını görsün, ödeme borcunu görmesin."

### US-11
Bir kayıt sekreteri olarak, araç ve eğitmen çakışmasını önlemek için aynı saatte aynı araca ve aynı eğitmene ders atamamak istiyorum.
Kabul Kriterleri:
- İki kayıt sekreterinin eşzamanlı planlama yaparken araç/eğitmen çakışmasını önlemesi
- Direksiyon derslerini iki sekreter Excel'de ve duvar ajandasında yazıyoz, aynı saatte aynı arabaya iki öğrenci yazıldığı oluyo çok rezil oluyoz.
> **Kanıt (Doğrulandı — Tur 10, Tur 16):** "Ayrıca aynı araca ve aynı eğitmene aynı saatte ikinci ders kesinlikle atanamamalı."

### US-12
Bir kayıt sekreteri olarak, kursiyer kayıt bilgilerini sisteme girmek için kursiyer ad soyad, TC kimlik no, telefon, ehliyet sınıfı girmek istiyorum.
Kabul Kriterleri:
- Kursiyer ad soyad, TC kimlik no, telefon, ehliyet sınıfı (B/A2/C) bilgileri sisteme kaydedilmeli
- Kursiyer dosyasında sağlık raporu, adli sicil kaydı, öğrenim belgesi, biyometrik fotoğraf bulunmalı
> **Kanıt (Doğrulandı — Tur 8):** "Ad soyad, TC kimlik no, telefon, ehliyet sınıfı (B, A2, C gibi), sağlık raporu, adli sicil kaydı, öğrenim belgesi, biyometrik fotoğraf, yazılı ve direksiyon sınav hakları bi de ödeme taksitleri."

## Gizli Gereksinimler
- **KVKK ve Hassas Veri Güvenliği:** TC kimlik no, sağlık raporu, adli sicil kaydı ve biyometrik fotoğraf gibi kişisel ve özel nitelikli veriler KVKK uyarınca şifrelenerek saklanmalı ve sıkı erişim denetimi ile korunmalıdır. *(Kural: `kvkk_hassas_veri`)*
- **Rol Bazlı Yetkilendirme (RBAC):** Sistemdeki tüm kullanıcı rolleri (Müdür, Sekreter, Eğitmen, Muhasebeci, Kursiyer) için veri erişim ve işlem yetkileri kesin olarak ayrıştırılmalıdır; örneğin eğitmen ödeme bilgilerini göremez. *(Kural: `rbac_yetkilendirme`)*
- **Denetim Kaydı (Audit Log):** Ders iptali, ders hakkı yanması veya kursiyer verilerindeki kritik değişiklikler kim tarafından, ne zaman ve hangi değerden hangi değere yapıldığı bilgisiyle değiştirilemez biçimde loglanmalıdır. *(Kural: `denetim_kaydi_audit`)*
- **Eşzamanlılık ve Çakışma Kontrolü:** İki kayıt sekreterinin aynı anda ders planlaması yaparken, aynı araç veya aynı eğitmenin aynı saatte birden fazla ders atanmasını engelleyecek veri tabanı kilitleme mekanizması kurulmalıdır. *(Kural: `eszamanlilik_cakisma`)*
- **Yasal Belge Saklama ve Arşivleme:** MEBBİS'e aktarılan kursiyer ve ders listeleri ile muhasebe kayıtları yasal mevzuat gereği belirlenen süre boyunca silinemez biçimde arşivlenmelidir. *(Kural: `yasal_saklama_arsiv`)*
- **Düzenli Yedekleme ve Felaket Kurtarma:** Kursiyer kayıtları, sağlık raporları, adli sicil kayıtları ve biyometrik fotoğraflar gibi kritik veriler donanım arızasına karşı düzenli ve otomatik olarak yedeklenmelidir. *(Kural: `yedekleme_kurtarma`)*
- **Dış Kullanıcı Erişim Güvenliği:** Kursiyerlerin ders ve taksit bilgilerine eriştiği web arayüzü, yetkisiz erişimi önlemek için güvenli oturum politikalarıyla korunmalıdır. *(Kural: `hesap_ve_link_guvenligi`)*
