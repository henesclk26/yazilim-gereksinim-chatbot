## User Story Listesi

### US-1
Bir sekreter olarak, telefon ve WhatsApp'tan gelen karmaşık randevu taleplerini kaydetmek için web arayüzünden yeni bir randevu oluşturmak istiyorum.
Kabul Kriterleri:
- Sekreter, hasta bilgileri (TC, isim, telefon) girerek veya mevcut hastayı seçerek boş zaman diliminden randevu oluşturabilir.
- Randevu kaydı otomatik olarak ilgili doktorun ve şubenin takvimine yansıtılır.

### US-2
Bir sekreter olarak, farklı tedavilere göre değişen süreleri (muayene 15 dk, dolgu 30 dk vb.) doğru ayarlamak için randevu oluştururken tedavi tipini seçip süreyi belirlemek istiyorum.
Kabul Kriterleri:
- Sistem, muayene, dolgu, kanal tedavisi gibi standart süreleri varsayılan olarak sunar.
- Sekreter, özel bir durum nedeniyle randevu süresini manuel olarak artırabilir veya azaltabilir.

### US-3
Bir sekreter olarak, hasta tekrar gelmemesi durumunda kayıpları önlemek için üç kez randevusuna gelmeyen hastaları tespit edip depozito uyarısı almak istiyorum.
Kabul Kriterleri:
- Sistem, bir randevuya 3 kez gelmeyen hastayı otomatik olarak "depozito riskli" listesine ekler.
- Sekreter, bu listedeki hastalar için sistem üzerinden depozito talebi oluşturabilir ve durumu not olarak düşebilir.

### US-4
Bir sekreter olarak, hasta randevusuna 1 gün öncesinden gelmemesi durumunda hatırlatma yapmak için otomatik SMS gönderimi başlatmak istiyorum.
Kabul Kriterleri:
- Randevu tarihinden 24 saat önce hastanın kayıtlı telefon numarasına otomatik SMS gönderilir.
- SMS içeriğinde randevu tarihi, saat ve şube bilgisi yer alır.

### US-5
Bir hasta olarak, kendi randevumun durumunu (yapılacak, iptal edilmiş) kontrol etmek ve gerekirse iptal etmek için web sitesinden kendi profilime giriş yapmak istiyorum.
Kabul Kriterleri:
- Hasta, TC kimlik numarası veya telefon numarası ile web sitesine giriş yapabilir.
- Hasta, 24 saat öncesine kadar olan randevularını web arayüzünden iptal edebilir; bu işlem sekretere ve doktora anında bildirilir.

### US-6
Bir doktor olarak, sadece kendi hastalarımın dosyalarını ve röntgen görüntülerini görmek için güvenli bir erişim sağlamak istiyorum.
Kabul Kriterleri:
- Doktorlar yalnızca kendi adlarına kaydedilmiş randevuları ve hasta dosyalarını görebilir.
- Röntgen görüntüleri, Dentsoft sistemi ile entegre edilerek doğrudan hasta dosyası içinde görüntülenebilir.

### US-7
Bir sekreter olarak, nakit veya kredi kartı ödemelerini kaydetmek ve anlaşmalı sigortalı hastalar için fatura kesmek istiyorum.
Kabul Kriterleri:
- Sistem, ödeme türünü (nakit/kart) seçerek işlem kaydını tutar.
- Anlaşmalı sigorta seçildiğinde sistem otomatik olarak e-Arşiv uyumlu fatura formatında çıktı alabilir ve muhasebe entegrasyonu için veri hazırlayabilir.

### US-8
Bir sekreter veya doktor olarak, aynı anda 10-15 kişinin kullanacağı yoğunluğa rağmen takvimlerin çakışmamasını sağlamak için eşzamanlı erişim istiyorum.
Kabul Kriterleri:
- Sistem, birden fazla kullanıcının aynı anda farklı şubelerdeki takvimlere erişmesine izin verir.
- Aynı saat dilimi için iki farklı kullanıcı tarafından randevu oluşturulması durumunda sistem çakışmayı önler ve ikinci kullanıcıya uygun zaman aralığını gösterir.

### US-9
Bir sekreter olarak, hasta dosyasına ait röntgen görüntülerini Dentsoft cihazından çekip hastanın dijital dosyasına bağlamak istiyorum.
Kabul Kriterleri:
- Sistem, Dentsoft API'si veya manuel yükleme yoluyla dış kaynaklı röntgen dosyalarını kabul eder.
- Yüklenen görüntü, ilgili hasta kaydı altında "Röntgenler" sekmesinde listelenir ve görüntülenir.

### US-10
Bir sekreter olarak, hastanın kronik hastalıklarını ve alerjilerini hatırlamak için bu bilgileri randevu oluştururken veya hasta profilini düzenlerken girmek istiyorum.
Kabul Kriterleri:
- Hasta kayıt formunda "Alerji" ve "Kronik Hastalık" alanları zorunlu veya opsiyonel olarak tanımlanır.
- Doktor, hastanın dosyasını açtığında bu bilgiler en üstte uyarı rengiyle görünür.

## Gizli Gereksinimler
- **KVKK ve Veri Güvenliği:** Hasta bilgileri (TC kimlik numarası, sağlık durumu) şifrelenerek saklanmalı; erişim logları tutularak sadece yetkili personel (doktorlar kendi hastaları hariç, sekreterler genel erişim) tarafından görüntülenebilir.
- **Yedekleme ve Kurtarma:** Klinik verileri (hastalar, randevular, finansal kayıtlar) günlük otomatik yedeklemeye tabi tutulmalı; acil durum senaryolarında veri kaybını önlemek için kritik bir gereksinimdir.
- **Denetim Kaydı (Audit Log):** Tüm sisteme yapılan girişler, randevu değişiklikleri ve ödeme işlemleri "kim, ne zaman, ne yaptı" bilgisiyle loglanarak muhasebe ve yasal denetim süreçlerine hazır hale getirilmelidir.
- **Çakışma Kontrolü:** Çoklu şube yapısı nedeniyle, aynı anda farklı sekreterlerin veya doktorların takvimlerini yönetirken veri bütünlüğünü korumak için güçlü bir eşzamanlılık (concurrency) mekanizması gereklidir.
- **Muhasebe Entegrasyonu:** Paraşüt muhasebe yazılımı ile e-Arşiv ve fatura süreçlerinin otomatik senkronize olması, manuel hata riskini ortadan kaldırmak ve vergisel uyumu sağlamak için kritiktir.
- **Mobil Uyumluluk:** Hastaların web sitesinden randevu alması istendiği için, arayüzün mobil cihazlarda (telefondan) sorunsuz çalışması ve dokunmatik ekran dostu olması beklenmelidir.