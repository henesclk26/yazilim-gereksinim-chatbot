# H02 — BASELINE_THINK (halı yıkama ve kuru temizleme fabrikası) | 51.16s

- Git: `pre-git` | SHA-256: `ff7cee75fdff` | Story: 10 | Gizli: 6 | Bir Sistem Olarak: 1 | Kalan Totoloji: 0 | Eski Kural Temiz: True

## User Story Listesi

### US-1
Bir Telefoncu olarak, müşteri siparişini sisteme girmek için müşteri bilgilerini ve halı detaylarını kaydetmek istiyorum.
Kabul Kriterleri:
- Müşteri adı, telefonu, açık adresi ve halının cinsi (makine, yün, ipek vb.) kaydedilir.
- Halının metrekaresi, adet sayısı ve toplam tutarı siparişe işlenir.
- Halının yırtık veya leke durumuna ait çekilen fotoğraf siparişe eklenir.

### US-2
Bir Telefoncu olarak, siparişin saha operasyonuna aktarılması için siparişleri bölgeye göre servis şoförüne atamak istiyorum.
Kabul Kriterleri:
- Sipariş, coğrafi bölgeye göre ilgili şoföre atanır.
- Sistem, şoförlerin sadece kendi rotalarındaki müşterileri görmesini sağlar.
- Sistem, bayram öncesi günde 300 siparişe kadar yükü kaldırabilir.

### US-3
Bir Servis Şoförü olarak, halı teslim alma sürecini kaydetmek için halıyı alırken barkod etiketi oluşturup okutmak istiyorum.
Kabul Kriterleri:
- Şoför, halıya suya dayanıklı barkod etiketi yapıştırır.
- Şoför, mobil cihazı ile barkodu okutarak kaydı sisteme girer.
- Şoför, taşınabilir Bluetooth fiş yazıcısı ile kapıda makbuz basar.

### US-4
Bir Servis Şoförü olarak, internet bağlantısı kesildiğinde veri kaybetmemek için çevrimdışı veri girişi yapabilmek istiyorum.
Kabul Kriterleri:
- Şoför, bodrum kat gibi internet çekmeyen alanlarda kayıt girebilir.
- Giriş yapılan veriler, internet geldiğinde merkeze otomatik olarak senkronize edilir.

### US-5
Bir Fabrika Çalışanı olarak, halıyı işleme sürecini takip etmek için halıyı metrekare bazında ölçmek ve yıkamak istiyorum.
Kabul Kriterleri:
- Fabrika, halının metrekare ölçümünü sisteme girer.
- Halı, yıkama sürecinden geçer.
- Halı, kalite kontrol ekibi tarafından onaylanır.

### US-6
Bir Kalite Kontrol Ekibi olarak, halı kalitesini onaylamak için yıkama sonrası haliyi kontrol etmek istiyorum.
Kabul Kriterleri:
- Kaliteci, halinin işlenmiş halini sisteme onaylar.
- Onaylanan hal, teslimat için hazır olarak işaretlenir.

### US-7
Bir Telefoncu olarak, siparişin minimum metrekare kuralına uygunluğunu kontrol etmek için sipariş metrekare miktarını doğrulama istiyorum.
Kabul Kriterleri:
- Sipariş 10 metrekare altındaysa 10 metrekare üzerinden ücret kesilir.
- Sistem, ipek ve el dokuma halı siparişlerinde müşteri onayı olmadan yıkama sürecine geçilmesini engeller.

### US-8
Bir Müşteri olarak, halı teslimat süreci hakkında bilgilendirilmek için siparişin durumuna göre otomatik SMS almak istiyorum.
Kabul Kriterleri:
- Halı hazır olduğunda müşteriye otomatik SMS gönderilir.
- Halı teslimata çıktığında müşteriye otomatik SMS gönderilir.

### US-9
Bir Patron olarak, fiyatlandırma ve indirimleri yönetmek için fiyat listesi ve iskontoları değiştirmek istiyorum.
Kabul Kriterleri:
- Sadece patron, fiyat listesi ve iskontoları güncelleyebilir.
- Halı cinsine göre metrekare fiyatı otomatik olarak belirlenir.

### US-10
Bir Sistem olarak, finansal verileri muhasebele aktarmak için aylık faturaları dış sisteme aktarmak istiyorum.
Kabul Kriterleri:
- Aylık faturalar Mikro muhasebe programına aktarılır.

## Gizli Gereksinimler
- **Lojistik ve Rota Optimizasyonu:** 4 servis aracının en verimli rotayı oluşturabilmesi için coğrafi konum verilerinin ve trafik durumunun entegre edilmesi gerekmektedir. *(Kural: `baseline_think_serbest`)*
- **Envanter ve Kayıp Yönetimi:** Halı yıkama sürecinde barkod takibi, halinin fabrikada hangi aşamada (alındı, yıkandı, kontrol edildi, teslim edildi) olduğunu anlık gösteren detaylı bir izleme (tracking) mekanizması zorunludur. *(Kural: `baseline_think_serbest`)*
- **Finansal Mutabakat ve Ödeme Yönetimi:** Şoförlerin kapıda nakit veya dijital ödeme alması durumunda, bu ödemelerin günlük olarak sisteme işlenmesi ve muhasebe ile mutabakatının sağlanması gerekmektedir. *(Kural: `baseline_think_serbest`)*
- **Çevresel ve Kimyasal Güvenlik (EHS):** Farklı halı türleri için kullanılan kimyasalların (deterjan, leke çıkarıcı vb.) güvenlik bilgi formlarının (SDS) sisteme tanımlanması ve personel eğitimlerinin takip edilmesi gerekmektedir. *(Kural: `baseline_think_serbest`)*
- **Performans ve Ölçeklenebilirlik:** Bayram gibi yoğun dönemlerde (günde 300 sipariş) sistemin veri tabanı ve sunucu altyapısının çökme riski olmadan yüksek eşzamanlı kullanıcı trafiğini yönetebilmesi gerekmektedir. *(Kural: `baseline_think_serbest`)*
- **Veri Bütünlüğü ve Senkronizasyon:** Şoförlerin çevrimdışı girdiği verilerin, internet geldiğinde veri kaybı yaşamadan, doğru sırayla ve doğru kullanıcıya atanarak merkeze senkronize edilmesi için sağlam bir veri bütünlüğü mekanizması kurulmalıdır. *(Kural: `baseline_think_serbest`)*
