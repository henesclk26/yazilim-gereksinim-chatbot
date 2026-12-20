# T01 — gemma4_e4b_think_json (warm=46.94s, think_chars=4344)

## User Story Listesi

### US-1
Bir sekreter olarak, doktorların farklı çalışma düzenlerine uygun randevu planlamak için doktor takvimini şube bazında yönetmek istiyorum.
Kabul Kriterleri:
- Sistem, 12 farklı doktorun haftalık çalışma programını desteklemelidir.
- Randevu oluşturulurken, doktorun o günkü şube ve çalışma saatleri kontrol edilmelidir.

### US-2
Bir hasta olarak, randevu alma sürecini kolaylaştırmak için web sitesi üzerinden randevu oluşturmak ve yönetmek istiyorum.
Kabul Kriterleri:
- Hasta, web sitesine girerek randevu alabilmeli, görüntüleyebilmeli ve iptal edebilmelidir.
- Randevu iptali, en geç 24 saat öncesine kadar yapılabilmelidir.

### US-3
Bir sekreter olarak, hasta randevularını hatırlatmak için randevu öncesi otomatik SMS göndermek istiyorum.
Kabul Kriterleri:
- Sistem, randevu tarihinden otomatik olarak SMS göndermelidir.
- Hasta, SMS hatırlatma tercihlerini kendi profilinden yönetebilmelidir.

### US-4
Bir sekreter olarak, randevu sürelerini doğru ayarlamak için farklı tedavi türlerine göre randevu süresi belirlemek istiyorum.
Kabul Kriterleri:
- Muayene randevusu 15 dakika, dolgu randevusu 30 dakika olarak tanımlanmalıdır.
- Doktor, gerektiğinde randevu süresini uzatma yetkisine sahip olmalıdır.

### US-5
Bir sekreter olarak, gelmeyen hastaları takip etmek için belirli bir sayıda randevuya gelmeyen hastayı uyarmak istiyorum.
Kabul Kriterleri:
- Sistem, üç kez randevuya gelmeyen hastalar için sekretere uyarı vermelidir.
- Uyarı, hastadan peşin depozito talep etme sürecini tetiklemelidir.

### US-6
Bir hasta olarak, tıbbi geçmişini sisteme kaydetmek için detaylı hasta bilgilerini sisteme girmek istiyorum.
Kabul Kriterleri:
- Hasta, ad soyad, telefon, TC kimlik numarası gibi temel bilgileri sağlamalıdır.
- Alerjiler, kronik hastalıklar ve tedavi geçmişi gibi tıbbi veriler kaydedilmelidir.

### US-7
Bir doktor olarak, hasta dosyalarına erişmek için sadece kendi hastalarının dosyalarını görüntülemek istiyorum.
Kabul Kriterleri:
- Doktor, yetkilendirme sayesinde yalnızca kendisine atanmış hastaların verilerine erişebilmelidir.
- Hasta dosyasındaki röntgen görüntüleri Dentsoft yazılımından açılabilmelidir.

### US-8
Bir sekreter olarak, finansal işlemleri yönetmek için sigortalı hastalar için fatura kesmek ve muhasebe ile entegre olmak istiyorum.
Kabul Kriterleri:
- Sistem, anlaşmalı sigortalı hastalar için fatura kesme yeteneğine sahip olmalıdır.
- Kesilen faturalar e-Arşiv olarak oluşturulmalı ve Paraşüt muhasebe yazılımına aktarılmalıdır.

## Gizli Gereksinimler
- **KVKK ve Hassas Veri Güvenliği:** TC kimlik numarası, alerji bilgileri ve tedavi geçmişi gibi hassas kişisel veriler, KVKK gereği şifrelenerek saklanmalı ve yetkisiz erişime karşı korunmalıdır.
- **Rol Bazlı Yetkilendirme (RBAC):** Doktorlar sadece kendi hastalarının dosyalarını görebilmeli; sekreterler ise tüm şubelerin randevu ve hasta bilgilerine erişebilmelidir.
- **Eşzamanlılık ve Çakışma Kontrolü:** Üç şubede aynı anda 10-15 kullanıcının randevu oluşturması durumunda, aynı zaman dilimindeki randevu çakışmaları otomatik olarak engellenmelidir.
- **Denetim Kaydı (Audit Log):** Randevu oluşturma, iptal etme, hasta bilgisi değiştirme gibi kritik işlemlerin kim tarafından, ne zaman yapıldığı kayıt altına alınmalıdır.
- **Harici Sistem Entegrasyonu:** Dentsoft (Röntgen görüntüleri) ve Paraşüt (Muhasebe/E-Arşiv) sistemleriyle güvenli API entegrasyonları sağlanmalıdır.
- **Veri Bütünlüğü ve Yedekleme:** Randevu ve hasta verileri, sistemdeki olası kesintilere karşı düzenli olarak yedeklenmeli ve veri kaybı riski minimize edilmelidir.

