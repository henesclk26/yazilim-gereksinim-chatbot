# H04 — VERIFIED_FAST (evden eve nakliyat ve eşya depolama) | 80.49s

- Git: `ae36e95` | SHA-256: `83e39cc23eb6` | Story: 16 | Gizli: 7 | Bir Sistem Olarak: 0 | Kalan Totoloji: 0 | Eski Kural Temiz: True
- Doğrulanan Kanıt: 16/16 | Teyit Gerekli: 0 | Aktör Düzeltme (B5): 0 | Anlamsal Uyarı (B7): 0
- Kapsama: 5 → 0 (+5 story) | Tetikleyiciler: kvkk_hassas_veri, rbac_yetkilendirme, denetim_kaydi_audit, eszamanlilik_cakisma, cevrimdisi_senkronizasyon, yasal_saklama_arsiv, yedekleme_kurtarma

## User Story Listesi

### US-1
Bir eksper olarak, müşterinin eşya hacmini ve taşıma gereksinimlerini belirlemek için müşteri talebi üzerine keşif yaparak eşya hacmini, kat sayısını ve asansör ihtiyacını kaydetmek istiyorum.
Kabul Kriterleri:
- Eksper, eşya hacmi, kat sayısı ve dış cephe asansörü ihtiyacını sisteme girebilmelidir.
- Eksper, bu verilerle bir fiyat teklifi oluşturabilmelidir.
> **Kanıt (Doğrulandı — Tur 6):** "Müşteri arayınca eksper eve gidip ya da videodan bakıp eşya hacmini, kat sayısını ve asansör gerekip gerekmediğini girip fiyat teklifi çıkarıyo."

### US-2
Bir operasyon sorumlusu olarak, müşteri onayı sonrası taşıma operasyonunu planlamak için müşteri onayı sonrası uygun kamyon ve ekip listesini atamak istiyorum.
Kabul Kriterleri:
- Operasyon sorumlusu, müşteri onayı sonrası kamyon ve ekip ataması yapabilmelidir.
- Operasyon sorumlusu, atadığı kamyonun ve ekibin detaylarını sisteme girebilmelidir.
> **Kanıt (Doğrulandı — Tur 4, Tur 6):** "Müşteri onaylarsa operasyon sorumlusu uygun kamyon ve ekip atıyo."

### US-3
Bir kamyon şoförü olarak, taşıma öncesi ve sonrası operasyonel kanıtları sağlamak için yükleme öncesi ve sonrası eşya fotoğraflarını çekip müşteriden dijital imza almak istiyorum.
Kabul Kriterleri:
- Şoför, yükleme öncesi ve sonrası eşya fotoğraflarını çekebilmelidir.
- Şoför, bu fotoğraflar karşılığında müşteriden dijital imza alabilmelidir.
> **Kanıt (Doğrulandı — Tur 6):** "Taşıma günü şoför yüklemeden önce ve indirdikten sonra eşyaların fotoğrafını çekip müşteriden ekranda imza alıyo."

### US-4
Bir depo sorumlusu olarak, depolanan eşyaların kayıt altına alınmasını sağlamak için eşya girişi yaparken oda no, kutu sayısı, mühür no ve aylık kira bedelini kaydetmek istiyorum.
Kabul Kriterleri:
- Depo sorumlusu, eşya girişi sırasında oda no, kutu sayısı ve güvenlik mühür no'yu girebilmelidir.
- Depo sorumlusu, eşya girişi ile aylık kira bedelini sisteme işleyebilmelidir.
> **Kanıt (Doğrulandı — Tur 8):** "Depoya giren eşyalarda da oda numarası, kutu sayısı, güvenlik mühür numarası ve aylık kira bedeli tutulacak."

### US-5
Bir muhasebeci olarak, finansal işlemleri doğru bir şekilde kaydetmek için e-İrsaliye ve e-Fatura işlemlerini Paraşüt muhasebe sistemine aktarmak istiyorum.
Kabul Kriterleri:
- Muhasebeci, e-İrsaliye ve e-Fatura işlemlerini Paraşüt muhasebe sistemine aktarabilmelidir.
- Muhasebeci, tüm finansal kayıtları Paraşüt üzerinden yönetebilmelidir.
> **Kanıt (Doğrulandı — Tur 12):** "Faturaları e-İrsaliye ve e-Fatura kesiyoz, muhasebeci Paraşüt kullanıyo oraya geçsin."

