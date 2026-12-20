# H06 — VERIFIED_FAST (dijital baskı ve matbaa atölyesi) | 50.98s

- SHA-256: `ff7cee75fdff` | Story: 12 | Gizli: 8 | Bir Sistem Olarak: 0 | Kalan Totoloji: 0 | Eski Kural Temiz: False
- Doğrulanan Kanıt: 12/12 | Kapsama: 0 → 0 (+0 story) | Tetikleyiciler: kvkk_hassas_veri, rbac_yetkilendirme, denetim_kaydi_audit, eszamanlilik_cakisma, yasal_saklama_arsiv, yedekleme_kurtarma, surumleme_donem_devri

## User Story Listesi

### US-1
Bir müşteri olarak, tasarımını onaylayarak baskı sürecini başlatmak için onay linki üzerinden tasarımını inceleyip onaylamak veya revize notu düşmek istiyorum.
Kabul Kriterleri:
- Müşteri, grafikere ait onay linki üzerinden tasarımı görüntüleyebilmeli.
- Müşteri, tasarım üzerinde onay veya revize notu düşebilmeli.
> **Kanıt (Doğrulandı — Tur 6):** "Müşteri linkten bakıp 'onaylıyorum' ya da 'revize istiyorum' diye not düşüyo."

### US-2
Bir müşteri temsilcisi olarak, sipariş sürecini başlatmak için sipariş bilgilerini alıp grafikere atamak istiyorum.
Kabul Kriterleri:
- Müşteri/firma adı, vergi numarası, yetkili telefonu sipariş bilgisi olarak kaydedilmeli.
- Sipariş, ilgili grafikere atanmalıdır.
> **Kanıt (Doğrulandı — Tur 2, Tur 4, Tur 6):** "Temsilci siparişi açıp grafikere atıyo."

### US-3
Bir grafiker olarak, baskıya hazır tasarım dosyasını sisteme yüklemek için tasarım PDF dosyasını sisteme yükleyip müşteriye onay linki göndermek istiyorum.
Kabul Kriterleri:
- Yüklenen tasarım PDF dosyası, ilgili iş türü, ebat, gramaj ve yön bilgilerini içermelidir.
- Tasarım dosyası sürümleri kaydedilmelidir.
> **Kanıt (Doğrulandı — Tur 6):** "Grafiker baskıya hazır PDF'i sisteme yüklüyo, müşteriye onay linki gidiyo."

### US-4
Bir baskı operatörü olarak, üretim sürecini müşteri onayıyla senkronize etmek için müşteri dijital baskı onayını sisteme kaydetmek istiyorum.
Kabul Kriterleri:
- Baskı operatörü, işi yalnızca müşteri onayı alındıktan sonra baskıya alabilmelidir.
- Baskı operatörü, müşteri fiyat ve vade bilgilerini görmemelidir.
> **Kanıt (Doğrulandı — Tur 10):** "Müşteri dijital baskı onayı vermeden operatör kesinlikle işi baskıya alamaz."

### US-5
Bir kesim/mücellit ustası olarak, işi teknik olarak işlemek için onaylanan işi baskı sonrası kesim ve mücellit işlemlerine tabi tutmak istiyorum.
Kabul Kriterleri:
- Kesim/mücellit ustası, müşteri fiyat ve vade bilgilerini görmemelidir.
- İş, baskı sonrası kesim/mücellit aşamasına otomatik olarak aktarılmalıdır.
> **Kanıt (Doğrulandı — Tur 6):** "Onay gelince iş baskı makinesinin sırasına düşüyo, basılınca kesime gidiyo."

### US-6
Bir patron olarak, stok durumunu izlemek için kâğıt ve toner stoğu kritik eşiğin altına düştüğünde uyarı almak istiyorum.
Kabul Kriterleri:
- Kâğıt ve toner stok seviyeleri takip edilmelidir.
- Kritik eşik altına düşüş durumunda patron'a uyarı gönderilmelidir.
> **Kanıt (Doğrulandı — Tur 10):** "Kâğıt ve toner stoğu belirlenen eşiğin altına düşerse patrona uyarı versin."

### US-7
Bir müşteri temsilcisi olarak, sipariş sonrası kargo takibini sağlamak için kargo çıkışında Yurtiçi Kargo takip numarasını müşteriye SMS ile bildirmek istiyorum.
Kabul Kriterleri:
- Kargo çıkışında Yurtiçi Kargo takip numarası sisteme işlenmelidir.
- Takip numarası, müşteriye otomatik SMS ile gönderilmelidir.
> **Kanıt (Doğrulandı — Tur 12):** "Kargo çıkınca Yurtiçi Kargo takip numarasını müşteriye otomatik SMS ile gitsin."

### US-8
Bir muhasebeci olarak, finansal işlemleri gerçekleştirmek için e-Fatura ve e-Arşiv kesimlerini Dia muhasebe yazılımına aktarmak istiyorum.
Kabul Kriterleri:
- e-Fatura ve e-Arşiv kesimleri gerçekleştirilmelidir.
- Finansal veriler Dia muhasebe yazılımına aktarılmalıdır.
> **Kanıt (Doğrulandı — Tur 12):** "Faturaları e-Fatura ve e-Arşiv kesiyoz, muhasebede Dia yazılımı var oraya aktarılsın."

