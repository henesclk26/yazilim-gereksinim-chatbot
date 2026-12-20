# H06 — VERIFIED_FAST (dijital baskı ve matbaa atölyesi) | 68.16s

- Git: `ae36e95` | SHA-256: `83e39cc23eb6` | Story: 13 | Gizli: 7 | Bir Sistem Olarak: 0 | Kalan Totoloji: 0 | Eski Kural Temiz: True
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
- Tasarım PDF dosyası, sipariş bilgileriyle ilişkilendirilerek sisteme yüklenir.
- Yüklenen tasarım dosyası, müşteri onay/revize kayıtları ile takip edilir.
> **Kanıt (Doğrulandı — Tur 6):** "Grafiker baskıya hazır PDF'i sisteme yüklüyo."

### US-4
Bir baskı operatörü olarak, üretim sürecini başlatmak için müşteri dijital onayı kontrol ederek işi baskı makinesine yönlendirmek istiyorum.
Kabul Kriterleri:
- Baskı operatörü, müşteri onayı olmadan işi baskıya alamaz.
- Baskı operatörü, sadece teknik iş emrini görebilir, fiyat ve vade bilgilerini göremez.
> **Kanıt (Doğrulandı — Tur 10):** "Müşteri dijital baskı onayı vermeden operatör kesinlikle işi baskıya alamaz."

### US-5
Bir kesim/mücellit ustası olarak, işi sonlandırmak için baskı tamamlandıktan sonra işi kesime almak ve teslimata hazırlamak istiyorum.
Kabul Kriterleri:
- Kesim/mücellit ustası, sadece teknik iş emrini görerek işi kesime alır.
- İş tamamlandığında kargo veya elden teslimat süreci başlatılır.
> **Kanıt (Doğrulandı — Tur 6):** "Onay gelince iş baskı makinesinin sırasına düşüyo, basılınca kesime gidiyo, bitince kargo ya da elden teslim ediliyo."

### US-6
Bir patron olarak, stok yönetimini izlemek için kâğıt ve toner stoğu kritik eşiğin altına düştüğünde uyarı almak istiyorum.
Kabul Kriterleri:
- Kâğıt ve toner stok seviyeleri sürekli izlenir.
- Stok kritik eşiğin altına düştüğünde patron'a uyarı gönderilir.
> **Kanıt (Doğrulandı — Tur 10):** "kâğıt ve toner stoğu belirlenen eşiğin altına düşerse patrona uyarı versin."

### US-7
Bir muhasebeci olarak, finansal işlemleri yürütmek için siparişler için e-Fatura ve e-Arşiv kesip Dia muhasebe yazılımına aktarmak istiyorum.
Kabul Kriterleri:
- e-Fatura ve e-Arşiv kesimi gerçekleştirilir.
- Finansal veriler Dia muhasebe yazılımına aktarılır.
> **Kanıt (Doğrulandı — Tur 12):** "Faturaları e-Fatura ve e-Arşiv kesiyoz, muhasebede Dia yazılımı var oraya aktarılsın."

### US-8
Bir müşteri temsilcisi olarak, sipariş ödeme koşullarını belirlemek için bireysel müşteriler için peşin ödeme talep etmek veya kurumsal siparişlerde vade tanımlamak istiyorum.
Kabul Kriterleri:
- Bireysel müşteriler için ödeme peşin alınır.
- 10.000 TL üzeri kurumsal siparişlerde 30 gün vade tanımlanabilir.
> **Kanıt (Doğrulandı — Tur 14):** "Bireysel müşterilerden ödeme peşin alınır ama 10 bin TL üstü kurumsal siparişlerde 30 gün vade tanımlanabilsin."

### US-9
Bir müşteri temsilcisi olarak, acil taleplere öncelik vererek ek gelir elde etmek için acil teslimat taleplerinde otomatik fiyat artışı belirlemek istiyorum.
Kabul Kriterleri:
- Aynı gün acil teslim işlerde %40 fiyat farkı uygulanmalı.
> **Kanıt (Doğrulandı — Tur 10, Tur 14):** "Acil aynı gün teslim işlerde yüzde 40 fark alalım."

