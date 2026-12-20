# H04 — VERIFIED_DEEP (evden eve nakliyat ve eşya depolama) | 144.17s

- Git: `ae36e95` | SHA-256: `83e39cc23eb6` | Story: 14 | Gizli: 7 | Bir Sistem Olarak: 0 | Kalan Totoloji: 0 | Eski Kural Temiz: True
- Doğrulanan Kanıt: 14/14 | Teyit Gerekli: 0 | Aktör Düzeltme (B5): 2 | Anlamsal Uyarı (B7): 0
- Kapsama: 2 → 1 (+2 story) | Tetikleyiciler: kvkk_hassas_veri, rbac_yetkilendirme, denetim_kaydi_audit, eszamanlilik_cakisma, cevrimdisi_senkronizasyon, yasal_saklama_arsiv, yedekleme_kurtarma

## User Story Listesi

### US-1
Bir eksper olarak, eşya hacmi ve taşıma detaylarını belirlemek için müşteri talebi üzerine keşif yaparak eşya hacmini, kat sayısını ve asansör ihtiyacını kaydetmek istiyorum.
Kabul Kriterleri:
- Eksper, eşya hacmi, kat sayısı ve dış cephe asansörü ihtiyacını sisteme girebilmelidir.
- Eksper, bu verilerle bir fiyat teklifi oluşturabilmelidir.
> **Kanıt (Doğrulandı — Tur 6):** "Müşteri arayınca eksper eve gidip ya da videodan bakıp eşya hacmini, kat sayısını ve asansör gerekip gerekmediğini girip fiyat teklifi çıkarıyo."

### US-2
Bir operasyon sorumlusu olarak, taşıma operasyonunu planlamak için müşteri onayı sonrası uygun kamyon ve ekip listesini atamak istiyorum.
Kabul Kriterleri:
- Operasyon sorumlusu, müşteri onayı sonrası kamyon ve ekip ataması yapabilmelidir.
- Operasyon sorumlusu, aynı kamyonu aynı gün/saat aralığında ikinci bir işe atayamaz.
> **Kanıt (Doğrulandı — Tur 4, Tur 6):** "Müşteri onaylarsa operasyon sorumlusu uygun kamyon ve ekip atıyo."

### US-3
Bir kamyon şoförü olarak, taşıma sürecini belgelemek için yükleme öncesi ve sonrası eşya fotoğraflarını çekip müşteriden dijital imza almak istiyorum.
Kabul Kriterleri:
- Şoför, yükleme öncesi ve sonrası eşya fotoğraflarını çekebilmelidir.
- Şoför, bu fotoğraflar karşılığında müşteriden dijital imza alabilmelidir.
> **Kanıt (Doğrulandı — Tur 6):** "Taşıma günü şoför yüklemeden önce ve indirdikten sonra eşyaların fotoğrafını çekip müşteriden ekranda imza alıyo."

### US-4
Bir depo sorumlusu olarak, depolama kaydını tutmak için eşya girişi sırasında oda no, kutu sayısı, mühür no ve aylık kira bedelini kaydetmek istiyorum.
Kabul Kriterleri:
- Depo sorumlusu, eşya girişi için oda no, kutu sayısı ve güvenlik mühür no girebilmelidir.
- Depo sorumlusu, aylık kira bedelini ve sözleşme tarihini sisteme girebilmelidir.
> **Kanıt (Doğrulandı — Tur 8):** "Depoya giren eşyalarda da oda numarası, kutu sayısı, güvenlik mühür numarası ve aylık kira bedeli tutulacak."

### US-5
Bir muhasebeci olarak, finansal işlemleri yürütmek için e-İrsaliye ve e-Fatura işlemlerini Paraşüt muhasebe sistemine aktarmak istiyorum.
Kabul Kriterleri:
- Muhasebeci, e-İrsaliye ve e-Fatura işlemlerini Paraşüt muhasebe sistemine aktarabilmelidir.
- Muhasebeci, müşteri adı, TC kimlik no ve anlaşılan fiyat verilerini kullanabilmelidir.
> **Kanıt (Doğrulandı — Tur 12):** "Faturaları e-İrsaliye ve e-Fatura kesiyoz, muhasebeci Paraşüt kullanıyo oraya geçsin."