### US-6
Bir operasyon sorumlusu olarak, müşteriye operasyon takibi hakkında bilgi vermek için taşıma günü sabahı müşteriye ekip yola çıktığını bildiren SMS göndermek istiyorum.
Kabul Kriterleri:
- Operasyon sorumlusu, taşıma günü sabahı müşteriye otomatik SMS gönderebilmelidir.
- SMS içeriği 'ekip yola çıktı' bilgisini içermelidir.
> **Kanıt (Doğrulandı — Tur 12):** "Taşıma günü sabahı müşteriye ekip yola çıktı diye SMS gitsin."

### US-7
Bir depo sorumlusu olarak, depolama sözleşmelerini güncel tutmak için depoya giren eşya için sözleşmeyi aylık otomatik olarak yenilemek istiyorum.
Kabul Kriterleri:
- Depo sorumlusu, depo sözleşmelerinin aylık otomatik yenilenmesini sağlayabilmelidir.
- Sözleşme yenileme tarihi sistem tarafından takip edilmelidir.
> **Kanıt (Doğrulandı — Tur 10, Tur 14):** "Depo sözleşmesi de her ay otomatik yenilensin."

### US-8
Bir muhasebeci olarak, depolama kirası ödeme takibini yapmak için iki ay üst üste ödenmeyen depo kirası için ofise otomatik uyarı düşmesini sağlamak istiyorum.
Kabul Kriterleri:
- Muhasebeci, iki ay üst üste ödenmeyen depo kirası için otomatik uyarı alabilmelidir.
- Uyarı, ilgili depo sorumlusu ve ofis yetkililerine iletilmelidir.
> **Kanıt (Doğrulandı — Tur 10):** "Depo kirası 2 ay üst üste ödenmezse ofise otomatik uyarı düşsün."

### US-9
Bir operasyon sorumlusu olarak, operasyonel kaynakların çakışmasını önlemek için aynı kamyon veya aynı ekip şefinin aynı gün ve saat aralığında ikinci bir işe atanmasını engellemek istiyorum.
Kabul Kriterleri:
- Sistem, aynı kamyonun aynı gün/saat aralığında birden fazla işe atanmasını engellemelidir.
- Sistem, aynı ekip şefinin aynı gün/saat aralığında birden fazla işe atanmasını engellemelidir.
> **Kanıt (Doğrulandı — Tur 10):** "Aynı kamyon ve aynı ekip şefi aynı gün aynı saat aralığında ikinci bir işe atanamaz."

### US-10
Bir operasyon sorumlusu olarak, kapora ve iptal koşullarını yönetmek için yüzde 30 kapora alınmadan kamyon atamasını kesinleştirmek istiyorum.
Kabul Kriterleri:
- Kamyon ataması, müşteriden %30 kapora alınmadan kesinleşemez.
- Sistem, kapora ödemesi olmadan operasyonel taahhüt vermeyi engellemelidir.
> **Kanıt (Doğrulandı — Tur 10):** "Müşteriden yüzde 30 kapora almadan kamyon kesin olarak bağlanmaz."

### US-11
Bir operasyon sorumlusu olarak, iptal durumlarında kapora iade politikasını uygulamak için taşınmaya 48 saatten az kala yapılan iptallerde kapora iadesini reddetmek istiyorum.
Kabul Kriterleri:
- Taşıma tarihinden 48 saat öncesine kadar yapılan iptallerde kapora iade edilmemelidir.
- Sistem, iptal talebi geldiğinde bu kuralı kontrol etmelidir.
> **Kanıt (Doğrulandı — Tur 14):** "Taşınmaya 48 saatten az kala iptal ederse kapora iade edilmesin."

### US-12
Bir eksper olarak, şoförlerin sadece kendisine atanan görev detaylarına odaklanmasını sağlamak için sistemin, şoföre yalnızca atanmış işin adres ve eşya listesini sunması istiyorum.
Kabul Kriterleri:
- Şoförler, sadece kendisine atanan işin adresini ve eşya listesini görebilmelidir.
- Şoförler, anlaşma fiyatını kesinlikle göremez.
> **Kanıt (Doğrulandı — Tur 16):** "Şoförler sadece kendi işinin adresini ve eşya listesini görsün, anlaşma fiyatını görmesin."

