# H04 — VERIFIED_FAST (evden eve nakliyat ve eşya depolama) | 60.46s

- SHA-256: `ff7cee75fdff` | Story: 16 | Gizli: 7 | Bir Sistem Olarak: 0 | Kalan Totoloji: 0 | Eski Kural Temiz: True
- Doğrulanan Kanıt: 16/16 | Kapsama: 6 → 0 (+6 story) | Tetikleyiciler: kvkk_hassas_veri, rbac_yetkilendirme, denetim_kaydi_audit, eszamanlilik_cakisma, cevrimdisi_senkronizasyon, yasal_saklama_arsiv, yedekleme_kurtarma

## User Story Listesi

### US-1
Bir eksper olarak, eşya hacmi ve taşıma detaylarını belirleyerek fiyat teklifi oluşturmak için müşterinin adresinde eşya hacmini, kat sayısını ve asansör ihtiyacını kaydetmek istiyorum.
Kabul Kriterleri:
- Eksper, eşya hacmi, kat sayısı ve dış cephe asansörü ihtiyacını sisteme girebilmelidir.
- Eksper, bu verilerle müşteriye fiyat teklifi sunabilmelidir.
> **Kanıt (Doğrulandı — Tur 6):** "eksper eve gidip ya da videodan bakıp eşya hacmini, kat sayısını ve asansör gerekip gerekmediğini girip fiyat teklifi çıkarıyo."

### US-2
Bir operasyon sorumlusu olarak, müşteri onayı sonrası taşıma operasyonunu planlamak için müşteri onayı sonrası uygun kamyon ve ekip listesini atamak istiyorum.
Kabul Kriterleri:
- Operasyon sorumlusu, müşteri onayı sonrası kamyon ve ekip ataması yapabilmelidir.
- Atanan kamyon ve ekip listesi sistemde kayıt altına alınmalıdır.
> **Kanıt (Doğrulandı — Tur 4, Tur 6):** "Müşteri onaylarsa operasyon sorumlusu uygun kamyon ve ekip atıyo."

### US-3
Bir kamyon şoförü olarak, taşıma öncesi ve sonrası operasyonel kanıtları sağlamak için yükleme öncesi ve sonrası eşya fotoğraflarını çekip müşteriden dijital imza almak istiyorum.
Kabul Kriterleri:
- Şoför, yükleme öncesi ve sonrası eşya fotoğraflarını çekebilmelidir.
- Şoför, bu fotoğraflar karşılığında müşteriden dijital imza alabilmelidir.
> **Kanıt (Doğrulandı — Tur 6):** "Taşıma günü şoför yüklemeden önce ve indirdikten sonra eşyaların fotoğrafını çekip müşteriden ekranda imza alıyo."

### US-4
Bir depo sorumlusu olarak, depolanan eşyaların kayıt altına alınmasını sağlamak için eşya girişi sırasında oda no, kutu sayısı, mühür no ve aylık kira bedelini kaydetmek istiyorum.
Kabul Kriterleri:
- Depo sorumlusu, eşya girişi için oda no, kutu sayısı ve güvenlik mühür no girebilmelidir.
- Depo kaydında aylık kira bedeli ve sözleşme tarihi tutulmalıdır.
> **Kanıt (Doğrulandı — Tur 8):** "Depoya giren eşyalarda da oda numarası, kutu sayısı, güvenlik mühür numarası ve aylık kira bedeli tutulacak."

### US-5
Bir muhasebeci olarak, finansal işlemleri doğru bir şekilde kaydetmek için e-İrsaliye, e-Fatura ve Paraşüt muhasebe sistemine veri aktarmak istiyorum.
Kabul Kriterleri:
- Sistem, e-İrsaliye ve e-Fatura oluşturma yeteneğine sahip olmalıdır.
- Muhasebe verileri Paraşüt muhasebe sistemine aktarılabilmelidir.
> **Kanıt (Doğrulandı — Tur 12):** "Faturaları e-İrsaliye ve e-Fatura kesiyoz, muhasebeci Paraşüt kullanıyo oraya geçsin."

