# T02 — think=False + 4 Katman (63.06s)

## User Story Listesi

### US-1
Bir Operasyon uzmanı olarak, müşteri taleplerini operasyonel sevkiyat süreçlerine dönüştürmek için müşteri taleplerini baz alarak sevkiyat kaydı oluşturmak istiyorum.
Kabul Kriterleri:
- Sevkiyat kaydı, müşteri talebi üzerinden oluşturulur.
- Sevkiyat kaydı, koli barkodları ve araç kapasitesi gibi verileri içermelidir.
> **Kanıt (Doğrulandı — Tur 4):** "Müşteri telefonla ya da e-postayla talep gönderiyor, operasyon uzmanı sevkiyat kaydını açıyor."

### US-2
Bir Dispeçer olarak, sevkiyat gereksinimlerine uygun kaynakları eşleştirmek için sevkiyat kaydına uygun araç ve şoför ataması gerçekleştirmek istiyorum.
Kabul Kriterleri:
- Soğuk zincir yükleri yalnızca frigorifik araca atanır.
- Şoför ataması, şoförün o günkü çalışma durumuna göre yapılmalıdır.
> **Kanıt (Doğrulandı — Tur 4):** "Sonra dispeçer araç ve şoför atıyor."

### US-3
Bir Depocu olarak, sevkiyata dahil kolileri sisteme işlemek için kolileri barkod okutarak sisteme yüklemek istiyorum.
Kabul Kriterleri:
- Eksik veya hasarlı koli durumları fotoğraf ile kayıt altına alınır.
- Sevkiyat kaydı, koli barkodları verisini içermelidir.
> **Kanıt (Doğrulandı — Tur 8):** "Depocu barkodlu kolileri okutup araca yüklüyor."

### US-4
Bir Şoför olarak, sevkiyatın operasyonel durumunu güncellemek için sevkiyatın yola çıkış ve teslimat durumlarını işaretlemek istiyorum.
Kabul Kriterleri:
- Şoför, mobil uygulama üzerinden durum güncellemelerini yapar.
- Şoförün çalışma durumu, araç ataması sırasında kontrol edilir.
> **Kanıt (Doğrulandı — Tur 10):** "Şoför de telefondan 'yola çıktım', 'teslim ettim' tuşlarına bassın."

### US-5
Bir Müşteri ve alıcı olarak, teslimat sürecini dijital olarak tamamlamak için teslimatta mobil cihazından dijital imza atmak istiyorum.
Kabul Kriterleri:
- Teslimat onayı, alıcının mobil cihazından dijital imza ile alınır.
- Teslimat sonrası hasar fotoğrafları ve imza verisi kaydedilir.
> **Kanıt (Doğrulandı — Tur 12):** "Alıcı telefonda imza atsın, kâğıt irsaliye kalksın."

### US-6
Bir Müşteri ve alıcı olarak, sevkiyatın anlık konumunu takip etmek için takip linki üzerinden sevkiyat aracını canlı izlemek istiyorum.
Kabul Kriterleri:
- Araç konumu, Mobiliz entegrasyonu ile anlık olarak gösterilir.
- Müşteri, yalnızca kendi sevkiyatlarına ait takip linkini kullanır.
> **Kanıt (Doğrulandı — Tur 10, Tur 20):** "Müşteri takip linkinden aracı görebilsin."

### US-7
Bir Satış müdürü olarak, fiyatlandırma politikalarını yönetmek için fiyat listelerini güncelleyerek yönetmek istiyorum.
Kabul Kriterleri:
- Fiyatlandırma, kilo, desi ve mesafeye göre hesaplanır.
- Anlaşmalı müşterilere özel fiyat listeleri tanımlanabilir.
> **Kanıt (Doğrulandı — Tur 20):** "Fiyat listesini sadece satış müdürü değiştirebilsin."

### US-8
Bir Satış müdürü olarak, finansal süreçleri otomatikleştirmek için ay sonunda müşterilere toplu fatura kesmek istiyorum.
Kabul Kriterleri:
- Toplu fatura kesimi, aylık sevkiyat verileri üzerinden oluşturulur.
- Fatura verileri Mikro muhasebe sistemine aktarılır.
> **Kanıt (Doğrulandı — Tur 14):** "Ay sonunda müşteriye toplu fatura kesiyoruz, Mikro muhasebe programına aktarılsın."

