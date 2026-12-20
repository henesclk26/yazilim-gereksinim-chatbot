# T03 — think=False + 4 Katman (79.01s)

## User Story Listesi

### US-1
Bir Öğretmen olarak, her derste öğrenci yoklamasını kaydetmek için her derste yoklama almak istiyorum.
Kabul Kriterleri:
- Öğretmen her derste yoklama alabilmeli.
> **Kanıt (Doğrulandı — Tur 6):** "Öğretmen her derste yoklama alıyor."

### US-2
Bir Öğretmen olarak, öğrenci performansını düzenli olarak takip etmek için ödev oluşturma ve değerlendirme süreçlerini yönetmek istiyorum.
Kabul Kriterleri:
- Öğrenci ödevini dosya yükleyerek teslim edebilmeli.
- Öğretmen teslim edilen ödevi puanlayabilmeli.
> **Kanıt (Doğrulandı — Tur 10):** "Öğretmen ödev verir, öğrenci teslim eder, öğretmen puanlar."

### US-3
Bir Öğrenci olarak, öğrenim sürecindeki sorumluluklarını yönetmek için ödevleri sisteme yükleyip teslim edebilmek istiyorum.
Kabul Kriterleri:
- Öğrenci ödevini dosya yükleyerek teslim edebilmeli.
> **Kanıt (Doğrulandı — Tur 10):** "Öğrenci dosya yükleyerek teslim eder, öğretmen puanlar."

### US-4
Bir Veli olarak, çocuğunun devamsızlık durumunu takip etmek için devamsızlık kayıtlarını görüntülemek istiyorum.
Kabul Kriterleri:
- Veli yalnızca kendi çocuğunu görebilmeli.
> **Kanıt (Doğrulandı — Tur 4):** "Öğrenciler de notlarını ve devamsızlıklarını sadece görsün."

### US-5
Bir Veli olarak, çocuğunun notlarını ve devamsızlıklarını görüntülemek için not ve devamsızlık verilerini salt okunur olarak görüntülemek istiyorum.
Kabul Kriterleri:
- Öğrenci notları ve devamsızlıkları salt okunur olmalı.
> **Kanıt (Doğrulandı — Tur 4):** "Öğrenciler de notlarını ve devamsızlıklarını sadece görsün."

### US-6
Bir Veli olarak, çocuğuyla öğretmen arasında iletişim kurmak için öğretmenle bireysel mesajlaşma başlatmak istiyorum.
Kabul Kriterleri:
- Mesai saatleri dışında veli/öğretmen mesaj bildirimi gönderilmemeli.
> **Kanıt (Doğrulandı — Tur 12):** "Duyuru ve bireysel veli-öğretmen mesajlaşması."

### US-7
Bir Muhasebe olarak, öğrenci ücret tahsilatını yönetmek için taksit tahsilatını takip etmek istiyorum.
Kabul Kriterleri:
- Ücret 10 taksit halinde, her ayın 5'inde tahsil edilmeli.
- Kardeş indirimi %10 uygulanabilmeli.
> **Kanıt (Doğrulandı — Tur 14):** "Muhasebe taksit tahsilatını takip eder, geciken velilere hatırlatma gitsin."

### US-8
Bir Muhasebe olarak, tahsilat süreçlerini hızlandırmak için gecikmiş ödeme yapan velilere otomatik hatırlatma göndermek istiyorum.
Kabul Kriterleri:
- Geciken velilere otomatik hatırlatma gönderilmeli.
> **Kanıt (Doğrulandı — Tur 14):** "Muhasebe taksit tahsilatını takip eder, geciken velilere hatırlatma gitsin."

### US-9
Bir İdare (müdür ve müdür yardımcısı) olarak, dönem notlarını kesinleştirmek için dönem not girişi tamamlandığında kilitlemek istiyorum.
Kabul Kriterleri:
- Dönem notu sınav ortalaması %70 ve performans %30 ile hesaplanmalı.
- Dönem not girişi kilitlendikten sonra yalnızca müdür yardımcısı değişiklik yapabilmeli.
> **Kanıt (Doğrulandı — Tur 8):** "Dönem kapanınca not girişi kilitlensin, sonra sadece müdür yardımcısı değiştirebilsin."

### US-10
Bir İdare (müdür ve müdür yardımcısı) olarak, devamsızlık durumlarını izlemek için belirli devamsızlık eşiklerinde otomatik bildirim almak istiyorum.
Kabul Kriterleri:
- Devamsızlık 10 günü geçtiğinde veliye bildirim gitmeli.
- Devamsızlık 20 günü geçtiğinde müdüre bildirim gitmeli.
> **Kanıt (Doğrulandı — Tur 6):** "Devamsızlık 10 günü geçince veliye, 20 günü geçince müdüre otomatik bildirim gitsin."

