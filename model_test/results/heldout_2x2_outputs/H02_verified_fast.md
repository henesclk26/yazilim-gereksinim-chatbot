# H02 — VERIFIED_FAST (halı yıkama ve kuru temizleme fabrikası) | 50.67s

- SHA-256: `ff7cee75fdff` | Story: 13 | Gizli: 7 | Bir Sistem Olarak: 0 | Kalan Totoloji: 0 | Eski Kural Temiz: True
- Doğrulanan Kanıt: 13/13 | Kapsama: 3 → 0 (+3 story) | Tetikleyiciler: kvkk_hassas_veri, rbac_yetkilendirme, denetim_kaydi_audit, eszamanlilik_cakisma, cevrimdisi_senkronizasyon, yasal_saklama_arsiv, yedekleme_kurtarma

## User Story Listesi

### US-1
Bir çağrı merkezi personeli olarak, müşteri taleplerini sisteme işlemek için sipariş açıp bölgeye göre servis şoförüne atamak istiyorum.
Kabul Kriterleri:
- Sipariş açıldığında ilgili servis şoförüne atanır.
- Sipariş, müşteri adı, telefon ve açık adres bilgilerini içerir.
> **Kanıt (Doğrulandı — Tur 6):** "Telefoncu siparişi açıp bölgeye göre şoföre atıyo."

### US-2
Bir servis şoförü olarak, teslim alım sürecini dijitalleştirmek için halıya suya dayanıklı barkod etiketi yapıştırıp okutmak istiyorum.
Kabul Kriterleri:
- Barkod etiketi yapıştırıldıktan sonra telefonla okutulur.
- Teslim alım sırasında yırtık veya leke fotoğrafları çekilir.
> **Kanıt (Doğrulandı — Tur 6):** "Şoför kapıya gidip halıları alırken suya dayanıklı barkod etiketi yapıştırıyo, telefonla okutup kaydediyo."

### US-3
Bir yıkama ekibi olarak, halıların işlenmesini gerçekleştirmek için halıların metrekare ölçümünü yapıp yıkama işlemini tamamlamak istiyorum.
Kabul Kriterleri:
- Halı cinsi (makine/yün/ipek) ve metrekare bilgisi sisteme girilir.
- Yıkama işlemi tamamlandıktan sonra kalite kontrol onayı beklenir.
> **Kanıt (Doğrulandı — Tur 6):** "Fabrikada metrekare ölçülüp yıkaniyo."

### US-4
Bir kalite kontrol ekibi olarak, iş kalitesini güvence altına almak için yıkama sonrası halıların kalitesini kontrol edip onaylamak istiyorum.
Kabul Kriterleri:
- Kalite kontrol ekibi, halının işlenmiş halini onaylar.
- Onay sonrası halı teslimat sürecine geçer.
> **Kanıt (Doğrulandı — Tur 6):** "Kuruyunca kaliteci onaylıyo."

### US-5
Bir servis şoförü olarak, teslimat ve tahsilat işlemlerini yürütmek için teslimat yapıp tahsilat almak ve fiş basmak istiyorum.
Kabul Kriterleri:
- Teslimat sırasında Bluetooth taşınabilir fiş yazıcısı kullanılır.
- Tahsilat işlemi tamamlandığında ilgili kayıt güncellenir.
> **Kanıt (Doğrulandı — Tur 6, Tur 16):** "Şoför teslimat edip parasını alıyo."

### US-6
Bir servis şoförü olarak, teslimat sonrası müşteri bilgilendirmesi yapmak için halılar hazır olduğunda müşteriye otomatik SMS göndermek istiyorum.
Kabul Kriterleri:
- Teslimata çıkış anında SMS servisi tetiklenir.
- SMS içeriği, siparişin durumunu belirtir.
> **Kanıt (Doğrulandı — Tur 12):** "Halılar hazır olunca ve teslimata çıkınca müşteriye otomatik SMS gitsin."

### US-7
Bir patron olarak, finansal süreçleri yönetmek için faturaları Mikro muhasebe programına aktarmak istiyorum.
Kabul Kriterleri:
- Tüm işlemler Mikro muhasebe entegrasyonu ile aktarılır.
- Aktarım, faturaların tamamlanmasından sonra gerçekleşir.
> **Kanıt (Doğrulandı — Tur 12):** "Aylık faturalar da Mikro muhasebe programına aktarılsın."

### US-8
Bir çağrı merkezi personeli olarak, sipariş ücretlendirmesini doğru yapmak için 10 metrekare altındaki siparişleri 10 metrekare üzerinden ücretlendirmek istiyorum.
Kabul Kriterleri:
- Sipariş metrekare değeri 10 metrekare altındaysa, ücretlendirme 10 metrekare üzerinden yapılır.
- Sipariş metrekare değeri 10 metrekare veya üzerindeyse, gerçek metrekare üzerinden ücretlendirilir.
> **Kanıt (Doğrulandı — Tur 14):** "10 metrekare altı da alalım ama 10 metrekare üzerinden ücret kesilsin."

