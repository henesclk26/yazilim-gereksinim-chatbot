# H04 — VERIFIED_DEEP (evden eve nakliyat ve eşya depolama) | 117.75s

- SHA-256: `a82ef1da8b23` | Story: 14 | Gizli: 7 | Bir Sistem Olarak: 0 | Kalan Totoloji: 0 | Eski Kural Temiz: True
- Doğrulanan Kanıt: 14/14 | Kapsama: 5 → 0 (+5 story) | Tetikleyiciler: kvkk_hassas_veri, rbac_yetkilendirme, denetim_kaydi_audit, eszamanlilik_cakisma, cevrimdisi_senkronizasyon, yasal_saklama_arsiv, yedekleme_kurtarma

## User Story Listesi

### US-1
Bir eksper olarak, müşteri için doğru fiyat teklifi oluşturmak için eşya hacmi, kat sayısı ve asansör ihtiyacı gibi keşif verilerini sisteme girmek istiyorum.
Kabul Kriterleri:
- Eşya hacmi, kat sayısı ve dış cephe asansörü ihtiyacı bilgileri eksiksiz girilmeli.
- Fiyat teklifi, müşteri onayı için sisteme kaydedilmeli.
> **Kanıt (Doğrulandı — Tur 6):** "eksper eve gidip ya da videodan bakıp eşya hacmini, kat sayısını ve asansör gerekip gerekmediğini girip fiyat teklifi çıkarıyo."

### US-2
Bir operasyon sorumlusu olarak, taşıma operasyonunu planlamak için müşteri onayı sonrası uygun kamyon ve ekip listesini atamak istiyorum.
Kabul Kriterleri:
- Atanan kamyonun plakası ve ekip listesi operasyon kaydında tutulmalı.
- Operasyon sorumlusu, aynı kamyonun aynı gün/saat aralığında ikinci bir işe atanmasını engellemelidir.
> **Kanıt (Doğrulandı — Tur 4, Tur 6):** "Müşteri onaylarsa operasyon sorumlusu uygun kamyon ve ekip atıyo."

### US-3
Bir operasyon sorumlusu olarak, müşteriyi operasyon hakkında bilgilendirmek için taşıma günü sabahı müşteriye yola çıkış SMS'i göndermek istiyorum.
Kabul Kriterleri:
- SMS servisi entegrasyonu kullanılarak bilgilendirme yapılmalı.
- SMS, taşıma günü sabahı otomatik olarak tetiklenmelidir.
> **Kanıt (Doğrulandı — Tur 12):** "Taşıma günü sabahı müşteriye ekip yola çıktı SMS'i gönderilmesi."

### US-4
Bir kamyon şoförü olarak, teslimat sürecini dijital olarak belgelemek için yükleme öncesi ve sonrası eşya fotoğraflarını çekip müşteriden dijital imza almak istiyorum.
Kabul Kriterleri:
- Yükleme öncesi ve sonrası fotoğraflar, dijital imza ile eşleştirilmelidir.
- Fotoğraf ve imza verileri, operasyon kaydına kaydedilmelidir.
> **Kanıt (Doğrulandı — Tur 6):** "şoför yükleme öncesi/sonrası eşya fotoğrafı çekip müşteriden dijital imza alıyo."

### US-5
Bir depo sorumlusu olarak, depodaki eşya envanterini yönetmek için eşya giriş bilgilerini kaydetmek ve sözleşmeyi aylık otomatik yenilemek istiyorum.
Kabul Kriterleri:
- Eşya girişi sırasında oda no, kutu sayısı, güvenlik mühür no ve aylık kira bedeli tutulmalıdır.
- Depo sözleşmesi, her ay otomatik olarak yenilenmelidir.
> **Kanıt (Doğrulandı — Tur 8):** "depo eşya girişi (oda no, kutu sayısı, mühür no, aylık kira) ve sözleşmenin aylık otomatik yenilenmesi."

### US-6
Bir muhasebeci olarak, finansal kayıtları düzenlemek için e-İrsaliye ve e-Fatura verilerini Paraşüt muhasebe sistemine aktarmak istiyorum.
Kabul Kriterleri:
- e-İrsaliye ve e-Fatura verileri Paraşüt muhasebe ile entegre olmalıdır.
- Muhasebe, tüm finansal işlemleri bu entegrasyon üzerinden takip etmelidir.
> **Kanıt (Doğrulandı — Tur 12):** "e-İrsaliye, e-Fatura ve Paraşüt muhasebe aktarımı."

### US-7
Bir muhasebeci olarak, ödeme takibini yapmak için iki ay üst üste ödenmeyen depo kirası için ofise otomatik uyarı düşmesini sağlamak istiyorum.
Kabul Kriterleri:
- Uyarı, depo kirası ödemesinin 2 ay üst üste eksik olması durumunda tetiklenmelidir.
- Uyarı, ofis kullanıcılarına otomatik olarak iletilmelidir.
> **Kanıt (Doğrulandı — Tur 10):** "Depo kirası 2 ay üst üste ödenmezse ofise otomatik uyarı düşsün."

### US-8
Bir operasyon sorumlusu olarak, finansal riski yönetmek için yüzde 30 kapora alınmadan kamyonun kesin olarak bağlanmasını engellemek istiyorum.
Kabul Kriterleri:
- Kamyon bağlama işlemi, müşteriden %30 kapora alınması şartına bağlıdır.
- Kapora, operasyon kaydında zorunlu bir alan olarak tanımlanmalıdır.
> **Kanıt (Doğrulandı — Tur 10):** "yüzde 30 kapora alınmadan kamyon kesin olarak bağlanmaz."