### US-11
Bir Veli olarak, çocuğunun kardeşlerini tek bir hesapta görmek için tek veli hesabı üzerinden tüm çocuklarını listelemek istiyorum.
Kabul Kriterleri:
- Kardeşler tek veli hesabında listelenmeli.
> **Kanıt (Doğrulandı — Tur 20):** "Veliler yalnızca kendi çocuğunu görse de, kardeşler tek veli hesabında listelenir."

### US-12
Bir Öğretmen olarak, not giriş süreçlerini dijitalleştirmek için dönem sonu notlarını e-Okul sistemine otomatik göndermek istiyorum.
Kabul Kriterleri:
- MEB e-Okul entegrasyonu ile not aktarımı yapılabilmeli.
> **Kanıt (Doğrulandı — Tur 16):** "Notlar MEB e-Okul'a elle giriliyor, aktarılabilirse süper olur."

### US-13
Bir Muhasebe olarak, ödeme işlemlerini gerçekleştirmek için okul ücreti tahsilatlarını iyzico üzerinden almak istiyorum.
Kabul Kriterleri:
- iyzico ödeme sistemi ile yıllık ücret tahsilatı yönetilebilmeli.
> **Kanıt (Doğrulandı — Tur 16):** "Ödeme için iyzico kullanacağız."

### US-14
Bir Veli olarak, önemli bildirimleri almak için devamsızlık ve duyuru bildirimlerini SMS ile almak istiyorum.
Kabul Kriterleri:
- SMS servisi entegrasyonu ile velilere otomatik bildirim gönderilebilmeli.
> **Kanıt (Doğrulandı — Tur 6, Tur 12, Tur 16):** "Bildirim için de SMS."

### US-15
Bir Veli olarak, sistemin stabil çalışmasını sağlamak için karne gününde yüksek eşzamanlı kullanıma dayanmak istiyorum.
Kabul Kriterleri:
- Karne gününde 450 eşzamanlı veli kullanımında sistem çökmemeli.
> **Kanıt (Doğrulandı — Tur 18):** "Karne gününde 450 veli aynı anda giriyor. Sistem çökmesin."

### US-16
Bir Veli olarak, sınav haftalarında kesintisiz erişim sağlamak için yıl boyunca kesintisiz çalışmak istiyorum.
Kabul Kriterleri:
- Sistem, karne gününde 450 velinin aynı anda giriş yapmasına dayanıklı olmalıdır.
> **Kanıt (Doğrulandı — Tur 20):** "Sistem yıl boyunca açık olsun, özellikle sınav haftalarında."

## Gizli Gereksinimler
- **KVKK ve Kişisel Veri Güvenliği:** Öğrenci ve velilere ait TC kimlik no, telefon, adres gibi kişisel veriler KVKK uyarınca şifreli saklanmalı ve erişim denetimi sağlanmalıdır. *(Kural: `kvkk_hassas_veri`)*
- **Rol Bazlı Yetkilendirme (RBAC):** Sistemdeki tüm roller (Öğretmen, Veli, Muhasebe, İdare) için veri erişim sınırları kesin olarak ayrıştırılmalıdır (Örn: Öğrenci verileri salt okunur). *(Kural: `rbac_yetkilendirme`)*
- **Denetim Kaydı (Audit Log):** Dönem notu kilidi, indirim uygulamaları ve not girişi gibi kritik işlemler kim tarafından, ne zaman ve hangi değerlerle değiştirildiğine dair loglanmalıdır. *(Kural: `denetim_kaydi_audit`)*
- **Eşzamanlılık ve Çakışma Kontrolü:** Karne günü gibi yoğun dönemlerde 450 velinin aynı anda sisteme erişmesi durumunda veri çakışması ve sistem çökmesi engellenmelidir. *(Kural: `eszamanlilik_cakisma`)*
- **Çevrimdışı Çalışma (Offline) ve Veri Senkronizasyonu:** Özellikle saha veya internet erişiminin kısıtlı olabileceği durumlarda (örneğin okul dışı etkinlikler), kayıtların yerel olarak tutulup bağlantı geldiğinde çakışmasız senkronize edilmesi gereklidir. *(Kural: `cevrimdisi_senkronizasyon`)*
- **Yasal Belge Saklama ve Arşivleme:** Muhasebe kayıtları, faturalar ve MEB e-Okul ile entegre edilen not verileri gibi yasal nitel kayıtlar mevzuat gereği silinemez biçimde arşivlenmelidir. *(Kural: `yasal_saklama_arsiv`)*
- **Veri Bütünlüğü ve Felaket Kurtarma:** Sistem, tüm operasyonel verileri (kayıtlar, notlar, devamsızlıklar, finansal işlemler) ve medya dosyalarını (ödev teslimleri, fotoğraflar) donanım arızası veya veri kaybına karşı otomatik ve düzenli olarak yedeklemeli ve bu yedeklerden hızlı kurtarma (Disaster Recovery) yeteneğine sahip olmalıdır. *(Kural: `yedekleme_kurtarma`)*
