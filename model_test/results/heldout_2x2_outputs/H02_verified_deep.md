# H02 — VERIFIED_DEEP (halı yıkama ve kuru temizleme fabrikası) | 69.49s

- SHA-256: `ff7cee75fdff` | Story: 13 | Gizli: 7 | Bir Sistem Olarak: 0 | Kalan Totoloji: 0 | Eski Kural Temiz: True
- Doğrulanan Kanıt: 13/13 | Kapsama: 3 → 1 (+3 story) | Tetikleyiciler: kvkk_hassas_veri, rbac_yetkilendirme, denetim_kaydi_audit, eszamanlilik_cakisma, cevrimdisi_senkronizasyon, yasal_saklama_arsiv, yedekleme_kurtarma

## User Story Listesi

### US-1
Bir çağrı merkezi personeli olarak, müşteri siparişlerini doğru bir şekilde kaydetmek için müşteri verilerini ve sipariş detaylarını sisteme kaydetmek istiyorum.
Kabul Kriterleri:
- Sipariş açılırken müşteri adı, telefon ve açık adresi girilir.
- Sipariş, bölgeye göre ilgili servis şoförüne atanır.
> **Kanıt (Doğrulandı — Tur 6):** "Telefoncu siparişi açıp bölgeye göre şoföre atıyo."

### US-2
Bir servis şoförü olarak, teslim alım sürecini dijitalleştirmek için halılara suya dayanıklı barkod etiketi yapıştırıp hasar fotoğraflarını çekmek istiyorum.
Kabul Kriterleri:
- Barkod etiketi yapıştırıldıktan sonra telefonla okutma işlemi gerçekleştirilir.
- Yırtık veya leke varsa, teslim alım öncesi fotoğraf çekilir.
> **Kanıt (Doğrulandı — Tur 6):** "Şoför kapıya gidip halıları alırken suya dayanıklı barkod etiketi yapıştırıyo, telefonla okutup kaydediyo."

### US-3
Bir yıkama ekibi olarak, halıların işlenmesini gerçekleştirmek için halıların metrekare ölçümünü yapmak ve yıkama işlemini tamamlamak istiyorum.
Kabul Kriterleri:
- Halının cinsi (makine, yün, ipek) ve metrekare bilgisi sisteme işlenir.
- Yıkama işlemi tamamlandıktan sonra halı hazır olarak işaretlenir.
> **Kanıt (Doğrulandı — Tur 6):** "Fabrikada metrekare ölçülüp yıkaniyo."

### US-4
Bir kalite kontrol ekibi olarak, yıkama kalitesini onaylamak için yıkama sonrası halinin kalite kontrol onayını vermek istiyorum.
Kabul Kriterleri:
- Kalite kontrol ekibi, halinin yıkama sonrası onayını sisteme girer.
- Onaylanan halı, teslimat için hazır durumuna alınır.
> **Kanıt (Doğrulandı — Tur 6):** "Kuruyunca kaliteci onaylıyo."

### US-5
Bir servis şoförü olarak, teslimat ve tahsilat işlemlerini yapmak için teslimat sonrası tahsilatı almak ve Bluetooth yazıcıdan fiş basmak istiyorum.
Kabul Kriterleri:
- Teslimat sırasında tahsilat işlemi gerçekleştirilir.
- Tahsilat sonrası Bluetooth taşınabilir fiş yazıcısından fiş basılır.
> **Kanıt (Doğrulandı — Tur 6, Tur 16):** "Sonra tekrar şoför teslim edip parasını alıyo."

### US-6
Bir servis şoförü olarak, müşteri bilgilendirmesi yapmak için halı teslimata çıkarken müşteriye otomatik SMS göndermek istiyorum.
Kabul Kriterleri:
- Halı teslimata çıkmadan önce müşteriye otomatik SMS gönderilir.
- SMS içeriğinde teslimat bilgileri yer alır.
> **Kanıt (Doğrulandı — Tur 12):** "Halılar hazır olunca ve teslimata çıkınca müşteriye otomatik SMS gitsin."

### US-7
Bir patron olarak, fiyatlandırma ve iskontoyu yönetmek için fiyat listesini ve iskontoları değiştirmek istiyorum.
Kabul Kriterleri:
- Fiyat listesi ve iskontolar yalnızca patron yetkisiyle güncellenebilir.
- Halı cinsine göre metrekare fiyat listesi tanımlanır.
> **Kanıt (Doğrulandı — Tur 16):** "Fiyat listesini ve iskontoyu sadece patron değiştirebilsin."

### US-8
Bir servis şoförü olarak, internet kesintilerinde kayıt tutmak için internet çekmeyen yerlerde çevrimdışı kayıt tutmak ve bağlantı geldiğinde senkronize etmek istiyorum.
Kabul Kriterleri:
- Mobil uygulama, internet bağlantısı kesildiğinde yerel kuyrukta kayıt tutar.
- Bağlantı geldiğinde kayıtlar çakışmasız senkronize edilir.
> **Kanıt (Doğrulandı — Tur 14):** "Şoförler bodrum katta apartman girişinde internet çekmeyince kayıt giremiyo, internet yokken de çalışsın sonra atsın merkeze."