### US-9
Bir servis şoförü olarak, teslimat kapsamını yönetmek için yalnızca kendi rotasındaki müşterileri görüntülemek istiyorum.
Kabul Kriterleri:
- Servis şoförü, sisteme giriş yaptığında sadece atanmış rotasındaki müşterileri görür.
- Rota ataması, çağrı merkezi personeli tarafından yapılır.
> **Kanıt (Doğrulandı — Tur 16):** "Şoförler sadece kendi rotalarındaki müşterileri görsün."

### US-10
Bir patron olarak, fiyatlandırma ve indirim politikalarını belirlemek için fiyat listesi ve iskontoları değiştirmek istiyorum.
Kabul Kriterleri:
- Fiyat listesi ve iskontolar, yalnızca patron yetkisiyle güncellenebilir.
- Değişiklikler, denetim kaydına işlenmelidir.
> **Kanıt (Doğrulandı — Tur 16):** "Fiyat listesini ve iskontoyu sadece patron değiştirebilsin."

### US-11
Bir servis şoförü olarak, servis operasyonlarının verimli yönetilmesi için atanmış rota bazlı müşteri listesini sunmak istiyorum.
Kabul Kriterleri:
- Sistem, 4 servis aracının rotalarını doğru şekilde ayırmalıdır.
- Şoförler, yalnızca kendilerine atanan müşteri listesini görmelidir.
> **Kanıt (Doğrulandı — Tur 16):** "Şoförler sadece kendi rotalarındaki müşterileri görsün"

### US-12
Bir servis şoförü olarak, internet bağlantısı kesildiğinde veri kaybetmemek için internet çekmeyen yerlerde çevrimdışı veri girişi yapıp bağlantı geldiğinde senkronize etmek istiyorum.
Kabul Kriterleri:
- Mobil uygulama, internet bağlantısı olmasa dahi veri girişi yapabilmelidir.
- Veri senkronizasyonu, bağlantı geri geldiğinde otomatik olarak gerçekleşmelidir.
> **Kanıt (Doğrulandı — Tur 14):** "Şoförler bodrum katta apartman girişinde internet çekmeyince kayıt giremiyo, internet yokken de çalışsın sonra atsın merkeze."

### US-13
Bir servis şoförü olarak, yoğun dönemlerde sistemin aksamamasını sağlamak için bayram öncesi günde 300 siparişlik yoğunlukta kesintisiz çalışmak istiyorum.
Kabul Kriterleri:
- Sistem, bayram öncesi günde 300 sipariş yükünü kesintisiz bir şekilde yönetebilmelidir.
- Sistem, yüksek işlem hacmi altında performansını korumalıdır.
> **Kanıt (Doğrulandı — Tur 16):** "Bayram öncesi günde 300 sipariş geliyo, sistem çökmesin."

## Gizli Gereksinimler
- **KVKK ve Kişisel Veri Güvenliği:** Müşteri adı, telefon, açık adres ve hasar/leke fotoğrafları gibi kişisel veriler KVKK uyumlu şifreleme ve sıkı erişim denetimi ile korunmalıdır. *(Kural: `kvkk_hassas_veri`)*
- **Rol Bazlı Yetkilendirme (RBAC):** Sistemdeki tüm roller (Çağrı Merkezi Personeli, Servis Şoförü, Yıkama Ekibi, Kalite Kontrol Ekibi, Patron) için veri ve fonksiyon erişim sınırları kesin olarak ayrıştırılmalıdır. *(Kural: `rbac_yetkilendirme`)*
- **Denetim Kaydı (Audit Log):** Fiyat listesi, iskontolar, sipariş onayı, hasar kaydı ve teslimat/tahsilat gibi kritik işlemler kim tarafından, ne zaman ve hangi değerlerle değiştirildiğine dair değiştirilemez loglanmalıdır. *(Kural: `denetim_kaydi_audit`)*
- **Çevrimdışı Çalışma (Offline) ve Veri Senkronizasyonu:** Servis şoförlerinin bodrum katı gibi internet erişimi olmayan bölgelerde kayıt girebilmesi ve bağlantı geldiğinde bu verilerin çakışmasız senkronize edilmesi gerekmektedir. *(Kural: `cevrimdisi_senkronizasyon`)*
- **Eşzamanlılık ve Çakışma Kontrolü:** Bayram öncesi günde 300 sipariş gibi yoğunluklarda, birden fazla kullanıcının aynı sipariş veya kaynak üzerinde eşzamanlı işlem yapması durumunda veri çakışmalarının engellenmesi sağlanmalıdır. *(Kural: `eszamanlilik_cakisma`)*
- **Yasal Belge Saklama ve Arşivleme:** Servis şoförleri tarafından basılan fişler ve sistem üzerinden oluşturulan faturalar, mevzuat gereği yasal süre boyunca silinemez biçimde arşivlenmelidir. *(Kural: `yasal_saklama_arsiv`)*
- **Veri Bütünlüğü ve Felaket Kurtarma:** Sistem, müşteri bilgileri, sipariş kayıtları, fatura verileri ve halı hasar/leke fotoğrafları dahil tüm kritik verileri düzenli ve otomatik olarak yedeklemeli ve olası donanım arızaları veya veri kayıpları durumunda hızlı bir felaket kurtarma (Disaster Recovery) mekanizması sunmalıdır. *(Kural: `yedekleme_kurtarma`)*
