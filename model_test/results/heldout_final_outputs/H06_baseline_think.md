# H06 — BASELINE_THINK (dijital baskı ve matbaa atölyesi) | 47.4s

- Git: `pre-git` | SHA-256: `ff7cee75fdff` | Story: 10 | Gizli: 6 | Bir Sistem Olarak: 1 | Kalan Totoloji: 0 | Eski Kural Temiz: True

## User Story Listesi

### US-1
Bir Müşteri Temsilcisi olarak, siparişleri sisteme doğru şekilde kaydetmek için sipariş bilgilerini eksiksiz girebilmek istiyorum.
Kabul Kriterleri:
- Müşteri/Firma adı, vergi numarası ve yetkili telefonu kaydedilebilir.
- İşin türü, ebat, kâğıt gramajı, adet ve laminasyon bilgileri girilebilir.

### US-2
Bir Müşteri olarak, tasarımına dijital olarak onay vermek için onay linki üzerinden baskı ön izlemesini kontrol edebilmek istiyorum.
Kabul Kriterleri:
- Müşteri, link üzerinden 'onaylıyorum' veya 'revize istiyorum' notunu düşebilir.
- Onay verilmeden operatör işi baskıya alamaz.

### US-3
Bir Grafiker olarak, baskıya hazır dosyaları sisteme yüklemek için büyük boyutlu tasarım dosyalarını sorunsuz yükleyebilmek istiyorum.
Kabul Kriterleri:
- Sistem, 200-300 MB boyutundaki PDF dosyalarını açarken donma yapmamalı.
- Yüklenen her dosya, siparişin tasarım dosya sürümleri olarak kaydedilmelidir.

### US-4
Bir Operatör olarak, üretim işlerini sıraya koymak için onaylanan işleri baskı makinesi sırasına ekleyebilmek istiyorum.
Kabul Kriterleri:
- Onaylanan işler, baskı makinesinin üretim sırasına düşmelidir.
- İş bitiminde kesim/mücellit aşamasına otomatik aktarılmalıdır.

### US-5
Bir Patron olarak, stok durumunu takip etmek için kâğıt ve toner stoğu eşiğin altına düştüğünde uyarı almak istiyorum.
Kabul Kriterleri:
- Belirlenen eşik değerinin altına düşen stoklar için uyarı tetiklenmelidir.
- Uyarı, Patron'a bildirim olarak iletilmelidir.

### US-6
Bir Müşteri olarak, siparişinin kargo takibini öğrenmek için kargo çıkışında otomatik SMS ile takip numarası almak istiyorum.
Kabul Kriterleri:
- Kargo çıkışında Yurtiçi Kargo takip numarası müşteriye otomatik SMS ile gönderilmelidir.
- Bu bildirim, kargo entegrasyonu üzerinden yapılmalıdır.

### US-7
Bir Muhasebeci olarak, finansal işlemleri yönetmek için sipariş verilerini Dia yazılımına aktarabilmek istiyorum.
Kabul Kriterleri:
- Sistem, e-Fatura ve e-Arşiv süreçlerini desteklemelidir.
- Tüm sipariş verileri Dia yazılımına aktarılmalıdır.

### US-8
Bir Müşteri olarak, ödeme koşullarını öğrenmek için siparişine özel fiyat ve vade bilgilerini görebilmek istiyorum.
Kabul Kriterleri:
- Bireysel müşteriler için ödeme peşin alınmalıdır.
- 10 bin TL üzeri kurumsal siparişlerde 30 gün vade tanımlanabilmelidir.

### US-9
Bir Operatör olarak, iş emrini teknik detaylarıyla görmek için müşterinin fiyat ve vade bilgilerini görmeden sadece teknik detayları görebilmek istiyorum.
Kabul Kriterleri:
- Operatör ve kesim ustası, sadece iş emri teknik detaylarını görmelidir.
- Fiyat ve vade bilgileri bu roller için gizlenmelidir.

### US-10
Bir Sistem olarak, eski tasarım dosyalarını korumak için onaylanmış eski tasarım dosyalarını belirli bir süre saklamak istiyorum.
Kabul Kriterleri:
- Onaylanan eski tasarım dosyaları en az 2 yıl boyunca saklanmalıdır.
- Bu dosyalar tekrar baskı için erişilebilir olmalıdır.

## Gizli Gereksinimler
- **Renk Yönetimi ve Kalite Kontrol:** Dijital ve ofset baskı arasındaki renk farklarını minimize etmek için CMYK ve Pantone gibi profesyonel renk profillerini desteklemeli ve baskı öncesi renk kontrol mekanizması sunmalıdır. *(Kural: `baseline_think_serbest`)*
- **İş Akışı Denetimi (Audit Trail):** Siparişin hangi aşamada, hangi kullanıcı tarafından ve ne zaman değiştirildiğini gösteren detaylı bir denetim izi (log) tutulmalıdır. Bu, baskı hatalarını izlemek için kritiktir. *(Kural: `baseline_think_serbest`)*
- **Müşteri Onay Süresi Yönetimi:** Müşterinin onay linkine belirli bir süre (örneğin 72 saat) yanıt vermemesi durumunda otomatik hatırlatma mekanizması devreye girmeli ve bu durum bir eskalasyon süreci başlatmalıdır. *(Kural: `baseline_think_serbest`)*
- **Makine ve Kaynak Yönetimi:** Dijital ve ofset baskı makinelerinin bakım takibi, çalışma saatleri ve olası arıza durumları sisteme kaydedilmeli, bu durum sipariş sırasını etkilemelidir. *(Kural: `baseline_think_serbest`)*
- **Veri Bütünlüğü ve Yedekleme:** Tüm sipariş, tasarım ve finansal veriler düzenli olarak yedeklenmeli ve felaket kurtarma (Disaster Recovery) planına uygun bir altyapıda tutulmalıdır. *(Kural: `baseline_think_serbest`)*
- **Baskı Öncesi Teknik Kontrol:** Grafiker tarafından yüklenen PDF'lerin baskıya gönderilmeden önce çözünürlük, kesim payları (bleed) ve font gömme gibi teknik baskı standartlarına uygunluğu otomatik olarak kontrol edilmelidir. *(Kural: `baseline_think_serbest`)*
