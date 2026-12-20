# T01 — think=False + 4 Katman (70.8s)

## User Story Listesi

### US-1
Bir Sekreter olarak, randevu süreçlerindeki karmaşayı ortadan kaldırmak için randevu taleplerini merkezi bir platformda toplamak istiyorum.
Kabul Kriterleri:
- Randevu talepleri sistem üzerinden alınır.
- Sekreter, üç şubenin takvimini gün bazında düzenleyebilir.
> **Kanıt (Doğrulandı — Tur 2):** "Randevuları şu an telefonla ve WhatsApp'tan alıyoruz, çok karışıyor."

### US-2
Bir Sekreter olarak, doktorların çalışma programlarını düzenlemek için doktor takvimlerini şube ve gün bazında düzenlemek istiyorum.
Kabul Kriterleri:
- Sistem, üç şube ve 12 doktorun çalışma günlerini barındırır.
- Sekreter, doktor takvimlerini şube bazında düzenleyebilir.
> **Kanıt (Doğrulandı — Tur 4, Tur 6):** "Her şubede iki sekreter var, onlar alıyor."

### US-3
Bir Hasta olarak, kendi randevularını yönetmek için web sitesinden randevu almak, randevularını görmek ve iptal etmek istiyorum.
Kabul Kriterleri:
- Hasta, mobil tarayıcı üzerinden sisteme erişebilir.
- Hasta, randevularını en geç 24 saat öncesine kadar iptal edebilir.
> **Kanıt (Doğrulandı — Tur 4):** "Hastalar kendileri de yazmak isterse ona da imkân olsun."

### US-4
Bir Sekreter olarak, randevu hatırlatmalarını otomatik sağlamak için randevudan bir gün önce hastaya otomatik SMS göndermek istiyorum.
Kabul Kriterleri:
- Randevudan bir gün önce hastaya SMS gönderilir.
- SMS servisi entegrasyonu ile otomatik hatırlatma sağlanır.
> **Kanıt (Doğrulandı — Tur 10):** "Bir gün önceden SMS ile hatırlatıyoruz ama elle yapıyoruz, otomatik olsun."

### US-5
Bir Sekreter olarak, hasta geçmişini ve sağlık verilerini kaydetmek için hasta kaydını ad, soyad, TC kimlik no, alerji, kronik hastalık ve tedavi geçmişi ile oluşturmak istiyorum.
Kabul Kriterleri:
- Hasta kaydı, TC kimlik no ve alerji bilgilerini içermelidir.
- Hasta kaydı, tedavi geçmişi ve röntgen görüntülerini barındırmalıdır.
> **Kanıt (Doğrulandı — Tur 12):** "Ad soyad, telefon, TC kimlik numarası, alerjiler ve kronik hastalıklar, tedavi geçmişi."

### US-6
Bir Sekreter olarak, tedavi türüne uygun randevu süresi atamak için randevu süresini muayene, dolgu veya kanal tedavisine göre belirlemek istiyorum.
Kabul Kriterleri:
- Muayene randevusu için 15 dakika süre atanır.
- Kanal tedavisi randevusu için 60 dakika süre atanır.
> **Kanıt (Doğrulandı — Tur 8):** "Muayene 15 dakika, dolgu 30 dakika, kanal tedavisi 60 dakika."

### US-7
Bir Doktor olarak, kendi hasta verilerine erişmek için yalnızca kendi hastalarının dosyasını görüntülemek istiyorum.
Kabul Kriterleri:
- Doktor, yalnızca kendisine atanmış hastaların dosyasına erişebilir.
- Doktor, hasta dosyasındaki tedavi geçmişini görüntüleyebilir.
> **Kanıt (Doğrulandı — Tur 22):** "Doktor sadece kendi hastalarının dosyasını görsün."

### US-8
Bir Sekreter olarak, ödeme ve faturalandırma işlemlerini gerçekleştirmek için nakit ve kartla ödeme almak ve sigortalı hastalar için e-Arşiv fatura kesmek istiyorum.
Kabul Kriterleri:
- Ödeme sonrası e-Arşiv fatura oluşturulur.
- Fatura, Paraşüt muhasebe sistemine aktarılır.
> **Kanıt (Doğrulandı — Tur 16):** "Nakit ve kartla alıyoruz. Anlaşmalı sigortalı hastalar için sigorta şirketine fatura kesiyoruz."

