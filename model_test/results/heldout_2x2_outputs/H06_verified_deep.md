# H06 — VERIFIED_DEEP (dijital baskı ve matbaa atölyesi) | 67.97s

- SHA-256: `a82ef1da8b23` | Story: 9 | Gizli: 7 | Bir Sistem Olarak: 0 | Kalan Totoloji: 0 | Eski Kural Temiz: True
- Doğrulanan Kanıt: 9/9 | Kapsama: 0 → 0 (+0 story) | Tetikleyiciler: kvkk_hassas_veri, rbac_yetkilendirme, denetim_kaydi_audit, eszamanlilik_cakisma, yasal_saklama_arsiv, yedekleme_kurtarma, surumleme_donem_devri

## User Story Listesi

### US-1
Bir müşteri temsilcisi olarak, sipariş süreçlerini başlatmak için sipariş bilgilerini sisteme girmek ve grafikere atamak istiyorum.
Kabul Kriterleri:
- Müşteri/firma adı, vergi numarası ve yetkili telefonu kaydedilir.
- İş türü, ebat, kâğıt gramajı, adet, tek/çift yön ve laminasyon bilgileri girilir.
> **Kanıt (Doğrulandı — Tur 2, Tur 4, Tur 6):** "Temsilci siparişi açıp grafikere atıyo."

### US-2
Bir grafiker olarak, tasarım dosyalarını sisteme yüklemek için baskıya hazır PDF tasarımını sisteme yükleyip müşteriye onay linki göndermek istiyorum.
Kabul Kriterleri:
- Yüklenen tasarım dosyası sürümleri kaydedilir.
- PDF dosyaları 200-300 MB boyutuna kadar sistem performansını etkilemeden açılabilmelidir.
> **Kanıt (Doğrulandı — Tur 6):** "Grafiker baskıya hazır PDF'i sisteme yüklüyo, müşteriye onay linki gidiyo."

### US-3
Bir müşteri olarak, tasarım üzerinde karar vermek için link üzerinden tasarım dosyasını inceleyip onaylamak veya revize notu düşmek istiyorum.
Kabul Kriterleri:
- Müşteri, tasarım dosyasını onaylayarak iş akışını ilerletebilir.
- Revize notları tasarım dosyası sürümleriyle ilişkilendirilerek kaydedilir.
> **Kanıt (Doğrulandı — Tur 6):** "Müşteri linkten bakıp 'onaylıyorum' ya da 'revize istiyorum' diye not düşüyo."

### US-4
Bir baskı operatörü olarak, üretim sürecini başlatmak için müşteri dijital baskı onayı geldikten sonra işi baskı makinesine almak istiyorum.
Kabul Kriterleri:
- Baskı operatörü, müşterinin fiyat ve vade bilgilerini görmeden sadece teknik iş emrini görebilir.
- Onaylanmış tasarım dosyaları en az 2 yıl boyunca kayıpsız saklanmalıdır.
> **Kanıt (Doğrulandı — Tur 10):** "Müşteri dijital baskı onayı vermeden operatör kesinlikle işi baskıya alamaz."

### US-5
Bir kesim/mücellit ustası olarak, üretim sürecini tamamlamak için baskıdan çıkan işi kesmek ve mücellit etmek istiyorum.
Kabul Kriterleri:
- Kesim/mücellit ustası, müşterinin fiyat ve vade bilgilerini görmeden sadece teknik iş emrini görebilir.
- İş, basım, kesim ve teslimat adımlarını sırasıyla takip eder.
> **Kanıt (Doğrulandı — Tur 6):** "Onay gelince iş baskı makinesinin sırasına düşüyo, basılınca kesime gidiyo, bitince kargo ya da elden teslim ediliyo."

### US-6
Bir patron olarak, stok yönetimini izlemek için kâğıt ve toner stoğu kritik eşiğin altına düştüğünde uyarı almak istiyorum.
Kabul Kriterleri:
- Stok seviyeleri sürekli izlenir ve kritik eşik altında uyarı tetiklenir.
- Stok seviyeleri, teslim tarihi ve fiyat bilgileriyle ilişkilendirilir.
> **Kanıt (Doğrulandı — Tur 10):** "kâğıt ve toner stoğu belirlenen eşiğin altına düşerse patrona uyarı versin."

