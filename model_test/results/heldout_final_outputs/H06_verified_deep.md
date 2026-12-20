# H06 — VERIFIED_DEEP (dijital baskı ve matbaa atölyesi) | 139.71s

- Git: `ae36e95` | SHA-256: `83e39cc23eb6` | Story: 13 | Gizli: 7 | Bir Sistem Olarak: 0 | Kalan Totoloji: 1 | Eski Kural Temiz: True
- Doğrulanan Kanıt: 13/13 | Teyit Gerekli: 0 | Aktör Düzeltme (B5): 0 | Anlamsal Uyarı (B7): 0
- Kapsama: 5 → 0 (+5 story) | Tetikleyiciler: kvkk_hassas_veri, rbac_yetkilendirme, denetim_kaydi_audit, eszamanlilik_cakisma, yasal_saklama_arsiv, yedekleme_kurtarma, surumleme_donem_devri

## User Story Listesi

### US-1
Bir müşteri olarak, tasarımını onaylayarak baskı sürecini başlatmak için onay linki üzerinden tasarım dosyasını inceleyip onaylamak veya revize notu düşmek istiyorum.
Kabul Kriterleri:
- Müşteri, onay linki üzerinden tasarım dosyasını inceleyebilir.
- Müşteri, tasarım üzerinde onay verebilir veya revize notu düşebilir.
> **Kanıt (Doğrulandı — Tur 4):** "Müşteriler de dışarıdan linkle girip tasarımına onay verebilsin."

### US-2
Bir müşteri temsilcisi olarak, sipariş sürecini başlatmak için müşteriden gelen sipariş bilgilerini sisteme girip grafiker'e atamak istiyorum.
Kabul Kriterleri:
- Sipariş açılırken müşteri/firma adı, vergi numarası ve yetkili telefonu girilir.
- Sipariş, ilgili grafiker'e atama ile iletilir.
> **Kanıt (Doğrulandı — Tur 2, Tur 4, Tur 6):** "Temsilci siparişi açıp grafikere atıyo."

### US-3
Bir grafiker olarak, baskıya hazır tasarım dosyasını hazırlamak için sipariş için gerekli tasarım PDF dosyasını sisteme yüklemek istiyorum.
Kabul Kriterleri:
- Tasarım PDF dosyası, sipariş detaylarına uygun olarak sisteme yüklenir.
- Yüklenen tasarım dosyası, müşteri onay sürecine sunulur.
> **Kanıt (Doğrulandı — Tur 6):** "Grafiker baskıya hazır PDF'i sisteme yüklüyo."

### US-4
Bir baskı operatörü olarak, baskı işlemini gerçekleştirmek için müşteri dijital baskı onayı aldıktan sonra işi baskı makinesine almak istiyorum.
Kabul Kriterleri:
- Baskı operatörü, müşteri onayı olmadan işi baskıya alamaz.
- İş, onay alındıktan sonra baskı makinesinin sırasına düşer.
> **Kanıt (Doğrulandı — Tur 10):** "Müşteri dijital baskı onayı vermeden operatör kesinlikle işi baskıya alamaz."

### US-5
Bir kesim/mücellit ustası olarak, baskı sonrası son işlemleri tamamlamak için baskı tamamlandıktan sonra işi kesim ve mücellit işlemlerine almak istiyorum.
Kabul Kriterleri:
- Baskı tamamlanan iş, kesim/mücellit ustasına aktarılır.
- İş, kesim ve mücellit işlemlerinden sonra teslimata hazır hale getirilir.
> **Kanıt (Doğrulandı — Tur 6):** "Basılınca kesime gidiyo, bitince kargo ya da elden teslim ediliyo."

### US-6
Bir muhasebeci olarak, finansal kayıtları tutmak için siparişler için e-Fatura ve e-Arşiv kesip Dia muhasebe yazılımına aktarmak istiyorum.
Kabul Kriterleri:
- e-Fatura ve e-Arşiv kesimi gerçekleştirilir.
- Finansal veriler Dia muhasebe yazılımına aktarılır.
> **Kanıt (Doğrulandı — Tur 12):** "Faturaları e-Fatura ve e-Arşiv kesiyoz, muhasebede Dia yazılımı var oraya aktarılsın."

### US-7
Bir patron olarak, stok yönetimini izlemek için kâğıt ve toner stok seviyeleri kritik eşiğin altına düştüğünde uyarı almak istiyorum.
Kabul Kriterleri:
- Kâğıt stoğu kritik eşiğin altına düştüğünde uyarı tetiklenir.
- Toner stoğu kritik eşiğin altına düştüğünde uyarı tetiklenir.
> **Kanıt (Doğrulandı — Tur 10):** "Bi de kâğıt ve toner stoğu belirlenen eşiğin altına düşerse patrona uyarı versin."

### US-8
Bir müşteri temsilcisi olarak, siparişin sevkiyatını takip etmek için kargo çıkışında müşteriye otomatik takip numarası SMS'i göndermek istiyorum.
Kabul Kriterleri:
- Kargo çıkışında Yurtiçi Kargo takip numarası oluşturulur.
- Takip numarası, müşteriye otomatik SMS ile iletilir.
> **Kanıt (Doğrulandı — Tur 12):** "Kargo çıkınca Yurtiçi Kargo takip numarası müşteriye otomatik SMS ile gitsin."