### US-9
Bir kamyon şoförü olarak, görevini yetki sınırları içinde yerine getirmek için sadece kendi işinin adresini ve eşya listesini görmeyi sağlamak istiyorum.
Kabul Kriterleri:
- Şoför, kendisine atanan işin adres ve eşya listesini görebilmelidir.
- Şoför, işin anlaşma fiyatı veya finansal detaylarını görmemelidir.
> **Kanıt (Doğrulandı — Tur 16):** "Şoförler yalnızca kendi işlerinin adresini ve eşya listesini görebilir, anlaşma fiyatını görmez."

### US-10
Bir operasyon sorumlusu olarak, taşınmaya 48 saatten az kala yapılan iptallerde kapora iade etmemek için iptal edilen işin kapora iadesini otomatik olarak engellemek istiyorum.
Kabul Kriterleri:
- Taşınmaya 48 saatten az kala yapılan iptallerde kapora iade edilmemelidir.
> **Kanıt (Doğrulandı — Tur 14):** "bi de taşınmaya 48 saatten az kala iptal ederse kapora iade edilmesin."

### US-11
Bir eksper olarak, araç konumunu takip etmek için Arvento araç takip sistemi ile kamyonun anlık konumunu görüntülemek istiyorum.
Kabul Kriterleri:
- Arvento araç takip sistemi entegre edilmelidir.
> **Kanıt (Doğrulandı — Tur 12):** "Kamyonlarda Arvento araç takip var, sistemden aracın nerde olduğu görünse harika olur."

### US-12
Bir eksper olarak, internet kesintisinde veri kaydetmek için bodrum kat ve şehirler arası yollarda internet kesintisinde fotoğraf ve imza kaydetmek istiyorum.
Kabul Kriterleri:
- Şoför uygulaması, bodrum kat ve şehirler arası yollarda internet kesintisinde fotoğraf/imza kaydedip sonra senkronize edebilmelidir.
> **Kanıt (Doğrulandı — Tur 16):** "Şoförler bodrum katta ya da şehirler arası yolda internet çekmeyince imza ve fotoğrafı çekip kaydedebilsin, internet gelince yüklesin."

### US-13
Bir operasyon sorumlusu olarak, yoğun dönemde sistemin stabil çalışmasını sağlamak için yaz tayin dönemi yoğunluğunda sistemin performansını korumak istiyorum.
Kabul Kriterleri:
- Sistem, yaz tayin dönemi yoğunluğunda sorunsuz çalışmalıdır.
> **Kanıt (Doğrulandı — Tur 16):** "Yazın tayin dönemi çok yoğun oluyoz."

### US-14
Bir operasyon sorumlusu olarak, müşteri verilerini merkezi bir yerde tutmak için müşteri bilgilerini sisteme işlemek istiyorum.
Kabul Kriterleri:
- Müşteri adı, TC kimlik no, telefon, çıkış ve varış adresleri eksiksiz kaydedilmeli.
- Sistem, müşteri bilgilerini doğru bir şekilde tutmalıdır.
> **Kanıt (Doğrulandı — Tur 8):** "Müşteri adı, TC no, telefon, çıkış ve varış adresleri, kat ve dış cephe asansörü durumu"

## Gizli Gereksinimler
- **KVKK ve Kişisel Veri Güvenliği:** Müşteri adı, TC kimlik no, telefon ve adres gibi kişisel veriler KVKK uyarınca şifrelenerek saklanmalı ve yalnızca yetkili personele açılmalıdır. *(Kural: `kvkk_hassas_veri`)*
- **Rol Bazlı Yetkilendirme (RBAC):** Sistemdeki tüm kullanıcı rolleri (Operasyon Sorumlusu, Şoför, Muhasebeci vb.) arasında ekran ve veri erişim sınırları kesin olarak ayrıştırılmalıdır. *(Kural: `rbac_yetkilendirme`)*
- **Denetim Kaydı (Audit Log):** Fiyat, kapora, operasyon onayı, iptal ve teslimat/teslim alma gibi kritik işlemler kim tarafından, ne zaman ve hangi değerlerle değiştirildiğine dair değiştirilemez loglanmalıdır. *(Kural: `denetim_kaydi_audit`)*
- **Eşzamanlılık ve Çakışma Kontrolü:** Aynı kamyon veya aynı ekip şefi üzerinde birden fazla işin aynı gün/saat aralığında atanması durumunda çakışma engellenerek çifte rezervasyon önlenmelidir. *(Kural: `eszamanlilik_cakisma`)*
- **Çevrimdışı Çalışma (Offline) ve Veri Senkronizasyonu:** Şoförlerin bodrum kat veya şehirler arası yolda internet kesintisi yaşarken fotoğraf ve dijital imza gibi verileri yerel olarak kaydedip, bağlantı geldiğinde çakışmasız senkronize etmesi sağlanmalıdır. *(Kural: `cevrimdisi_senkronizasyon`)*
- **Yasal Belge Saklama ve Arşivleme:** e-İrsaliye, e-Fatura ve sözleşme gibi yasal belgeler, mevzuatın gerektirdiği süre boyunca silinemez biçimde arşivlenmelidir. *(Kural: `yasal_saklama_arsiv`)*
- **Veri Bütünlüğü ve Felaket Kurtarma:** Sistem, müşteri, fatura ve operasyonel verilerin donanım arızası veya veri kaybına karşı düzenli ve otomatik olarak yedeklenmesini sağlamalıdır. *(Kural: `yedekleme_kurtarma`)*