### US-7
Bir müşteri olarak, sipariş takibini yapmak için kargo çıkışında Yurtiçi Kargo takip numarasını otomatik SMS ile almak istiyorum.
Kabul Kriterleri:
- Kargo çıkışında Yurtiçi Kargo takip numarası müşteriye otomatik SMS ile gönderilir.
- Teslim tarihi ve kargo bilgileri sipariş verileri arasında tutulur.
> **Kanıt (Doğrulandı — Tur 12):** "Kargo çıkınca Yurtiçi Kargo takip numarası müşteriye otomatik SMS ile gitsin."

### US-8
Bir muhasebeci olarak, finansal işlemleri yönetmek için e-Fatura ve e-Arşiv kesimi yaparak Dia muhasebe yazılımına aktarmak istiyorum.
Kabul Kriterleri:
- e-Fatura ve e-Arşiv kesimi, Dia muhasebe yazılımına entegre edilmiştir.
- Bireysel müşteriler için ödeme peşin alınır; 10.000 TL üstü kurumsal siparişlerde 30 gün vade tanımlanabilir.
> **Kanıt (Doğrulandı — Tur 12):** "Faturaları e-Fatura ve e-Arşiv kesiyoz, muhasebede Dia yazılımı var oraya aktarılsın."

### US-9
Bir müşteri olarak, acil işlerde fiyatlandırma yapmak için aynı gün acil teslim işler için %40 fiyat farkı talep etmek istiyorum.
Kabul Kriterleri:
- Aynı gün acil teslim işlerde %40 fiyat farkı uygulanır.
- Fiyatlandırma, iş türü, ebat ve adet gibi veriler üzerinden hesaplanır.
> **Kanıt (Doğrulandı — Tur 10, Tur 14):** "aynı gün acil teslimde yüzde 40 fark alalım."

## Gizli Gereksinimler
- **Kişisel Veri Güvenliği ve KVKK Uyumu:** Müşteri/firma adı, vergi numarası ve yetkili telefonu gibi kişisel veriler KVKK gereği şifreli saklanmalı ve yetkilendirme kurallarına uygun erişim denetiminden geçmelidir. *(Kural: `kvkk_hassas_veri`)*
- **Rol Bazlı Erişim Kontrolü (RBAC):** Sistemdeki tüm roller (Grafiker, Operatör, Kesim Ustası, Muhasebeci) için ekran ve veri erişim sınırları kesin olarak ayrıştırılmalıdır. Operatörler ve kesim ustası, fiyat ve vade bilgilerini görmemelidir. *(Kural: `rbac_yetkilendirme`)*
- **Denetim Kaydı (Audit Log) Takibi:** Tasarım dosyası onayları, revize notları, fiyat değişiklikleri ve teslimat işlemleri kim tarafından, ne zaman ve hangi değerler üzerinden yapıldığı loglanmalıdır. *(Kural: `denetim_kaydi_audit`)*
- **Stok ve Kaynak Çakışma Kontrolü:** Kâğıt ve toner gibi kritik stoklar üzerinde birden fazla işlem yapılırken çifte rezervasyon veya veri çakışması engellenmeli; stok kritik eşiğin altına düştüğünde anlık uyarı tetiklenmelidir. *(Kural: `eszamanlilik_cakisma`)*
- **Yasal Belge Saklama ve Arşivleme:** e-Fatura, e-Arşiv ve onaylanmış tasarım dosyaları, mevzuatın gerektirdiği yasal süre boyunca silinemez biçimde arşivlenmelidir. *(Kural: `yasal_saklama_arsiv`)*
- **Düzenli Yedekleme ve Felaket Kurtarma:** Finansal veriler (fatura, fiyat, vade) ve operasyonel veriler (sipariş, stok, tasarım dosyaları) donanım arızasına karşı düzenli ve otomatik olarak yedeklenmelidir. *(Kural: `yedekleme_kurtarma`)*
- **Tasarım ve Fiyat Sürüm Yönetimi:** Tasarım dosyaları (PDF sürümleri) ve fiyat listeleri, revizyonlar ve dönem geçişlerinde geçmiş kayıtları bozmadan sürümlenmeli ve korunmalıdır. *(Kural: `surumleme_donem_devri`)*