### US-9
Bir Sekreter olarak, gelmeyen hastalardan mali güvence sağlamak için üç kez randevuya gelmeyen hastalar için depozito talep etme sürecini başlatmak istiyorum.
Kabul Kriterleri:
- Sistem, hastanın üç kez gelmediği durumları tespit eder.
- Sistem, sekretere depozito talep uyarısı verir.
> **Kanıt (Doğrulandı — Tur 10):** "Üç kez gelmeyen hastadan peşin depozito istiyoruz, sistem sekreteri bu konuda uyarsın."

### US-10
Bir Sekreter olarak, hasta kayıtlarına görsel tanı desteği sağlamak için Dentsoft üzerinden hasta dosyasındaki röntgen görüntülerini görüntülemek istiyorum.
Kabul Kriterleri:
- Dentsoft entegrasyonu ile röntgen görüntüleri erişilebilir.
- Görüntü, hasta dosyasının ilgili bölümünde açılmalıdır.
> **Kanıt (Doğrulandı — Tur 14):** "Hasta dosyasından oradaki görüntüyü açabilsek çok iyi olur."

### US-11
Bir Sekreter olarak, randevu alma sürecini dijitalleştirmek için randevuları sistem üzerinden almak istiyorum.
Kabul Kriterleri:
- Üç şubede toplam 10-15 kişi aynı anda kullanıyor olur.
> **Kanıt (Doğrulandı — Tur 2):** "Randevuları şu an telefonla ve WhatsApp'tan alıyoruz, çok karışıyor."

### US-12
Bir Hasta olarak, sağlık hizmetine erişimini kolaylaştırmak için web arayüzü üzerinden randevu oluşturma, görüntüleme ve iptali sağlama istiyorum.
Kabul Kriterleri:
- Randevu iptali en geç 24 saat öncesine kadar yapılabilsin.
> **Kanıt (Doğrulandı — Tur 20):** "Telefondan web sitesine girip randevu alsın, kendi randevularını görsün, iptal etsin."

## Gizli Gereksinimler
- **KVKK ve Hassas Veri Güvenliği:** TC kimlik no, alerji ve kronik hastalıklar gibi sağlık verileri KVKK gereği şifreli saklanmalı ve erişim denetimi sağlanmalıdır. *(Kural: `kvkk_hassas_veri`)*
- **Rol Bazlı Erişim Kontrolü (RBAC):** Doktorların yalnızca kendi hastalarına ait dosyalara erişebilmesi için kesin yetkilendirme mekanizması kurulmalıdır. *(Kural: `rbac_yetkilendirme`)*
- **Denetim Kaydı (Audit Log):** Randevu iptali gibi kritik işlemlerin kim tarafından, ne zaman yapıldığı ve hangi verilerin değiştiği loglanmalıdır. *(Kural: `denetim_kaydi_audit`)*
- **Eşzamanlılık ve Çakışma Kontrolü:** Üç şubede 10-15 eşzamanlı kullanıcı çalışırken, takvim çakışmalarının (çifte randevu) veri tabanı kilitlemesiyle engellenmesi gerekir. *(Kural: `eszamanlilik_cakisma`)*
- **Yasal Belge Saklama ve Arşivleme:** e-Arşiv faturaları ve muhasebe kayıtları, mevzuat gereği silinemez biçimde yasal süre boyunca arşivlenmelidir. *(Kural: `yasal_saklama_arsiv`)*
- **Harici Erişim Güvenliği:** Hastaların web sitesinden randevu alması, oturum güvenliği ve yetkisiz erişime karşı korunmalıdır. *(Kural: `hesap_ve_link_guvenligi`)*
- **Veri Bütünlüğü ve Felaket Kurtarma:** Sistem, tüm hasta verilerini (kişisel bilgiler, tedavi geçmişi, faturalar, röntgen görüntüleri) düzenli ve otomatik olarak yedeklemeli ve bir felaket durumunda hızlı kurtarma mekanizması sunmalıdır. *(Kural: `yedekleme_kurtarma`)*
