# T01 — 4 Katmanlı Doğrulamalı Rapor (100.1s)

- Tetiklenen kurallar: kvkk_hassas_veri, rbac_yetkilendirme, denetim_kaydi_audit, eszamanlilik_cakisma, cevrimdisi_senkronizasyon, yasal_saklama_arsiv
- İlk eksik: 2 → Kapsama döngüsü sonrası: 0
- Doğrulanan story: 11/11 | Totoloji onarımı: 2

## User Story Listesi

### US-1
Bir Sekreter olarak, randevu taleplerini merkezi bir sistem üzerinden yönetmek için telefonla veya WhatsApp üzerinden gelen randevu taleplerini sisteme girmek istiyorum.
Kabul Kriterleri:
- Randevu talepleri sistem üzerinden alınır.
- Sekreter, randevu taleplerini sisteme işleyebilir.
> **Kanıt (Doğrulandı — Tur 2):** "Randevuları şu an telefonla ve WhatsApp'tan alıyoruz, çok karışıyor."

### US-2
Bir Sekreter olarak, doktorların çalışma düzenini şube ve gün bazında organize etmek için üç şubedeki on iki doktorun çalışma takvimlerini sisteme girmek istiyorum.
Kabul Kriterleri:
- Sekreter, şube ve gün bazında takvim düzenleyebilir.
- Sistem, üç şubedeki tüm doktor takvimlerini barındırır.
> **Kanıt (Doğrulandı — Tur 6):** "12 doktorumuz var, haftanın farklı günlerinde farklı şubelerde çalışıyorlar. Her doktorun takvimini sekreterler ayarlıyor."

### US-3
Bir Hasta olarak, randevu süreçlerini kendi mobil cihazı üzerinden yönetmek için web sitesine girerek randevu almak, randevularını görmek ve iptal etmek istiyorum.
Kabul Kriterleri:
- Hasta, mobil tarayıcı üzerinden randevu alabilir.
- Hasta, randevularını web sitesinden görüntüleyebilir.
> **Kanıt (Doğrulandı — Tur 4):** "Hastalar kendileri de yazmak isterse ona da imkân olsun."

### US-4
Bir Hasta olarak, randevu hatırlatma süreçlerini otomatik hale getirmek için randevudan bir gün önce otomatik SMS hatırlatması almak istiyorum.
Kabul Kriterleri:
- Randevudan bir gün önce hastaya otomatik SMS gönderilir.
- SMS servisi entegrasyonu ile hatırlatma yapılır.
> **Kanıt (Doğrulandı — Tur 10):** "Bir gün önceden SMS ile hatırlatıyoruz ama elle yapıyoruz, otomatik olsun."

### US-5
Bir Sekreter olarak, hasta geçmişini ve sağlık verilerini eksiksiz kaydetmek için hasta kaydında ad soyad, TC kimlik no, alerji, kronik hastalık ve tedavi geçmişini tutmak istiyorum.
Kabul Kriterleri:
- Hasta kaydı, TC kimlik no ve sağlık verilerini içermelidir.
- Sistem, hasta tedavi geçmişini kayıt altında tutar.
> **Kanıt (Doğrulandı — Tur 12):** "Ad soyad, telefon, TC kimlik numarası, alerjiler ve kronik hastalıklar, tedavi geçmişi ve röntgen görüntüleri."

### US-6
Bir Sekreter olarak, randevu sürelerini tedavi türüne göre belirlemek için muayene için 15, dolgu için 30 ve kanal tedavisi için 60 dakika randevu süresi atamak istiyorum.
Kabul Kriterleri:
- Muayene randevusu 15 dakika olarak tanımlanır.
- Kanal tedavisi randevusu 60 dakika olarak tanımlanır.
> **Kanıt (Doğrulandı — Tur 8):** "Muayene 15 dakika, dolgu 30 dakika, kanal tedavisi 60 dakika."

### US-7
Bir Doktor olarak, kendi hastalarına ait dosyalara erişim sağlamak için sadece kendi hastalarının tedavi geçmişini ve röntgen görüntülerini görüntülemek istiyorum.
Kabul Kriterleri:
- Doktor, yalnızca kendi hastalarının dosyasına erişebilir.
- Doktor, Dentsoft entegrasyonu ile röntgen görüntülerini açabilir.
> **Kanıt (Doğrulandı — Tur 22):** "Doktor sadece kendi hastalarının dosyasını görsün."

