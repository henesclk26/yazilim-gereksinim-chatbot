## User Story Listesi

### US-1
Bir hasta olarak, randevu alma sürecinde zaman kaybetmemek için web sitesinden kendi randevularını görüntüleyip iptal etme yetkisine sahip olmak istiyorum.
Kabul Kriterleri:
- Hasta, web sitesi üzerinden randevu iptalini en geç 24 saat öncesine kadar gerçekleştirebilir.
- Randevu iptali yapıldığında ilgili şubedeki sekreter sistemde anında bilgilendirilir.

### US-2
Bir sekreter olarak, doktorların çalışma düzenini yönetmek için her doktorun haftalık takvimini farklı şubeler için ayrı ayrı ayarlayabilmek istiyorum.
Kabul Kriterleri:
- Sistem, muayene (15 dk), dolgu (30 dk) ve kanal tedavisi (60 dk) gibi tedavi türlerine göre sabit randevu sürelerini tanımlamalıdır.
- Doktor gerekirse mevcut randevu süresini uzatabilir.

### US-3
Bir sekreter olarak, hastaların randevuya gelmemesini önlemek ve gelir kaybını minimize etmek için otomatik SMS ile hatırlatma gönderip, üç kez gelmeyen hastalardan depozito talep etme istiyorum.
Kabul Kriterleri:
- Sistem, randevu tarihinden bir gün önce otomatik olarak SMS göndermelidir.
- Üç kez gelmeyen hastaya sekreter tarafından sistem üzerinden depozito talebi oluşturulmalıdır.

### US-4
Bir sekreter olarak, hastaların kişisel bilgilerini doğru kaydetmek için ad soyad, telefon, TC kimlik numarası, alerjiler, kronik hastalıklar, tedavi geçmişi ve röntgen görüntülerini tek dosyada tutabilmek istiyorum.
Kabul Kriterleri:
- Sistemde hasta dosyasına röntgen görüntüleri yüklenebilmelidir.
- Doktorlar sadece kendi hastalarının dosyalarına erişim hakkına sahip olmalıdır.

### US-5
Bir muhasebeci olarak, ödeme işlemlerini ve faturaları hızlıca işlemek için nakit/kart ödemelerini kaydedip, sigortalı hastalar için e-Arşiv üzerinden Paraşüt'e fatura aktarımı sağlamak istiyorum.
Kabul Kriterleri:
- Sigortalı hastalar için sistem faturaları otomatik olarak e-Arşiv üzerinden Paraşüt muhasebecisine göndermelidir.
- Paraşüt tarafında gelen faturalar sisteme entegre edilmiş şekilde görüntülenebilmelidir.

### US-6
Bir hasta olarak, randevu alma sürecinde telefonla uğraşmamak için web sitesinden randevu alabilmek istiyorum.
Kabul Kriterleri:
- Hasta, web sitesi üzerinden randevu oluşturabilir.
- Sistem aynı anda üç şubede 10-15 kullanıcı tarafından sorunsuz çalışmalıdır.

### US-7
Bir doktor olarak, hastalarını ve tedavi geçmişi hakkında bilgi sahibi olmak için kendi hastalarının dosyasını görüntüleyebilmek istiyorum.
Kabul Kriterleri:
- Sistemde rol bazlı yetkilendirme ile doktorlar sadece kendi hastalarına erişim sağlayabilmelidir.
- Doktor, randevu süresini gerektiğinde uzatabilmelidir.

### US-8
Bir hasta olarak, randevu tarihlerini unutmamak için otomatik SMS ile hatırlatma almak istiyorum.
Kabul Kriterleri:
- Hatırlatma mesajları randevu tarihinden tam bir gün önce gönderilmelidir.
- SMS hatırlatmaları hastanın telefon numarasına ve sistemde kayıtlı olan numaraya gönderilmelidir.

### US-9
Bir sekreter olarak, hastaların randevu tercihlerini yönetmek için SMS hatırlatma tercihini kapatabilmek istiyorum.
Kabul Kriterleri:
- Hasta, SMS hatırlatmalarını profilinden kapatabilmelidir.
- Hatırlatma tercihi değiştirildiğinde sistem bu değişikliği anında yansıtmalıdır.

### US-10
Bir hasta olarak, röntgen görüntülerini doktorla paylaşmak için doktor dosyasından röntgen görüntülerini açabilmek istiyorum.
Kabul Kriterleri:
- Sistem, Dentsoft'tan çekilen röntgen görüntülerini hasta dosyasında görüntüleyebilmelidir.
- Görüntülerin yüksek çözünürlükte ve kaybolmadan erişilebilir olması gerekir.

## Gizli Gereksinimler
- **KVKK ve Kişisel Veri Güvenliği:** Hastaların kimlik numaraları, alerjileri ve röntgen görüntüleri gibi kişisel veriler KVKK uyumlu olarak şifrelenmeli ve erişim sadece yetkili personel için sınırlı olmalıdır.
- **Rol Bazlı Yetkilendirme:** Sistemde doktorlar yalnızca kendi hastalarının dosyalarına, sekreterler ise tüm şubelerdeki randevu ve hasta bilgilerine erişim hakkına sahip olmalıdır.
- **Denetim Kaydı (Audit Log):** Tüm randevu değişiklikleri, depozito talepleri ve dosya görüntülemeleri sistemde zaman damgasıyla kaydedilmeli ve denetim amaçlı saklanmalıdır.
- **Eşzamanlılık ve Çakışma Kontrolü:** Sabahları 10-15 kişi aynı anda erişim sağlayacağı için, randevu oluşturulurken çakışma kontrolü otomatik çalışmalı ve iki hastanın aynı saatte randevusu alınamaması sağlanmalıdır.
- **Versiyonlama ve Veri Bütünlüğü:** Dentsoft'tan çekilen röntgen görüntüleri ve hasta dosyasındaki değişiklikler sisteminde versiyonlanmalı, orijinal verinin kaybolmaması için yedekleme stratejisi uygulanmalıdır.
- **Hesap ve Link Güvenliği:** Web sitesi üzerinden randevu alırken kullanılan hesap bilgileri güvenli bir şekilde yönetilmeli, şifreler düzenli olarak değiştirilmelidir.