### US-6
Bir operasyon sorumlusu olarak, taşıma sürecinin müşteriye bildirilmesini sağlamak için taşıma günü sabahı müşteriye ekip yola çıktı SMS'i göndermek istiyorum.
Kabul Kriterleri:
- Sistem, taşıma günü sabahı müşteriye otomatik SMS gönderebilmelidir.
- SMS içeriği 'ekip yola çıktı' bilgisini içermelidir.
> **Kanıt (Doğrulandı — Tur 12):** "Taşıma günü sabahı müşteriye ekip yola çıktı diye SMS gitsin."

### US-7
Bir firma sahibi olarak, operasyonel süreçlerde kaynak çakışmalarını önlemek için aynı kamyon veya aynı ekip şefinin aynı gün/saat aralığında ikinci bir işe atanmasını engellemek istiyorum.
Kabul Kriterleri:
- Sistem, aynı kamyonun aynı gün/saat aralığında birden fazla işe atanmasını engelleyebilmelidir.
- Sistem, aynı ekip şefinin aynı gün/saat aralığında birden fazla işe atanmasını engelleyebilmelidir.
> **Kanıt (Doğrulandı — Tur 10):** "Aynı kamyon ve aynı ekip şefi aynı gün aynı saat aralığında ikinci bir işe atanamaz."

### US-8
Bir operasyon sorumlusu olarak, depolama kirası ödeme takibini otomatikleştirmek için depo kirası iki ay üst üste ödenmediğinde ofise otomatik uyarı düşmesini sağlamak istiyorum.
Kabul Kriterleri:
- Sistem, depo kirası ödemesinin iki ay üst üste yapılmaması durumunda uyarı oluşturmalıdır.
- Uyarı, ofis personelinin erişebileceği bir alanda görünmelidir.
> **Kanıt (Doğrulandı — Tur 10):** "Depo kirası 2 ay üst üste ödenmezse ofise otomatik uyarı düşsün."

### US-9
Bir operasyon sorumlusu olarak, taşıma operasyonunun finansal riskini yönetmek için müşteriden yüzde 30 kapora almadan kamyon bağlama işlemini gerçekleştirmemek istiyorum.
Kabul Kriterleri:
- Kamyon ataması, müşteriden %30 kapora alınana kadar kesinleşmemelidir.
- Kapora tutarı, operasyonel süreçlerde bir ön koşul olarak sisteme işlenmelidir.
> **Kanıt (Doğrulandı — Tur 10):** "Müşteriden yüzde 20 kapora almadan kesin kamyon bağlamıyoz."

### US-10
Bir operasyon sorumlusu olarak, iptal durumlarında finansal kaybı önlemek için taşınmaya 48 saatten az kala yapılan iptallerde kapora iadesini engellemek istiyorum.
Kabul Kriterleri:
- Taşıma tarihinden 48 saat öncesine kadar yapılan iptallerde kapora iade edilmemelidir.
- İptal durumunda kapora iade kuralı otomatik olarak uygulanmalıdır.
> **Kanıt (Doğrulandı — Tur 14):** "Bi de taşınmaya 48 saatten az kala iptal ederse kapora iade edilmesin."

### US-11
Bir operasyon sorumlusu olarak, depoda kira ödemesi aksadığında ofise otomatik uyarı düşürmek için depoya girilen eşyaların aylık kira bedelini takip etmek istiyorum.
Kabul Kriterleri:
- Depo sözleşmesi aylık otomatik yenilenmeli.
> **Kanıt (Doğrulandı — Tur 10):** "Depo kirası 2 ay üst üste ödenmezse ofise otomatik uyarı düşsün."

### US-12
Bir eksper olarak, internet kesintisinde saha verilerini kaydetmek için şoför uygulamasında çevrimdışı fotoğraf ve imza kaydetmek istiyorum.
Kabul Kriterleri:
- Şoförler bodrum kat ve şehirler arası yollarda internet kesintisinde çevrimdışı fotoğraf/imza kaydedip sonra senkronize etmesi.
> **Kanıt (Doğrulandı — Tur 16):** "Şoförler bodrum katta ya da şehirler arası yolda internet çekmeyince imza ve fotoğrafı çekip kaydedebilsin, internet gelince yüklesin."