### US-10
Bir grafiker olarak, tasarım geçmişini korumak için onaylanan tasarım dosyalarını iki yıl boyunca arşivlemek istiyorum.
Kabul Kriterleri:
- Onaylanan tasarım dosyaları en az 2 yıl boyunca saklanmalı.
> **Kanıt (Doğrulandı — Tur 16):** "Onaylanan eski tasarım dosyaları tekrar baskı için en az 2 yıl saklansın."

### US-11
Bir müşteri olarak, büyük katalog PDF'lerini sorunsuz yüklemek için 200-300 MB boyutundaki büyük katalog PDF dosyalarını sistem dondurmadan yüklemek istiyorum.
Kabul Kriterleri:
- 200-300 MB boyutundaki büyük katalog PDF dosyaları sisteme yüklenmeli ve açılabilmeli.
> **Kanıt (Doğrulandı — Tur 16):** "büyük katalog PDF'leri 200-300 MB oluyo açarken sistem donmasın."

### US-12
Bir müşteri olarak, kargo takip numarasını SMS ile almak için kargo çıkınca müşteriye otomatik SMS ile takip numarası göndermek istiyorum.
Kabul Kriterleri:
- Kargo çıkışında müşteriye otomatik SMS ile Yurtiçi Kargo takip numarası gönderilmeli.
> **Kanıt (Doğrulandı — Tur 12):** "Kargo çıkınca Yurtiçi Kargo takip numarası müşteriye otomatik SMS ile gitsin."

### US-13
Bir müşteri temsilcisi olarak, sipariş detaylarını kaydetmek için sipariş girişi yaparken iş türü, ebat, kâğıt gramajı, adet, tek/çift yön ve laminasyon bilgilerini girmek istiyorum.
Kabul Kriterleri:
- Sistem, kartvizit, broşür, katalog gibi tüm iş türlerini kabul etmelidir.
- Sistem, kâğıt gramajı, adet, tek/çift yön ve laminasyon gibi tüm teknik detayları kaydetmelidir.
> **Kanıt (Doğrulandı — Tur 8):** "işin türü (kartvizit, broşür, katalog), ebat, kâğıt gramajı, adet, tek/çift yön, laminasyon bilgisi"

## Gizli Gereksinimler
- **KVKK ve Kişisel Veri Güvenliği:** Müşteri/firma adı, vergi numarası ve yetkili telefonu gibi kişisel veriler KVKK uyarınca şifreli saklanmalı ve yetkisiz erişimden korunmalıdır. *(Kural: `kvkk_hassas_veri`)*
- **Rol Bazlı Yetkilendirme (RBAC):** Baskı operatörleri ve kesim ustası, müşteri fiyat ve vade bilgilerini görmemeli; yalnızca teknik iş emrini görmelidir. *(Kural: `rbac_yetkilendirme`)*
- **Denetim Kaydı (Audit Log):** Tasarım dosyası sürümleri, müşteri onay/revize kayıtları ve fiyat/vade gibi kritik veriler kim tarafından ne zaman değiştirildiğine dair değiştirilemez loglanmalıdır. *(Kural: `denetim_kaydi_audit`)*
- **Eşzamanlılık ve Çakışma Kontrolü:** Kâğıt ve toner gibi stok seviyeleri üzerinde birden fazla kullanıcının eşzamanlı işlem yapması durumunda veri çakışması engellenmelidir. *(Kural: `eszamanlilik_cakisma`)*
- **Yasal Belge Saklama ve Arşivleme:** e-Fatura ve e-Arşiv kesilen tüm mali kayıtlar, yasal mevzuata uygun olarak belirlenen süre boyunca silinemez biçimde saklanmalıdır. *(Kural: `yasal_saklama_arsiv`)*
- **Sürümleme, Dönem Devri ve Geçmiş Koruması:** Onaylanan tasarım dosyaları, gelecekteki baskılar için en az 2 yıl boyunca kayıpsız ve sürüm bilgileriyle saklanmalıdır. *(Kural: `surumleme_donem_devri`)*
- **Kritik İş Verilerinin Yedeklenmesi:** Müşteri/firma adı, vergi numarası, işin türü, ebat, kâğıt gramajı, adet, tek/çift yön, laminasyon bilgisi, yüklenen tasarım dosya sürümleri, teslim tarihi ve fiyat gibi sipariş ve iş verileri donanım arızası veya veri kaybına karşı düzenli ve otomatik olarak yedeklenmelidir. *(Kural: `yedekleme_kurtarma`)*
