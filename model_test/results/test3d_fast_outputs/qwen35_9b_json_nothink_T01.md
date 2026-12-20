## User Story Listesi

### US-1
Bir hasta olarak, randevu alırken ve takip ederken zaman kaybetmemek için web sitesinden kendi randevularını görüntüleyip iptal edebilmek istiyorum.
Kabul Kriterleri:
- Randevu iptali en geç 24 saat öncesine kadar yapılabiliyor.
- Hasta, sadece kendi adı ve TC kimlik numarasıyla giriş yapabiliyor.

### US-2
Bir sekreter olarak, doktorların takvimlerini hızlıca ayarlayıp çakışmaları önlemek için doktorun çalışma günleri ve şubesi bazlı takvimi tek ekrandan yönetebilmek istiyorum.
Kabul Kriterleri:
- Muayene 15 dakika, dolgu 30 dakika, kanal tedavisi 60 dakika olarak tanımlı sabit süreler kullanılıyor.
- Doktorlar haftanın farklı günlerinde farklı şubelerde çalışabilmekte ve bu durum takvimde yansıtılıyor.

### US-3
Bir sekreter olarak, gelecek randevular için hasta hatırlatması yapmak için randevu tarihine otomatik SMS gönderimi başlatmak istiyorum.
Kabul Kriterleri:
- Randevudan bir gün önce hastaya SMS hatırlatması gönderiliyor.
- SMS gönderimi elle yapılmadan otomatik olarak tetikleniyor.

### US-4
Bir sekreter olarak, tekrar gelmeyen hastaları tespit edip depozito işlemi başlatmak için randevuya üç kez gelmeyen hastalar için sekretere uyarı mesajı almak istiyorum.
Kabul Kriterleri:
- Hasta randevusuna üç kez gelmediğinde sistem sekreteri uyarması gerekiyor.
- Uyarı alındığında sekreterden hasta dosyasına peşin depozito işleminin kaydedilmesi bekleniyor.

### US-5
Bir doktor olarak, sadece kendi hastalarını ve randevularını görüntüleyerek çalışmak için kendi şifresiyle giriş yaptığında sadece kendi dosyalarına erişebilmek istiyorum.
Kabul Kriterleri:
- Doktor, kendi kimlik bilgileriyle giriş yapar.
- Sistem, doktorun yetkisi dışında diğer doktorların hastalarını göstermiyor.

### US-6
Bir sekreter olarak, hasta dosyasına röntgen görüntülerini hızlıca ekleyip görüntülemek için Dentsoft programından çekilen röntgen görüntülerini hasta dosyasına entegre edebilmek istiyorum.
Kabul Kriterleri:
- Röntgen görüntüleri Dentsoft yazılımından otomatik veya manuel olarak hastanın kayıtlarına bağlanabiliyor.
- Görüntüler, hasta dosyası içinde görüntülenebiliyor.

### US-7
Bir sekreter olarak, hasta ödemelerini ve sigorta faturalarını kaydetmek için nakit, kart ve sigorta ödeme türlerini seçip işlemi kaydedebilmek istiyorum.
Kabul Kriterleri:
- Anlaşmalı hastalar için sigorta şirketine fatura kesme işlemi yapılıyor.
- Kesilen faturalar e-Arşiv üzerinden Paraşüt muhasebe programına aktarılıyor.

### US-8
Bir sekreter olarak, hasta bilgilerini güvenli bir şekilde kaydetmek için hasta kayıt formunda TC kimlik numarası, alerjiler ve kronik hastalıklar gibi alanları doldurabilmek istiyorum.
Kabul Kriterleri:
- Hasta dosyasında ad soyad, telefon, TC kimlik numarası, alerjiler ve kronik hastalıklar kaydediliyor.
- TC kimlik numarası ve telefon gibi hassas bilgiler şifrelenerek saklanıyor.

### US-9
Bir sekreter olarak, çoklu kullanıcı senaryosunda veri çakışmasını önlemek için aynı anda 10-15 kişinin sisteme eriştiği durumlarda randevu kaydı tutulabilmek istiyorum.
Kabul Kriterleri:
- Sistem, aynı anda birden fazla kullanıcının (toplam 10-15 kişi) erişimine izin veriyor.
- İki sekreter aynı anda farklı şubelerden randevu kaydederken çakışma oluşmuyor.

### US-10
Bir sekreter olarak, hasta takibini kolaylaştırmak için mobil erişim sağlamak için telefon üzerinden web sitesine girilerek randevu işlemlerinin tamamlanabilmek istiyorum.
Kabul Kriterleri:
- Hasta ve sekreterler, ayrı bir uygulama yüklemeksizin telefon tarayıcısı üzerinden sisteme erişebiliyor.
- Mobil cihazlardan web sitesi üzerinden randevu alıp iptal edilebiliyor.

### US-11
Bir sekreter olarak, doktorların çalışma saatlerini ve şubelerini doğru yansıtmak için doktorun hangi gün hangi şubede çalıştığını takvimde göstermek istiyorum.
Kabul Kriterleri:
- Doktorlar haftanın farklı günlerinde farklı şubelerde çalışabilmekte ve bu durum takvimde yansıtılıyor.
- Randevu, doktorun o gün aktif olduğu şube ve saat aralığında oluşturulabiliyor.

### US-12
Bir sekreter olarak, hasta verilerini düzenli olarak korumak için hasta dosyalarına ait tüm kayıtların (randevu, ödeme, tıbbi bilgi) yedeklenmesi istiyorum.
Kabul Kriterleri:
- Sistem, hasta dosyaları ve randevu verileri için düzenli yedekleme işlemi yapıyor.
- Yedekleme, veri kaybı durumunda tüm kayıtların geri getirilebilmesini sağlıyor.

## Gizli Gereksinimler
- **KVKK ve Kişisel Veri Güvenliği:** TC kimlik numarası, telefon gibi hassas bilgiler şifrelenerek saklanmalı ve yalnızca yetkili kullanıcılar (sekreter/doktor) erişebilmelidir.
- **Rol Bazlı Yetkilendirme:** Doktorlar sadece kendi hastalarını görebilmeli, sekreterler tüm şubelerin randevu ve hasta dosyalarına erişebilmelidir.
- **Denetim Kaydı (Audit Log):** Herhangi bir randevu değişikliği, ödeme işlemi veya hasta bilgisi düzenlemesi kim tarafından ne zaman yapıldığı kaydedilmelidir.
- **Düzenli Yedekleme:** Sistem, hasta dosyaları ve randevu verilerini veri kaybına karşı düzenli olarak yedeklemelidir.
- **Eşzamanlılık ve Çakışma Kontrolü:** Aynı anda 10-15 kişinin sisteme eriştiği durumlarda randevu kaydı tutulurken çakışma oluşmaması için kilit mekanizmaları kullanılmalıdır.
- **Randevu İptal Kuralı:** Hasta, randevusunu en geç 24 saat öncesine kadar iptal edebilmeli ve bu kural sistemde otomatik olarak kontrol edilmelidir.