### US-13
Bir eksper olarak, internet kesintilerinde veri kaydetmek için şoför uygulamasında internet kesintisinde fotoğraf ve imzayı kaydetmek istiyorum.
Kabul Kriterleri:
- Şoför uygulaması, bodrum kat ve şehirler arası yollarda internet kesintisinde fotoğraf ve imza kaydedebilmelidir.
- Kaydedilen veriler internet geldiğinde otomatik olarak senkronize olmalıdır.
> **Kanıt (Doğrulandı — Tur 16):** "Şoförler bodrum katta ya da şehirler arası yolda internet çekmeyince imza ve fotoğrafı çekip kaydedebilsin, internet gelince yüklesin."

### US-14
Bir eksper olarak, araç konumunu takip etmek için Arvento araç takip sistemi ile araç konumunu görüntülemek istiyorum.
Kabul Kriterleri:
- Sistem, 6 kamyonun Arvento araç takip verilerini gerçek zamanlı olarak göstermelidir.
- Araçların güncel konum bilgisi sistem üzerinden izlenebilmelidir.
> **Kanıt (Doğrulandı — Tur 12):** "Kamyonlarda Arvento araç takip var, sistemden aracın nerde olduğu görünse harika olur."

### US-15
Bir eksper olarak, yoğun dönemlerde stabil çalışmak için yaz tayin dönemi yoğunluğunda sorunsuz çalışmak istiyorum.
Kabul Kriterleri:
- Sistem, yaz tayin dönemi yoğunluğunda performans düşüşü yaşamadan çalışmalıdır.
- Tüm operasyonel süreçler, yoğun dönemlerde kesintisiz devam edebilmelidir.
> **Kanıt (Doğrulandı — Tur 16):** "Yazın tayin dönemi çok yoğun oluyoz."

### US-16
Bir eksper olarak, müşteri bilgilerini kaydetmek için müşteri adı, TC kimlik no, telefon, çıkış ve varış adreslerini sisteme girmek istiyorum.
Kabul Kriterleri:
- Müşteri adı, TC kimlik no, telefon, çıkış ve varış adresleri bilgileri eksiksiz girilmelidir.
> **Kanıt (Doğrulandı — Tur 8):** "Müşteri adı, TC no, telefon, çıkış ve varış adresleri, kat ve dış cephe asansörü durumu"

## Gizli Gereksinimler
- **KVKK ve Kişisel Veri Güvenliği:** Müşteri adı, TC kimlik no, telefon ve adres gibi kişisel veriler KVKK uyarınca şifrelenerek saklanmalı ve yetkisiz erişime kapatılmalıdır. *(Kural: `kvkk_hassas_veri`)*
- **Rol Bazlı Yetkilendirme (RBAC):** Kamyon şoförleri, sadece kendi atandığı işin adresini ve eşya listesini görmeli; anlaşma fiyatı gibi hassas ticari bilgileri görmemelidir. *(Kural: `rbac_yetkilendirme`)*
- **Denetim Kaydı (Audit Log):** Eksper tarafından oluşturulan fiyat teklifleri, operasyon sorumlusu tarafından yapılan atamalar ve şoför tarafından alınan dijital imzalar değiştirilemez şekilde loglanmalıdır. *(Kural: `denetim_kaydi_audit`)*
- **Eşzamanlılık ve Çakışma Kontrolü:** Operasyon sorumlularının aynı anda farklı işleri planlaması durumunda, aynı kamyonun veya ekip şefinin aynı zaman diliminde çakışma yaşaması engellenmelidir. *(Kural: `eszamanlilik_cakisma`)*
- **Çevrimdışı Çalışma (Offline) ve Veri Senkronizasyonu:** Kamyon şoförleri, bodrum kat veya şehirler arası yolda internet bağlantısı kesildiğinde fotoğraf ve dijital imza gibi kritik verileri cihazda kaydetmeli ve bağlantı geldiğinde senkronize etmelidir. *(Kural: `cevrimdisi_senkronizasyon`)*
- **Yasal Belge Saklama ve Arşivleme:** Muhasebecinin oluşturduğu e-İrsaliye ve e-Fatura kayıtları, yasal mevzuata uygun olarak silinemez biçimde arşivlenmelidir. *(Kural: `yasal_saklama_arsiv`)*
- **Kritik Kayıtların Otomatik Yedeklenmesi:** Müşteri, fatura, fotoğraf ve müşteri kayıtlarının donanım arızası veya veri kaybına karşı düzenli ve otomatik olarak yedeklenmesini talep etmektedir. *(Kural: `yedekleme_kurtarma`)*