### US-9
Bir Şoför olarak, alıcı bulunamasa sevkiyatı tekrar denemek için alıcı yoksa şoför iki kez daha denemek istiyorum.
Kabul Kriterleri:
- Alıcı yoksa şoför iki kez daha denemeli
- Yük teslimat yapılamazsa depoya iade edilmeli
> **Kanıt (Doğrulandı — Tur 12):** "Alıcı yoksa şoför iki kez daha dener, olmazsa yük depoya iade edilir"

### US-10
Bir Şoför olarak, teslimat sürecini dijitalleştirmek için alıcı telefonda dijital imza atmak istiyorum.
Kabul Kriterleri:
- Alıcı teslimatta dijital imza atmalı
- Kâğıt irsaliye kullanımı tamamen kalkmalı
> **Kanıt (Doğrulandı — Tur 12):** "Alıcı teslimatta telefonda dijital imza atar (kâğıt irsaliye kalkar)"

### US-11
Bir Satış müdürü olarak, aylık performans metriklerini izlemek için aylık raporları oluşturmak istiyorum.
Kabul Kriterleri:
- Aylık raporlar araç başına gelir, gecikmeli teslimat oranı ve hasar oranını içermeli
- Raporlar 15 ofis kullanıcısı ve 60 şoförün verilerini baz almalı
> **Kanıt (Doğrulandı — Tur 16):** "Aylık olarak araç başına gelir, gecikmeli teslimat oranı ve hasar oranı."

## Gizli Gereksinimler
- **KVKK ve Kişisel Veri Güvenliği:** Teslimatta alınan dijital imza, alıcının telefon numarası ve adres bilgileri KVKK gereği şifreli saklanmalı ve erişim denetimi sağlanmalıdır. *(Kural: `kvkk_hassas_veri`)*
- **Rol Bazlı Yetkilendirme (RBAC):** Müşteri, yalnızca kendi sevkiyatlarını görebilmeli; Satış Müdürü ise fiyat listesi üzerinde yetkilendirilmelidir. *(Kural: `rbac_yetkilendirme`)*
- **Denetim Kaydı (Audit Log):** Fiyat listesi değişikliği, sevkiyat teslimatı ve hasar fotoğraflarının sisteme girişi kim tarafından ne zaman yapıldığı loglanmalıdır. *(Kural: `denetim_kaydi_audit`)*
- **Eşzamanlılık ve Çakışma Kontrolü:** Dispeçer ve Operasyon Uzmanı aynı anda araç ataması yaparken, araç kapasitesi ve şoför çalışma durumu çakışma kontrolü ile yönetilmelidir. *(Kural: `eszamanlilik_cakisma`)*
- **Çevrimdışı Çalışma (Offline) ve Veri Senkronizasyonu:** Şoförlerin Android uygulaması, internetin çekmediği şehirler arası güzergahlarda teslimat ve durum güncellemelerini yerel olarak kaydetmeli ve bağlantı geldiğinde senkronize etmelidir. *(Kural: `cevrimdisi_senkronizasyon`)*
- **Yasal Belge Saklama ve Arşivleme:** Ay sonunda kesilen toplu faturalar ve sevkiyat kayıtları, mevzuat gereği silinemez biçimde arşivlenmelidir. *(Kural: `yasal_saklama_arsiv`)*
- **Veri Bütünlüğü ve Felaket Kurtarma:** Sistem, operasyonel veriler (sevkiyat, teslimat), finansal veriler (faturalar, fiyat listeleri) ve operasyonel kanıtlar (hasar fotoğrafları, teslimat imzaları) için düzenli ve otomatik yedekleme mekanizmasına sahip olmalıdır. Bu mekanizma, donanım arızası veya veri kaybı durumunda hızlı kurtarma (Disaster Recovery) sağlayabilmelidir. *(Kural: `yedekleme_kurtarma`)*