### US-9
Bir müşteri olarak, acil taleplere öncelik vererek ek gelir elde etmek için acil teslimat taleplerinde otomatik fiyat artışı belirlemek istiyorum.
Kabul Kriterleri:
- Aynı gün acil teslim işlerde %40 fiyat farkı uygulanmalı.
> **Kanıt (Doğrulandı — Tur 10, Tur 14):** "Acil aynı gün teslim işlerde yüzde 40 fark alalım."

### US-10
Bir müşteri olarak, kurumsal müşterilerin nakit akışını iyilemek için 10.000 TL ve üzeri kurumsal siparişlere 30 gün vade uygulamak istiyorum.
Kabul Kriterleri:
- 10.000 TL üstü kurumsal siparişlerde 30 gün vade tanımlanabilmeli.
> **Kanıt (Doğrulandı — Tur 14):** "Bireysel müşterilerden ödeme peşin alınır ama 10 bin TL üstü kurumsal siparişlerde 30 gün vade tanımlanabilsin."

### US-11
Bir müşteri olarak, tasarım geçmişini korumak için onaylanan tasarım dosyalarını iki yıl boyunca arşivlemek istiyorum.
Kabul Kriterleri:
- Onaylanan tasarım dosyaları tekrar baskı için en az 2 yıl saklanmalı.
> **Kanıt (Doğrulandı — Tur 16):** "Onaylanan eski tasarım dosyaları tekrar baskı için en az 2 yıl saklansın."

### US-12
Bir müşteri olarak, büyük PDF dosyalarını sorunsuz yüklemek için 200-300 MB boyutundaki büyük katalog PDF dosyalarını sistemde sorunsuz yüklemek istiyorum.
Kabul Kriterleri:
- 200-300 MB boyutundaki büyük katalog PDF dosyaları sistemde donma yapmadan yüklenmeli ve açılabilmeli.
> **Kanıt (Doğrulandı — Tur 16):** "Büyük katalog PDF'leri 200-300 MB oluyo açarken sistem donmasın."

### US-13
Bir müşteri temsilcisi olarak, sipariş detaylarını kaydetmek için sipariş girişi yaparken iş türü, ebat, kâğıt gramajı, adet, tek/çift yön ve laminasyon bilgilerini girmek istiyorum.
Kabul Kriterleri:
- Sistem, kartvizit, broşür, katalog gibi tüm iş türlerini kabul etmelidir.
- Sistem, kâğıt gramajı ve laminasyon gibi tüm teknik detayları kaydetmelidir.
> **Kanıt (Doğrulandı — Tur 8):** "işin türü (kartvizit, broşür, katalog), ebat, kâğıt gramajı, adet, tek/çift yön, laminasyon bilgisi"

## Gizli Gereksinimler
- **KVKK ve Kişisel Veri Güvenliği:** Müşteri/firma adı, vergi numarası ve yetkili telefonu gibi kişisel veriler KVKK uyarınca şifreli saklanmalı ve yetkisiz erişimden korunmalıdır. *(Kural: `kvkk_hassas_veri`)*
- **Rol Bazlı Yetkilendirme (RBAC):** Baskı operatörleri ve kesim ustası, müşteri fiyat ve vade bilgilerini görmemeli; yalnızca teknik iş emrini görmelidir. *(Kural: `rbac_yetkilendirme`)*
- **Denetim Kaydı (Audit Log):** Tasarım dosyası sürümleri, müşteri onayları ve revize notları kim tarafından ne zaman yapıldığı bilgisiyle kayıt altına alınmalıdır. *(Kural: `denetim_kaydi_audit`)*
- **Eşzamanlılık ve Çakışma Kontrolü:** Kâğıt ve toner stok seviyeleri güncellenirken eşzamanlı işlemler veri çakışmasını önleyecek şekilde yönetilmelidir. *(Kural: `eszamanlilik_cakisma`)*
- **Yasal Belge Saklama ve Arşivleme:** e-Fatura ve e-Arşiv kayıtları, yasal mevzuata uygun olarak belirlenen süre boyunca silinemez biçimde saklanmalıdır. *(Kural: `yasal_saklama_arsiv`)*
- **Sürümleme, Dönem Devri ve Geçmiş Koruması:** Onaylanan tasarım dosyaları, gelecekteki baskılar için en az 2 yıl boyunca kayıpsız ve sürüm bilgisiyle saklanmalıdır. *(Kural: `surumleme_donem_devri`)*
- **Kritik İş Verilerinin Yedeklenmesi:** Müşteri/firma adı, vergi numarası, işin türü, ebat, kâğıt gramajı, adet, tek/çift yön, laminasyon bilgisi, yüklenen tasarım dosya sürümleri, teslim tarihi ve fiyat gibi sipariş ve iş verileri donanım arızası veya veri kaybına karşı düzenli ve otomatik olarak yedeklenmelidir. *(Kural: `yedekleme_kurtarma`)*
