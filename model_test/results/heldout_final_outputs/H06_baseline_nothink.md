# H06 — BASELINE_NOTHINK (dijital baskı ve matbaa atölyesi) | 32.72s

- Git: `pre-git` | SHA-256: `a82ef1da8b23` | Story: 11 | Gizli: 6 | Bir Sistem Olarak: 0 | Kalan Totoloji: 2 | Eski Kural Temiz: True

## User Story Listesi

### US-1
Bir Müşteri olarak, tasarımına dijital olarak onay vermek için sipariş linki üzerinden tasarım dosyasını görüntüleyip onay verebilmek veya revizyon talebi oluşturabilmek istiyorum.
Kabul Kriterleri:
- Müşteri, sipariş linki ile sisteme erişebilmelidir.
- Müşteri, tasarım dosyasını görüntüleyebilmeli ve 'onaylıyorum' veya 'revize istiyorum' notunu düşebilmelidir.

### US-2
Bir Müşteri Temsilcisi olarak, sipariş kaydı oluşturmak için yeni bir baskı siparişi açmak istiyorum.
Kabul Kriterleri:
- Sipariş açılırken Müşteri/Firma Adı, Vergi Numarası ve Yetkili Telefon bilgileri girilmelidir.
- Sipariş türü (kartvizit, broşür, katalog vb.) seçilmelidir.

### US-3
Bir Grafiker olarak, baskıya hazır dosyayı sisteme yüklemek için sipariş için baskıya hazır PDF dosyasını sisteme yüklemek istiyorum.
Kabul Kriterleri:
- Grafiker, siparişin ilgili aşamasına baskıya hazır PDF dosyasını yükleyebilmelidir.
- Sistem, büyük PDF dosyalarının (200-300 MB) açılırken sistemi donatmaması için optimize edilmelidir.

### US-4
Bir Müşteri Temsilcisi olarak, sipariş detaylarını kaydetmek için sipariş için gerekli tüm teknik ve ticari bilgileri girmek istiyorum.
Kabul Kriterleri:
- Sipariş detaylarında işin türü, ebat, kâğıt gramajı, adet, tek/çift yön ve laminasyon bilgileri tutulmalıdır.
- Sistem, sipariş için belirlenen teslim tarihi ve fiyat bilgisini kaydetmelidir.

### US-5
Bir Müşteri Temsilcisi olarak, sipariş akışını yönetmek için siparişin durumunu takip etmek ve bir sonraki aşamaya iletmek istiyorum.
Kabul Kriterleri:
- Onaylanan sipariş, baskı makinesinin sırasına düşmelidir.
- Baskı tamamlandıktan sonra sipariş kesim/mücellit aşamasına aktarılmalıdır.

### US-6
Bir Operatör olarak, baskı işini başlatmak için siparişin baskıya alınması istiyorum.
Kabul Kriterleri:
- Operatör, müşteri dijital baskı onayı olmadan işi baskıya alamaz.
- Operatör, sadece iş emri teknik detaylarını görmeli; fiyat ve vade bilgilerini görmemelidir.

### US-7
Bir Patron olarak, stok seviyelerini izlemek için kâğıt ve toner stoğu belirlenen eşiğin altına düştüğünde uyarı almak istiyorum.
Kabul Kriterleri:
- Sistem, kâğıt ve toner stoğu belirlenen kritik eşiğin altına düştüğünde Patron'a uyarı göndermelidir.

### US-8
Bir Muhasebeci olarak, finansal işlemleri yürütmek için sipariş verilerine dayanarak fatura kesmek istiyorum.
Kabul Kriterleri:
- Sistem, sipariş verilerini Dia yazılımına e-Fatura ve e-Arşiv olarak aktarabilmelidir.
- Bireysel müşterilerden gelen siparişlerde ödeme peşin alınmalıdır.

### US-9
Bir Müşteri olarak, kargo takibini öğrenmek için sipariş kargoya verildiğinde takip numarasını otomatik olarak almak istiyorum.
Kabul Kriterleri:
- Kargo çıkışı yapıldığında, Yurtiçi Kargo takip numarası müşteriye otomatik SMS ile gönderilmelidir.

### US-10
Bir Müşteri Temsilcisi olarak, acil iş fiyatlandırması yapmak için acil teslimat taleplerine göre fiyatlandırma yapmak istiyorum.
Kabul Kriterleri:
- Aynı gün acil teslimat talepleri için sipariş fiyatına %40 fiyat farkı uygulanmalıdır.
- Kurumsal siparişlerde 10.000 TL üzeri siparişler için 30 gün vade tanımlanabilmelidir.

### US-11
Bir Müşteri Temsilcisi olarak, sipariş geçmişini yönetmek için onaylanan eski tasarım dosyalarını arşivlemek istiyorum.
Kabul Kriterleri:
- Onaylanan eski tasarım dosyaları en az 2 yıl boyunca sistemde saklanmalıdır.

## Gizli Gereksinimler
- **İş Akışı Güvenliği ve Yetkilendirme:** Operatör ve kesim ustası gibi üretim personeli, finansal bilgileri (fiyat, vade) görmemeli, yalnızca teknik iş emri detaylarına erişebilmelidir. *(Kural: `baseline_serbest`)*
- **Veri Bütünlüğü ve Onay Mekanizması:** Baskı sürecine geçiş, müşterinin dijital onayı olmadan kesinlikle gerçekleşmemeli; bu durum sistem tarafından zorunlu kılınmalıdır. *(Kural: `baseline_serbest`)*
- **Performans ve Ölçeklenebilirlik:** Sistem, 200-300 MB gibi büyük tasarım dosyalarını yükleme ve görüntüleme sırasında performans kaybı yaşamadan stabil çalışmalıdır. *(Kural: `baseline_serbest`)*
- **Entegrasyon Güvenilirliği:** Dia yazılımı ile e-Fatura/e-Arşiv entegrasyonunda veri kaybı veya senkronizasyon hataları yaşanmamalıdır. *(Kural: `baseline_serbest`)*
- **İzlenebilirlik ve Denetlenebilirlik:** Tasarım dosyalarının hangi tarihte, kim tarafından ve hangi versiyonunun onaylandığı detaylı bir denetim izi (audit trail) ile kaydedilmelidir. *(Kural: `baseline_serbest`)*
- **Operasyonel Süreç Yönetimi:** Acil iş taleplerinin sisteme girilmesi, mevcut iş akışını bozmadan (makine sırası) doğru bir şekilde önceliklendirebilmelidir. *(Kural: `baseline_serbest`)*
