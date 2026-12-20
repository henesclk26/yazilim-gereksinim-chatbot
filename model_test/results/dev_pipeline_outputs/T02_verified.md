# T02 — 4 Katmanlı Doğrulamalı Rapor (86.46s)

- Tetiklenen kurallar: kvkk_hassas_veri, rbac_yetkilendirme, denetim_kaydi_audit, eszamanlilik_cakisma, cevrimdisi_senkronizasyon, yasal_saklama_arsiv
- İlk eksik: 3 → Kapsama döngüsü sonrası: 0
- Doğrulanan story: 13/13 | Totoloji onarımı: 3

## User Story Listesi

### US-1
Bir Operasyon uzmanı olarak, müşteri taleplerini sisteme işlemek için müşteri talebi üzerinden sevkiyat kaydı oluşturmak istiyorum.
Kabul Kriterleri:
- Sevkiyat kaydı, koli barkodları ve araç kapasitesi verilerini içermelidir.
- Sevkiyat kaydı oluşturulduğunda sistem, ilgili sevkiyatı takip edilebilir bir ID ile kaydetmelidir.
> **Kanıt (Doğrulandı — Tur 4):** "Müşteri telefonla ya da e-postayla talep gönderiyor, operasyon uzmanı sevkiyat kaydını açıyor."

### US-2
Bir Dispeçer olarak, sevkiyat gereksinimlerini karşılayacak en uygun kaynakları belirlemek için sevkiyat kaydına uygun araç ve şoför ataması gerçekleştirmek istiyorum.
Kabul Kriterleri:
- Soğuk zincir yükleri yalnızca frigorifik araca atanmalıdır.
- Şoför ataması yapılırken şoförün o günkü çalışma durumu kontrol edilmelidir.
> **Kanıt (Doğrulandı — Tur 4):** "Sonra dispeçer araç ve şoför atıyor."

### US-3
Bir Depocu olarak, yükleme sürecini güvenli bir şekilde kaydetmek için kolileri barkod okutarak araca yüklemek ve hasarı fotoğraflamak istiyorum.
Kabul Kriterleri:
- Her koli barkod okutulduğunda sevkiyat kaydına işlenmelidir.
- Hasarlı veya eksik koli durumları, yükleme anında fotoğraf ile belgelenmelidir.
> **Kanıt (Doğrulandı — Tur 8):** "Depocu barkodlu kolileri okutup araca yüklüyor. Eksik ya da hasarlı koli olursa fotoğrafını çekiyor."

### US-4
Bir Şoför olarak, sevkiyatın durumunu anlık bildirmek için mobil uygulama üzerinden 'yola çıktım' ve 'teslim ettim' durumlarını işaretlemek istiyorum.
Kabul Kriterleri:
- Şoför uygulaması Android işletim sistemini desteklemelidir.
- Durum güncellemeleri, sevkiyat kaydında anlık olarak görünmelidir.
> **Kanıt (Doğrulandı — Tur 10):** "Şoför de telefondan 'yola çıktım', 'teslim ettim' tuşlarına bassın."

### US-5
Bir Müşteri ve alıcı olarak, teslimat sürecini dijitalleştirmek için teslimatta mobil cihazından dijital imza ile teslimatı onaylamak istiyorum.
Kabul Kriterleri:
- Dijital imza, sevkiyat kaydında teslimat kanıtı olarak saklanmalıdır.
- Teslimat onayı, sevkiyatın durumunu 'teslim edildi' olarak güncellemelidir.
> **Kanıt (Doğrulandı — Tur 12):** "Alıcı telefonda imza atsın, kâğıt irsaliye kalksın."

### US-6
Bir Müşteri ve alıcı olarak, sevkiyatın konumunu anlık takip etmek için web takip linki üzerinden sevkiyatın aracını canlı izlemek istiyorum.
Kabul Kriterleri:
- Takip linki, sevkiyatın güncel konumunu Mobiliz entegrasyonu ile göstermelidir.
- Takip linki, sevkiyatın tüm aşamalarını (yola çıkış, teslimat vb.) göstermelidir.
> **Kanıt (Doğrulandı — Tur 10, Tur 20):** "Müşteri takip linkinden aracı görebilsin."

### US-7
Bir Satış müdürü olarak, fiyatlandırma politikalarını yönetmek için anlaşmalı müşterilere özel fiyat listelerini değiştirmek istiyorum.
Kabul Kriterleri:
- Fiyatlandırma, kilo, desi ve mesafeye göre hesaplanmalıdır.
- Fiyat listesi değişiklikleri, denetim kaydında (kim/ne zaman) loglanmalıdır.
> **Kanıt (Doğrulandı — Tur 20):** "Fiyat listesini sadece satış müdürü değiştirebilsin."

### US-8
Bir Müşteri ve alıcı olarak, sevkiyat geçmişini kontrol etmek için sadece kendi sevkiyatlarına ait kayıtları görüntülemek istiyorum.
Kabul Kriterleri:
- Müşteri, sisteme giriş yaptığında sadece kendi sevkiyatlarını filtreleyebilmelidir.
- Sevkiyat detayları, koli barkodları ve teslimat imzası bilgilerini içermelidir.
> **Kanıt (Doğrulandı — Tur 4, Tur 10, Tur 20):** "Müşteri sadece kendi sevkiyatlarını görebilsin."