### US-8
Bir Sekreter olarak, randevu iptali ve no-show kurallarını uygulamak için randevu iptallerini en geç 24 saat öncesine kadar kabul etmek ve üç kez gelmeyen hastadan depozito istemek istiyorum.
Kabul Kriterleri:
- Randevu iptali, 24 saat öncesine kadar yapılabilir.
- Sistem, üç kez gelmeyen hastaya depozito talebiyle uyarı verir.
> **Kanıt (Doğrulandı — Tur 10):** "Randevu iptali en geç 24 saat öncesine kadar yapılabilir. Üç kez gelmeyen hastadan peşin depozito istiyoruz, sistem sekreteri bu konuda uyarsın."

### US-9
Bir Sekreter olarak, finansal işlemleri ve faturalandırmayı gerçekleştirmek için nakit ve kart ödemelerini almak ve sigortalı hastalar için e-Arşiv fatura kesip Paraşüt muhasebe sistemine aktarmak istiyorum.
Kabul Kriterleri:
- Ödemeler nakit ve kart ile alınır.
- Sigortalı hastalar için e-Arşiv fatura kesilir ve Paraşüt'e aktarılır.
> **Kanıt (Doğrulandı — Tur 16):** "Nakit ve kartla alıyoruz. Anlaşmalı sigortalı hastalar için sigorta şirketine fatura kesiyoruz. Faturalar e-Arşiv olarak gitsin, muhasebecimiz Paraşüt kullanıyor, oraya da aktarılsın."

### US-10
Bir Sekreter olarak, şube operasyonlarının kesintisiz devamlılığını sağlamak için sistemde üç şubeden gelen 10-15 eşzamanlı kullanıcıyı yönetmek istiyorum.
Kabul Kriterleri:
- Sistem, üç şubeden gelen 10-15 eşzamanlı kullanıcıyı sorunsuz desteklemelidir.
> **Kanıt (Doğrulandı — Tur 18):** "Sabahları üç şubede toplam 10-15 kişi aynı anda kullanıyor olur."

### US-11
Bir Sekreter olarak, doktor çalışma düzenini merkezileştirmek için doktor çalışma günlerini ve şube takvimlerini sisteme işlemek istiyorum.
Kabul Kriterleri:
- Sistem, 12 doktorun her birinin çalışma günlerini ve şube bazlı takvimini doğru bir şekilde kaydetmelidir.
> **Kanıt (Doğrulandı — Tur 6):** "12 doktorumuz var, haftanın farklı günlerinde farklı şubelerde çalışıyorlar. Her doktorun takvimini sekreterler ayarlıyor."

## Gizli Gereksinimler
- **KVKK ve Hassas Veri Güvenliği:** TC kimlik no, alerji, kronik hastalık ve röntgen gibi sağlık verileri KVKK gereği şifreli saklanmalı ve erişim denetimi sağlanmalıdır. *(Kural: `kvkk_hassas_veri`)*
- **Rol Bazlı Erişim Kontrolü (RBAC):** Doktorların sadece kendi hastalarına ait dosyalara erişebilmesi için yetkilendirme sınırları kesin olarak tanımlanmalıdır. *(Kural: `rbac_yetkilendirme`)*
- **Denetim Kaydı (Audit Log) Zorunluluğu:** Randevu iptali, depozito talebi veya hasta verisi gibi kritik işlemlerin kim tarafından, ne zaman ve hangi değerle değiştirildiğinin loglanması gerekir. *(Kural: `denetim_kaydi_audit`)*
- **Eşzamanlı Kullanım ve Çakışma Kontrolü:** Üç şubede aynı anda 10-15 kullanıcının takvim ve randevu üzerinde çakışma yaşamadan işlem yapabilmesi için veritabanı kilitleme mekanizmaları kurulmalıdır. *(Kural: `eszamanlilik_cakisma`)*
- **Mobil Web Kullanımında Veri Bütünlüğü:** Hasta tarafının mobil tarayıcı üzerinden çalışması nedeniyle, internet kesintisi durumunda veri kaybını önleyecek yerel önbellekleme ve senkronizasyon mekanizm riskini yönetmelidir. *(Kural: `cevrimdisi_senkronizasyon`)*
- **Yasal Belge Arşivleme ve Muhasebe Entegrasyonu:** Sigortalı hastalar için kesilen e-Arşiv faturaların yasal mevzuata uygun olarak saklanması ve Paraşüt muhasebe sistemi ile entegre edilmesi gerekmektedir. *(Kural: `yasal_saklama_arsiv`)*
