# H05 — BASELINE_THINK (optik ve gözlük mağazası (2 şubeli + ortak atölye)) | 49.11s

- Git: `pre-git` | SHA-256: `ff7cee75fdff` | Story: 11 | Gizli: 6 | Bir Sistem Olarak: 2 | Kalan Totoloji: 1 | Eski Kural Temiz: True

## User Story Listesi

### US-1
Bir Optisyen olarak, müşteri reçetesini sisteme girmek için müşteri bilgilerini ve reçete değerlerini (sferik, silindirik, aks, PD) girmek istiyorum.
Kabul Kriterleri:
- Müşteri adı, soyadı, TC kimlik no, telefon ve doktor adı kaydedilir.
- Sağ ve sol göz için ayrı ayrı tüm reçete değerleri girilebilir.

### US-2
Bir Optisyen olarak, SGK provizyonunu kontrol etmek için müşteri reçetesi ile SGK Medula optik ekranı üzerinden provizyon sorgulaması yapmak istiyorum.
Kabul Kriterleri:
- SGK Medula entegrasyonu ile reçete ve provizyon verisi aktarılır.
- Sistem, reçete tarihi 10 günü geçmişse optisyeni uyarmalıdır.

### US-3
Bir Optisyen olarak, stok durumunu anlık görmek için her iki şubenin çerçeve stok durumunu tek bir merkezden takip etmek istiyorum.
Kabul Kriterleri:
- Bir şubede satılan çerçeve, diğer şubenin stokunda otomatik olarak düşülmelidir.
- Stok takibi Excel yerine sistem üzerinden yapılmalıdır.

### US-4
Bir Optisyen olarak, indirim yetkisini kullanmak için çerçeve seçimi sırasında indirim oranını belirlemek istiyorum.
Kabul Kriterleri:
- Optisyen, standart olarak en fazla %10 indirim yapabilir.
- Yüzde 10'un üzerindeki indirimler için Mağaza Müdürü onayı gereklidir.

### US-5
Bir Cam Kesim Teknisyeni olarak, üretim sürecini yönetmek için atölyede reçeteye uygun cam kesimi ve montajını gerçekleştirmek istiyorum.
Kabul Kriterleri:
- Teknisyen sadece cam ölçülerini ve çerçeve kodunu görmelidir.
- Teknisyen, müşterinin TC kimlik numarasını ve satış fiyatını görmemelidir.

### US-6
Bir Cam Kesim Teknisyeni olarak, üretim durumunu bildirmek için gözlük hazır olduğunda sistemde durumu güncellemek istiyorum.
Kabul Kriterleri:
- Gözlük hazır olduğunda sistemde 'hazır' olarak işaretlenmelidir.
- Bu işlem, müşteriye otomatik SMS gönderilmesini tetiklemelidir.

### US-7
Bir Müşteri olarak, teslimat süresini öğrenmek için gözlüğün teslimat süresini reçete tipine göre öğrenmek istiyorum.
Kabul Kriterleri:
- Standart camlar için teslimat süresi 2 iş günüdür.
- Özel üretim progresif camlar için teslimat süresi 7 iş günüdür.

### US-8
Bir Müşteri olarak, gözlüğünü teslim almak için gözlüğün hazır olduğunu öğrenip kalan ödemeyi yapmak istiyorum.
Kabul Kriterleri:
- Müşteri, hazır olduğunda SMS bildirimi alır.
- Teslimat sırasında ödeme tamamlanır ve gözlük teslim edilir.

### US-9
Bir Sistem olarak, muhasebe kayıtlarını tutmak için satış işlemlerini e-Arşiv faturası keserek Mikro yazılımına aktarmak istiyorum.
Kabul Kriterleri:
- Tüm satışlar için e-Arşiv faturası oluşturulmalıdır.
- Faturalar Mikro muhasebe sistemine entegre edilmelidir.

### US-10
Bir Mağaza Müdürü olarak, yasal uyumluluğu sağlamak için müşteri gözlük reçetelerini yasal zorunluluk gereği saklamak istiyorum.
Kabul Kriterleri:
- Tüm gözlük reçeteleri kanunen 5 yıl boyunca silinmemelidir.
- Veri saklama süresi yasal gerekliliklere uygun olmalıdır.

### US-11
Bir Sistem olarak, yüksek yoğunluğa dayanmak için şubelerdeki kasa ekranlarının yoğun saatlerde stabil çalışmasını sağlamak istiyorum.
Kabul Kriterleri:
- Sistem, Cumartesi günleri iki şubede aynı anda yüksek işlem hacmine dayanabilmelidir.
- Kullanıcı arayüzü (UI) takılma veya yavaşlama göstermemelidir.

## Gizli Gereksinimler
- **Envanter Yönetimi ve Tedarik Zinciri:** Çerçeve ve cam stokları için minimum seviye uyarı mekanizması ve otomatik sipariş oluşturma süreci tanımlanmalıdır. *(Kural: `baseline_think_serbest`)*
- **Kalite Kontrol ve Optik Doğruluk:** Üretim tamamlandıktan sonra, gözlüğün reçeteye uygunluğu (optik doğruluk) ve fiziksel kalitesi için bir kontrol adımı zorunludur. *(Kural: `baseline_think_serbest`)*
- **Müşteri İade ve Değişim Süreci:** Gözlük takıldıktan sonra müşteri memnuniyetsizliği veya reçete uyumsuzluğu durumunda iade, değişim ve garanti süreçleri net bir şekilde yönetilmelidir. *(Kural: `baseline_think_serbest`)*
- **Veri Yedekleme ve Felaket Kurtarma:** Tüm müşteri, reçete ve finansal verilerin düzenli olarak yedeklenmesi ve olası sistem arızalarında hızlı bir şekilde geri yüklenebilmesi gerekmektedir. *(Kural: `baseline_think_serbest`)*
- **Kullanıcı Yetkilendirme Detayları:** Mağaza Müdürü ve Muhasebeci gibi farklı roller için, sadece kendi yetki alanlarına ait verilere erişim sağlayan detaylı yetkilendirme matrisi oluşturulmalıdır. *(Kural: `baseline_think_serbest`)*
- **Performans ve Ölçeklenebilirlik:** Sistem, gelecekte şube sayısının artması veya atölye kapasitesinin yükselmesi durumunda performans kaybı yaşamayacak şekilde ölçeklenebilir mimariye sahip olmalıdır. *(Kural: `baseline_think_serbest`)*