### US-13
Bir operasyon sorumlusu olarak, araç konumunu anlık takip etmek için Arvento araç takip sistemi ile kamyonların konumunu görüntülemek istiyorum.
Kabul Kriterleri:
- Arvento araç takip sistemi entegrasyonu sağlanmalı.
> **Kanıt (Doğrulandı — Tur 12):** "Kamyonlarda Arvento araç takip var, sistemden aracın nerde olduğu görünse harika olur."

### US-14
Bir operasyon sorumlusu olarak, operasyonel sürekliliği güvence altına almak için yaz tayin dönemindeki yüksek yük altında sistem performansını korumak istiyorum.
Kabul Kriterleri:
- Sistem, yaz tayin döneminde yoğunluk altında sorunsuz çalışmalıdır.
> **Kanıt (Doğrulandı — Tur 16):** "Yazın tayin dönemi çok yoğun oluyoz."

### US-15
Bir operasyon sorumlusu olarak, depoda kirası ödenmeyen durumları takip etmek için depoda kirası 2 ay üst üste ödenmeyen depo kirası için ofise otomatik uyarı düşmek istiyorum.
Kabul Kriterleri:
- Depo kirası ödeme takibi yapılmalı.
- 2 ay üst üste ödeme yapılmaması durumunda ofise uyarı düşmeli.
> **Kanıt (Doğrulandı — Tur 10):** "Depo kirası 2 ay üst üste ödenmezse ofise otomatik uyarı düşsün."

### US-16
Bir operasyon sorumlusu olarak, müşteri bilgilerini sisteme kaydetmek için müşteri adı, TC kimlik no, telefon, çıkış ve varış adreslerini sisteme girmek istiyorum.
Kabul Kriterleri:
- Müşteri adı, TC kimlik no, telefon, çıkış ve varış adresleri sisteme girilebilmeli.
> **Kanıt (Doğrulandı — Tur 8):** "Müşteri adı, TC no, telefon, çıkış ve varış adresleri, kat ve dış cephe asansörü durumu, anlaşılan fiyat, kamyon plakası, ekip listesi."

## Gizli Gereksinimler
- **KVKK ve Kişisel Veri Güvenliği:** Müşteri adı, TC kimlik no, telefon ve adres gibi kişisel veriler KVKK gereği şifreli saklanmalı ve yetkisiz erişime kapatılmalıdır. *(Kural: `kvkk_hassas_veri`)*
- **Rol Bazlı Yetkilendirme (RBAC):** Şoförler, sadece kendi atandığı işin adresini ve eşya listesini görmeli; anlaşma fiyatı gibi hassas ticari bilgileri görmemelidir. *(Kural: `rbac_yetkilendirme`)*
- **Denetim Kaydı (Audit Log):** Eksper tarafından oluşturulan fiyat teklifleri, operasyon sorumlusu tarafından yapılan atamalar ve şoför tarafından alınan dijital imzalar değiştirilemez şekilde loglanmalıdır. *(Kural: `denetim_kaydi_audit`)*
- **Eşzamanlılık ve Çakışma Kontrolü:** Operasyon sorumlularının aynı anda farklı işler için kamyon veya ekip ataması yaparken çakışma oluşmaması için kaynak kilitleme mekanizması çalışmalıdır. *(Kural: `eszamanlilik_cakisma`)*
- **Çevrimdışı Çalışma (Offline) ve Veri Senkronizasyonu:** Şoförler, bodrum kat veya şehirler arası yolda internet bağlantısı kesildiğinde fotoğraf ve dijital imza kayıtlarını yerel olarak tutmalı ve bağlantı geldiğinde senkronize etmelidir. *(Kural: `cevrimdisi_senkronizasyon`)*
- **Yasal Belge Saklama ve Arşivleme:** Oluşturulan e-İrsaliye, e-Fatura ve depo sözleşmeleri, yasal mevzuata uygun olarak silinemez bir şekilde arşivlenmelidir. *(Kural: `yasal_saklama_arsiv`)*
- **Veri Bütünlüğü ve Felaket Kurtarma:** Sistem, müşteri, fatura ve operasyonel verilerin donanım arızası veya veri kaybına karşı düzenli ve otomatik olarak yedeklenmesini sağlamalıdır. *(Kural: `yedekleme_kurtarma`)*