### US-6
Bir operasyon sorumlusu olarak, müşteri bilgilendirmesi yapmak için taşıma günü sabahı müşteriye ekip yola çıktığını bildirmek istiyorum.
Kabul Kriterleri:
- Sistem, taşıma günü sabahı müşteriye otomatik olarak yola çıkış SMS'i göndermelidir.
> **Kanıt (Doğrulandı — Tur 12):** "Taşıma günü sabahı müşteriye ekip yola çıktı diye SMS gitsin."

### US-7
Bir depo sorumlusu olarak, depolama sözleşmesini yönetmek için depoya giren eşya için sözleşmeyi aylık olarak otomatik yenilemek istiyorum.
Kabul Kriterleri:
- Depo sözleşmesi, her ay otomatik olarak yenilenmelidir.
- Sözleşme, depo oda no ve aylık kira bedeli ile ilişkilendirilmelidir.
> **Kanıt (Doğrulandı — Tur 10, Tur 14):** "Depo sözleşmesi de her ay otomatik yenilensin."

### US-8
Bir operasyon sorumlusu olarak, ödeme takibini yapmak için iki ay üst üste ödenmeyen depo kirası için ofise otomatik uyarı düşmesini sağlamak istiyorum.
Kabul Kriterleri:
- Sistem, depo kirası iki ay üst üste ödenmediğinde ofise otomatik uyarı düşürmelidir.
> **Kanıt (Doğrulandı — Tur 10):** "Depo kirası 2 ay üst üste ödenmezse ofise otomatik uyarı düşsün."

### US-9
Bir eksper olarak, fiyat teklifi oluşturmak için müşteri adı, TC kimlik no, çıkış ve varış adresleri gibi temel bilgileri kullanarak fiyat teklifi oluşturmak istiyorum.
Kabul Kriterleri:
- Fiyat teklifi, müşteri adı, TC kimlik no ve adres bilgileri ile oluşturulmalıdır.
- Fiyat teklifi, eşya hacmi, kat sayısı ve asansör ihtiyacı gibi detayları içermelidir.
> **Kanıt (Doğrulandı — Tur 6):** "Müşteri arayınca eksper eve gidip ya da videodan bakıp eşya hacmini, kat sayısını ve asansör gerekip gerekmediğini girip fiyat teklifi çıkarıyo."

### US-10
Bir operasyon sorumlusu olarak, kapora şartını uygulamak için yüzde 30 kapora alınmadan kamyon ataması yapmamak istiyorum.
Kabul Kriterleri:
- Kamyon ataması, müşteriden %30 kapora alınmadan gerçekleştirilemez.
> **Kanıt (Doğrulandı — Tur 10):** "Müşteriden yüzde 30 kapora almadan kamyon kesin olarak bağlanmaz."

### US-11
Bir operasyon sorumlusu olarak, iptal koşullarını yönetmek için taşınmaya 48 saatten az kala yapılan iptallerde kapora iadesini engellemek istiyorum.
Kabul Kriterleri:
- Taşıma tarihinden 48 saat öncesine kadar yapılan iptallerde kapora iade edilmemelidir.
> **Kanıt (Doğrulandı — Tur 14):** "Taşınmaya 48 saatten az kala iptal ederse kapora iade edilmesin."