### US-9
Bir servis şoförü olarak, iş akışını optimize etmek için sadece kendi rotasındaki müşterileri görüntülemek istiyorum.
Kabul Kriterleri:
- Sistem, şoförün atanmış rotasına göre müşteri listesini filtreler.
- Şoför, kendi rotası dışındaki müşterileri göremez.
> **Kanıt (Doğrulandı — Tur 16):** "Şoförler sadece kendi rotalarındaki müşterileri görsün."

### US-10
Bir servis şoförü olarak, teslimat sonrası finansal süreci tamamlamak için teslimat sonrası tahsilatı almak ve faturaları Mikro muhasebeye aktarmak istiyorum.
Kabul Kriterleri:
- Teslimat ve tahsilat sonrası fatura bilgileri Mikro muhasebe sistemine aktarılır.
- Sipariş tutarı, halı cinsine göre metrekare fiyat listesi üzerinden hesaplanır.
> **Kanıt (Doğrulandı — Tur 12):** "Aylık faturalar da Mikro muhasebe programına aktarılsın."

### US-11
Bir servis şoförü olarak, 10 metrekare altındaki siparişleri kabul etmek için sipariş metrekare fiyatlandırmasını 10 metrekare üzerinden hesaplamak istiyorum.
Kabul Kriterleri:
- 10 metrekare altındaki siparişler kabul edilir
- 10 metrekare üzerinden ücretlendirilir
> **Kanıt (Doğrulandı — Tur 14):** "Dur bi dakka ya az önce 12 metrekare altı almıyoz dedim de ortakla yeni karar aldık: 10 metrekare altı da alalım ama 10 metrekare üzerinden ücret kesilsin."

### US-12
Bir servis şoförü olarak, görev alanındaki müşteri listesini yönetmek için atanmış rota verilerine göre müşteri listesini filtrelemek istiyorum.
Kabul Kriterleri:
- Şoförler sadece kendi rotalarındaki müşterileri görebilir
> **Kanıt (Doğrulandı — Tur 16):** "Şoförler sadece kendi rotalarındaki müşterileri görsün, fiyat listesini ve iskontoyu sadece patron değiştirebilsin."

### US-13
Bir servis şoförü olarak, internet bağlantısı olmasa bile sipariş kaydı yapmak için çevrimdışı veri kaydı yapıp bağlantı geldiğinde senkronize etmek istiyorum.
Kabul Kriterleri:
- Şoförler bodrum katta apartman girişinde internet çekmeyince kayıt giremiyo
> **Kanıt (Doğrulandı — Tur 14):** "Şoförler bodrum katta apartman girişinde internet çekmeyince kayıt giremiyo, internet yokken de çalışsın sonra atsın merkeze."

## Gizli Gereksinimler
- **Kişisel Veri Güvenliği ve KVKK Uyumu:** Müşteri adı, telefon, açık adres ve hasar/leke fotoğrafları gibi kişisel ve özel nitelikli veriler KVKK gereği şifreli saklanmalı ve erişim denetimi sağlanmalıdır. *(Kural: `kvkk_hassas_veri`)*
- **Rol Bazlı Erişim Kontrolü (RBAC):** Sistemdeki kullanıcı rolleri (Şoför, Patron, Çağrı Merkezi) arasında veri erişim ve işlem yetkileri kesin olarak ayrıştırılmalıdır. *(Kural: `rbac_yetkilendirme`)*
- **Denetim Kaydı (Audit Log) Takibi:** Fiyat listesi, iskontolar, halı cinsine göre metrekare fiyatları ve hasar/leke fotoğrafları gibi kritik veriler kim tarafından, ne zaman ve hangi değerden hangi değere değiştirildiğine dair değiştirilemez loglanmalıdır. *(Kural: `denetim_kaydi_audit`)*
- **Çevrimdışı Çalışma ve Veri Senkronizasyonu:** Servis şoförlerinin bodrum veya apartman girişleri gibi internetin kesildiği alanlarda kayıt girebilmesi için mobil uygulama yerel veri kuyruğu tutmalı ve bağlantı geldiğinde çakışmasız senkronizasyon yapmalıdır. *(Kural: `cevrimdisi_senkronizasyon`)*
- **Eşzamanlılık ve Yüksek Performans:** Bayram öncesi günde 300 sipariş gibi yoğunluklarda, birden fazla kullanıcının aynı kaynak (halı, araç, müşteri) üzerinde işlem yaparken veri çakışması yaşanmaması için veritabanı kilitleme mekanizmaları kullanılmalıdır. *(Kural: `eszamanlilik_cakisma`)*
- **Yasal Belge Saklama ve Muhasebe Entegrasyonu:** Teslimat sonrası oluşturulan faturalar ve muhasebe kayıtları, mevzuat gereği yasal süre boyunca silinemez biçimde Mikro Muhasebe sistemi üzerinden arşivlenmelidir. *(Kural: `yasal_saklama_arsiv`)*
- **Veri Bütünlüğü ve Felaket Kurtarma Gereksinimi:** Sistem, müşteri bilgileri, sipariş kayıtları, fatura verileri ve halı hasar/leke fotoğrafları dahil tüm kritik operasyonel ve müşteri verilerini düzenli ve otomatik olarak yedeklemeli ve bir felaket durumunda hızlı kurtarma (Disaster Recovery) yeteneğine sahip olmalıdır. *(Kural: `yedekleme_kurtarma`)*
