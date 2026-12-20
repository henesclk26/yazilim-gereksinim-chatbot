# H02 — BASELINE_NOTHINK (halı yıkama ve kuru temizleme fabrikası) | 26.89s

- Git: `pre-git` | SHA-256: `eb74c7db74d4` | Story: 10 | Gizli: 6 | Bir Sistem Olarak: 2 | Kalan Totoloji: 4 | Eski Kural Temiz: True

## User Story Listesi

### US-1
Bir Telefoncu olarak, müşteri siparişini sisteme girmek için müşteri siparişini sisteme girebilmek istiyorum.
Kabul Kriterleri:
- Müşteri adı, telefonu, açık adresi girilebilmeli.
- Halı cinsi, metrekaresi, adet sayısı ve toplam tutar kaydedilebilmeli.

### US-2
Bir Servis Şoförü olarak, teslimat sırasında siparişi kaydetmek için teslimat sırasında siparişi sisteme kaydedebilmek istiyorum.
Kabul Kriterleri:
- Halı alırken suya dayanıklı barkod etiketi oluşturulmalı.
- Barkod okutularak sipariş kaydı tamamlanmalı.

### US-3
Bir Servis Şoförü olarak, teslimat sırasında makbuz kesmek için teslimat sırasında makbuz basabilmek istiyorum.
Kabul Kriterleri:
- Taşınabilir Bluetooth fiş yazıcı ile makbuz basılabilmeli.

### US-4
Bir Fabrika Çalışanı olarak, halıyı işleme sürecini yönetmek için halının işleme sürecini takip edebilmek istiyorum.
Kabul Kriterleri:
- Halı metrekare ölçülmeli.
- Yıkama sonrası kalite kontrol ekibi tarafından onaylanmalı.

### US-5
Bir Fabrika Çalışanı olarak, hasarlı haliyi kaydetmek için halı üzerindeki hasarı belgeleyebilmek istiyorum.
Kabul Kriterleri:
- Halıyı alırken çekilen yırtık veya leke fotoğrafları sisteme eklenebilmeli.

### US-6
Bir Sistem olarak, sipariş fiyatlandırmasını yapmak için sipariş tutarını hesaplayabilmek istiyorum.
Kabul Kriterleri:
- Halı cinsine göre metrekare fiyatı uygulanmalı.
- Minimum 10 metrekare altı siparişlerde 10 metrekare üzerinden ücret kesilmeli.

### US-7
Bir Sistem olarak, hassas halileri korumak için belirli halileri otomatik kontrol edebilmek istiyorum.
Kabul Kriterleri:
- İpek ve el dokuma haliler, müşteri onayı olmadan yıkama sürecine alınmamalı.

### US-8
Bir Müşteri olarak, teslimat ve hazırlık hakkında bilgi almak için sipariş durumu hakkında otomatik bildirim alabilmek istiyorum.
Kabul Kriterleri:
- Halı hazır olduğunda otomatik SMS gönderilmeli.
- Teslimata çıkıldığında otomatik SMS gönderilmeli.

### US-9
Bir Patron olarak, işletme verilerini yönetmek için fiyat listesi ve iskontoları yönetebilmek istiyorum.
Kabul Kriterleri:
- Fiyat listesi ve iskontolar sadece patron tarafından değiştirilebilmeli.

### US-10
Bir Servis Şoförü olarak, çevrimdışı çalışabilmek için internet bağlantısı kesildiğinde veri kaydı yapabilmek istiyorum.
Kabul Kriterleri:
- İnternet yokken kayıt girilmeli.
- Bağlantı geldiğinde kayıtlar merkeze senkronize edilmeli.

## Gizli Gereksinimler
- **Yüksek Eşzamanlı Kullanım Performansı:** Bayram öncesi günde 300 sipariş gibi yoğun dönemlerde sistemin çökmeden stabil çalışması gerekmektedir. *(Kural: `baseline_serbest`)*
- **Mobil Uygulama Dayanıklılığı:** Servis şoförlerinin bodrum kat gibi zayıf sinyal alanlarında veri girişi yapabilmesi için mobil uygulamanın sağlam bir çevrimdışı (offline) veri senkronizasyon mekanizmasına sahip olması gerekir. *(Kural: `baseline_serbest`)*
- **Veri Bütünlüğü ve İzlenebilirlik:** Hangi halinin hangi şoför tarafından hangi tarihte alındığına dair tam bir izlenebilirlik (audit trail) sağlanmalıdır, zira halı karışma riski mevcuttur. *(Kural: `baseline_serbest`)*
- **Güvenlik ve Yetkilendirme (RBAC):** Servis şoförlerinin sadece kendi rotalarındaki müşterileri görmesi gerektiği belirtildiğinden, detaylı Rol Tabanlı Erişim Kontrolü (RBAC) zorunludur. *(Kural: `baseline_serbest`)*
- **Entegrasyon Güvenilirliği:** Aylık faturaların Mikro muhasebe programına aktarılması sırasında veri formatı ve API güvenilirliği kritik öneme sahiptir. *(Kural: `baseline_serbest`)*
- **Kullanıcı Deneyimi (UX) Basitleştirme:** Mevcut kâğıt makbuz ve WhatsApp kullanımı, yeni sistemde minimum tıklama ile tamamlanabilecek kadar sezgisel olmalıdır. *(Kural: `baseline_serbest`)*