### US-12
Bir kamyon şoförü olarak, işini güvenli bir şekilde tamamlamak için internet bağlantısı kesildiğinde fotoğraf ve imzayı cihazında kaydetmek istiyorum.
Kabul Kriterleri:
- Şoför uygulaması, internet kesintisinde fotoğraf ve dijital imzayı yerel olarak kaydedebilmelidir.
- Veri bağlantısı geri geldiğinde kaydedilen veriler çakışmasız senkronize edilmelidir.
> **Kanıt (Doğrulandı — Tur 16):** "Şoförler bodrum katta ya da şehirler arası yolda internet çekmeyince imza ve fotoğrafı çekip kaydedebilsin, internet gelince yüklesin."

### US-13
Bir operasyon sorumlusu olarak, Arvento araç takip sisteminden kamyon konumunu görüntülemek için Arvento araç takip sistemine entegre olmak istiyorum.
Kabul Kriterleri:
- Arvento araç takip sistemi ile entegrasyon sağlanmalı.
- Sistem, 6 kamyonun anlık konum bilgisini göstermelidir.
> **Kanıt (Doğrulandı — Tur 12):** "Kamyonlarda Arvento araç takip var, sistemden aracın nerde olduğu görünse harika olur."

### US-14
Bir kamyon şoförü olarak, internet bağlantısı kesildiğinde saha işlemlerini kaydetmek için internet bağlantısı yokken fotoğraf ve imza kaydetmek istiyorum.
Kabul Kriterleri:
- Şoförler, internet çekmeyen durumlarda fotoğraf ve imza verilerini kaydetmelidir.
- Kaydedilen veriler, internet geldiğinde otomatik olarak sisteme yüklenmelidir.
> **Kanıt (Doğrulandı — Tur 16):** "Şoförler bodrum katta ya da şehirler arası yolda internet çekmeyince imza ve fotoğrafı çekip kaydedebilsin, internet gelince yüklesin."

## Gizli Gereksinimler
- **KVKK ve Kişisel Veri Güvenliği:** Müşteri adı, TC kimlik no, telefon ve adres gibi kişisel veriler KVKK uyarınca şifrelenerek saklanmalı ve yetkisiz erişime kapatılmalıdır. *(Kural: `kvkk_hassas_veri`)*
- **Rol Bazlı Yetkilendirme (RBAC):** Kamyon şoförleri, yalnızca kendi atandığı işin adresini ve eşya listesini görmeli; anlaşma fiyatı gibi hassas bilgileri görmemelidir. *(Kural: `rbac_yetkilendirme`)*
- **Denetim Kaydı (Audit Log):** Fiyat, kapora, iptal ve dijital imza gibi kritik işlemlerin kim tarafından, ne zaman ve hangi değerlerle değiştirildiğinin değiştirilemez şekilde loglanması gerekir. *(Kural: `denetim_kaydi_audit`)*
- **Eşzamanlılık ve Çakışma Kontrolü:** Operasyon sorumlularının aynı kamyon veya aynı ekip şefi için aynı gün ve saat aralığında birden fazla iş ataması yapmasını engelleyecek çakışma kontrolü sağlanmalıdır. *(Kural: `eszamanlilik_cakisma`)*
- **Çevrimdışı Çalışma (Offline) ve Veri Senkronizasyonu:** Kamyon şoförlerinin bodrum kat veya şehirler arası yolda internet bağlantısı kesildiğinde fotoğraf ve imza verilerini cihazında tutması ve bağlantı geldiğinde çakışmasız senkronize etmesi gerekmektedir. *(Kural: `cevrimdisi_senkronizasyon`)*
- **Yasal Belge Saklama ve Arşivleme:** e-İrsaliye ve e-Fatura gibi mali ve resmi kayıtlar, yürürlükteki mevzuat gereği yasal saklama süresi boyunca silinemez biçimde arşivlenmelidir. *(Kural: `yasal_saklama_arsiv`)*
- **Kritik Kayıtların Otomatik Yedeklenmesi:** Müşteri, fatura, fotoğraf ve müşteri kayıtlarının donanım arızası veya veri kaybına karşı düzenli ve otomatik olarak yedeklenmesini talep etmektedir. *(Kural: `yedekleme_kurtarma`)*