### US-9
Bir Satış müdürü olarak, finansal süreçleri otomatikleştirmek için ay sonunda müşterilere toplu fatura kesmek ve muhasebe sistemine aktarmak istiyorum.
Kabul Kriterleri:
- Toplu fatura kesimi, sevkiyat kayıtlarındaki nihai fiyatlandırmaya dayanmalıdır.
- Fatura verileri, Mikro muhasebe entegrasyonu ile otomatik aktarılmalıdır.
> **Kanıt (Doğrulandı — Tur 14):** "Ay sonunda müşteriye toplu fatura kesilir, Mikro muhasebe programına aktarılsın."

### US-10
Bir Operasyon uzmanı olarak, performans metriklerini izlemek için aylık raporlar aracılığıyla araç başına gelir, gecikme ve hasar oranlarını analiz etmek istiyorum.
Kabul Kriterleri:
- Raporlar, araç bazında toplam geliri göstermelidir.
- Gecikmeli teslimat oranı, belirlenen zaman çizelgesine göre hesaplanmalıdır.
> **Kanıt (Doğrulandı — Tur 16):** "Aylık olarak araç başına gelir, gecikmeli teslimat oranı ve hasar oranı."

### US-11
Bir Şoför olarak, alıcı yoksa teslimatı tekrar denemek için alıcı bulunamazsa iki kez daha deneme istiyorum.
Kabul Kriterleri:
- Alıcı yoksa şoför iki kez daha deneme
- Yük depoya iade edilmeli
> **Kanıt (Doğrulandı — Tur 12):** "Alıcı yoksa şoför iki kez daha dener, olmazsa yük depoya iade edilir"

### US-12
Bir Şoför olarak, teslimat sürecini dijitalleştirmek için alıcının mobil cihazından dijital imza onayı almak istiyorum.
Kabul Kriterleri:
- Alıcı telefonda dijital imza atmalı
- Kâğıt irsaliye kalkmalı
> **Kanıt (Doğrulandı — Tur 12):** "Alıcı teslimatta telefonda dijital imza atar (kâğıt irsaliye kalkar)"

### US-13
Bir Satış müdürü olarak, satış stratejilerini fiyatlandırma üzerinden optimize etmek için fiyat listesi üzerinde düzenleme yapabilmek istiyorum.
Kabul Kriterleri:
- Ofiste 15 kişi
- 60 şoför
> **Kanıt (Doğrulandı — Tur 20):** "Fiyat listesini sadece satış müdürü değiştirebilsin."

## Gizli Gereksinimler
- **Kişisel Veri Güvenliği ve KVKK Uyumu:** Alıcı ve şoförlerin TC kimlik numarası, telefon, adres ve dijital imza gibi kişisel/özel nitelikli verileri, KVKK gereği şifreli saklanmalı ve erişimi sıkı denetim altında tutulmalıdır. *(Kural: `kvkk_hassas_veri`)*
- **Rol Bazlı Erişim Kontrolü (RBAC):** Sistemdeki tüm kullanıcı rolleri (Operasyon Uzmanı, Dispeçer, Şoför, Satış Müdürü vb.) için ekran ve veri erişim sınırları kesin olarak ayrıştırılmalıdır. Örneğin, Müşteri sadece kendi sevkiyatlarını görebilmelidir. *(Kural: `rbac_yetkilendirme`)*
- **Değişmez Denetim Kaydı (Audit Log):** Fiyat listesi değişiklikleri, sevkiyat durum güncellemeleri (teslim/teslim alma) ve hasar fotoğrafları gibi kritik işlemler, kimin, ne zaman ve hangi eski/yeni değerle değiştirdiğini gösteren değiştirilemez loglanmalıdır. *(Kural: `denetim_kaydi_audit`)*
- **Kaynak Çakışma Kontrolü:** Dispeçer ve Operasyon Uzmanı aynı anda araç veya şoför ataması yaparken, aynı kaynağın çifte rezervasyon veya veri çakışması yaşaması engellenmelidir. *(Kural: `eszamanlilik_cakisma`)*
- **Çevrimdışı Çalışma ve Senkronizasyon:** Şoförlerin Android uygulaması, internetin çekmediği şehirler arası güzergahlarda (yol/depocu) kayıtları yerel olarak tutmalı ve bağlantı geldiğinde çakışmasız senkronize etmelidir. *(Kural: `cevrimdisi_senkronizasyon`)*
- **Yasal Belge Arşivleme ve Muhasebe Entegrasyonu:** Sevkiyat bazlı kesilen faturalar ve dijital imza ile oluşturulan irsaliyeler, mevzuat gereği yasal süre boyunca silinemez biçimde arşivlenmeli ve Mikro muhasebe ile entegre edilmelidir. *(Kural: `yasal_saklama_arsiv`)*