### US-9
Bir müşteri olarak, kurumsal müşterilerin nakit akışını yönetmesine yardımcı olmak için 10.000 TL ve üzeri kurumsal siparişlere 30 gün vadeli ödeme seçeneği sunmak istiyorum.
Kabul Kriterleri:
- Bireysel müşteriler için ödeme peşin alınmalıdır.
- 10.000 TL üzeri kurumsal siparişlerde 30 gün vade tanımlanabilmelidir.
> **Kanıt (Doğrulandı — Tur 14):** "10 bin TL üstü kurumsal siparişlerde 30 gün vade tanımlanabilsin."

### US-10
Bir müşteri olarak, acil işlerde maliyet artışını karşılamak için acil teslimat taleplerinde %40 fiyat farkı belirlemek istiyorum.
Kabul Kriterleri:
- Aynı gün acil teslim işlerde %40 fiyat farkı uygulanmalıdır.
- Bu kural, önceki %25 kuralını geçmelidir.
> **Kanıt (Doğrulandı — Tur 10, Tur 14):** "aynı gün acil teslimde yüzde 40 fark alalım."

### US-11
Bir grafiker olarak, büyük tasarım dosyalarını sorunsuz yüklemek için 200-300 MB boyutundaki katalog PDF dosyalarını sistem donmadan yüklemek istiyorum.
Kabul Kriterleri:
- Sistem, 200-300 MB boyutundaki PDF dosyalarını sorunsuz yükleyebilmelidir.
- Dosya açma işlemi sistem performansını düşürmemelidir.
> **Kanıt (Doğrulandı — Tur 16):** "büyük katalog PDF'leri 200-300 MB oluyo açarken sistem donmasın."

### US-12
Bir grafiker olarak, tasarım geçmişini korumak için onaylanan tasarım dosyalarını en az 2 yıl boyunca saklamak istiyorum.
Kabul Kriterleri:
- Onaylanan tasarım dosyaları en az 2 yıl boyunca kayıpsız saklanmalıdır.
- Bu arşivleme, tekrar baskı taleplerini desteklemelidir.
> **Kanıt (Doğrulandı — Tur 16):** "Onaylanan eski tasarım dosyaları tekrar baskı için en az 2 yıl saklansın."

## Gizli Gereksinimler
- **KVKK ve Kişisel Veri Güvenliği:** Müşteri temsilcisi tarafından girilen yetkili telefon numarası gibi kişisel veriler, KVKK gereği şifreli saklanmalı ve yetkisiz erişime karşı korunmalıdır. *(Kural: `kvkk_hassas_veri`)*
- **Rol Bazlı Yetkilendirme (RBAC):** Baskı operatörleri ve kesim ustası gibi üretim personeli, müşteri fiyat ve vade bilgilerine erişemezken, sadece teknik iş emrini görmelidir. *(Kural: `rbac_yetkilendirme`)*
- **Denetim Kaydı (Audit Log):** Müşteri tarafından verilen tasarım onayı, revize notları ve fiyat/vade değişiklikleri (örneğin acil farkı), kim tarafından ne zaman yapıldığı ile loglanmalıdır. *(Kural: `denetim_kaydi_audit`)*
- **Eşzamanlılık ve Çakışma Kontrolü:** Kâğıt ve toner stoğu gibi kritik kaynaklar üzerinde birden fazla işlem yapılırken, stok seviyesi güncellenirken çakışma yaşanmaması için kilitleme mekanizması kurulmalıdır. *(Kural: `eszamanlilik_cakisma`)*
- **Yasal Belge Saklama ve Arşivleme:** e-Fatura ve e-Arşiv kesimleri, yasal mevzuata uygun olarak Dia muhasebe yazılımında kalıcı ve değiştirilemez bir şekilde arşivlenmelidir. *(Kural: `yasal_saklama_arsiv`)*
- **Düzenli Yedekleme ve Veri Kurtarma:** Tasarım dosyaları ve sipariş kayıtları gibi operasyonel veriler, donanım arızalarına karşı düzenli ve otomatik yedekleme mekanizması ile korunmalıdır. *(Kural: `yedekleme_kurtarma`)*
- **Tasarım ve İşlem Sürüm Yönetimi:** Sistem, fiyat listesi değişiklikleri, tasarım dosyaları, sözleşme yenilemeleri veya mali dönem geçişlerinde geçmiş sipariş kayıtlarını ve açık işlemlerini bozulmadan sürümleyebilmelidir. (Tur 8, Tur 16) *(Kural: `surumleme_donem_devri`)*
- **Tasarım Dosyası Saklama Politikası:** Onaylanmış eski tasarım dosyaları, gelecekteki baskı talepleri için en az 2 yıl boyunca sistemde saklanmalıdır. (Tur 16) *(Kural: `surumleme_donem_devri`)*
