# H04 — BASELINE_NOTHINK (evden eve nakliyat ve eşya depolama) | 35.14s

- Git: `pre-git` | SHA-256: `eb74c7db74d4` | Story: 12 | Gizli: 6 | Bir Sistem Olarak: 1 | Kalan Totoloji: 3 | Eski Kural Temiz: True

## User Story Listesi

### US-1
Bir Eksper olarak, müşteri talebi üzerine taşınma öncesi gerekli bilgileri kaydetmek için eşya hacmi, kat sayısı ve asansör ihtiyacı bilgilerini sisteme girmek istiyorum.
Kabul Kriterleri:
- Eksper, keşif sırasında eşya hacmini girebilmelidir.
- Eksper, taşınma yapılacak binanın kat sayısını sisteme kaydetmelidir.

### US-2
Bir Operasyon Sorumlusu olarak, müşteri talebi onaylandıktan sonra nakliyat planlamasını yapmak için uygun kamyon ve ekip ataması gerçekleştirmek istiyorum.
Kabul Kriterleri:
- Operasyon Sorumlusu, müşteri onayı sonrası kamyon ve ekip ataması yapabilmelidir.
- Sistem, aynı kamyonun aynı gün ve saat aralığında iki farklı işe atanmasını engellemelidir.

### US-3
Bir Şoför olarak, taşıma öncesi ve sonrası süreçleri belgelemek için yükleme ve indirme anlarında eşya fotoğraflarını çekip müşteriden dijital imza almak istiyorum.
Kabul Kriterleri:
- Şoför, yükleme ve indirme anlarında eşyaların fotoğrafını çekebilmelidir.
- Şoför, müşteriden bu fotoğraflar karşılığında dijital imza alabilmelidir.

### US-4
Bir Operasyon Sorumlusu olarak, müşteri bilgilerini ve taşıma detaylarını kaydetmek için müşteri ve taşıma detaylarını sisteme girmek istiyorum.
Kabul Kriterleri:
- Sistem, müşteri adı, TC no, telefon, çıkış ve varış adreslerini tutmalıdır.
- Sistem, anlaşılan fiyat, kamyon plakası ve ekip listesini kaydetmelidir.

### US-5
Bir Depo Sorumlusu olarak, depolanan eşyaların detaylı kaydını tutmak için depoya giren eşyaların bilgilerini sisteme girmek istiyorum.
Kabul Kriterleri:
- Depo Sorumlusu, oda numarası, kutu sayısı ve güvenlik mühür numarasını kaydetmelidir.
- Sistem, depolanan eşya için aylık kira bedelini kaydetmelidir.

### US-6
Bir Müşteri olarak, taşıma günü yola çıkış bilgisini almak için ekibe yola çıktığına dair SMS almak istiyorum.
Kabul Kriterleri:
- Taşıma günü sabahı, müşteriye ekip yola çıktığına dair SMS gönderilmelidir.

### US-7
Bir Sistem olarak, depolama sözleşmelerini yönetmek için depolama sözleşmelerini otomatik olarak yenilemek istiyorum.
Kabul Kriterleri:
- Depo sözleşmesi her ay otomatik olarak yenilenmelidir.

### US-8
Bir Muhasebeci olarak, finansal işlemleri yönetmek için sisteme girilen verileri Paraşüt'e aktarmak istiyorum.
Kabul Kriterleri:
- Sistem, fatura bilgilerini Paraşüt entegrasyonu ile muhasebecinin kullanabileceği formatta sunmalıdır.

### US-9
Bir Müşteri olarak, kapora ve iptal koşullarını yönetmek için kapora miktarını ve iptal koşullarını belirlemek istiyorum.
Kabul Kriterleri:
- Kapora miktarı %30 olarak belirlenmelidir.
- Taşınmaya 48 saatten az kala yapılan iptallerde kapora iade edilmemelidir.

### US-10
Bir Operasyon Sorumlusu olarak, depolama ücreti takibini yapmak için depoya giren eşyaların aylık kira ödemelerini takip etmek istiyorum.
Kabul Kriterleri:
- Sistem, depo kirası 2 ay üst üste ödenmediğinde ofise otomatik uyarı göndermelidir.

### US-11
Bir Şoför olarak, işini mobil cihazından yönetmek için internet bağlantısı olmasa bile fotoğraf çekip imza alabilmek ve sonradan yükleyebilmek istiyorum.
Kabul Kriterleri:
- Şoför, internet çekmediği yerlerde fotoğraf ve imza verilerini cihazında kaydedebilmelidir.
- Şoför, internet bağlantısı geldiğinde kaydedilen verileri sisteme yükleyebilmelidir.

### US-12
Bir Şoför olarak, görev kapsamını sınırlı tutmak için sadece kendi atandığı işin adresini ve eşya listesini görebilmek istiyorum.
Kabul Kriterleri:
- Şoför, kendisine atanan iş dışındaki diğer işlerin detaylarını görememelidir.
- Şoför, anlaşma fiyatı gibi hassas ticari bilgileri görmemelidir.

## Gizli Gereksinimler
- **Çoklu Kullanıcı Yetkilendirme ve Rol Bazlı Erişim:** Operasyon Sorumlusu, Eksper, Şoför, Muhasebeci ve Firma Sahibi rollerinin yetki matrisi net tanımlanmalı ve bu roller arası veri erişimi kısıtlanmalıdır. *(Kural: `baseline_serbest`)*
- **Gerçek Zamanlı Konum Takibi Entegrasyonu:** Arvento araç takip sisteminden gelen GPS verileri, sistemde kamyonların anlık konumunu göstermek için entegre edilmelidir. *(Kural: `baseline_serbest`)*
- **Veri Bütünlüğü ve Çift Kayıt Önleme:** Taşıma planlama aşamasında, aynı kamyonun aynı anda iki farklı işe atanmasını önlemek için kilit mekanizmaları (locking mechanism) zorunludur. *(Kural: `baseline_serbest`)*
- **Mobil Veri Senkronizasyonu ve Çevrimdışı Çalışma:** Şoför mobil uygulamasının, düşük bant genişliği veya kesintili ağ koşullarında veri girişi yapabilmesi için sağlam bir yerel depolama ve senkronizasyon mekanizmasına sahip olması gerekir. *(Kural: `baseline_serbest`)*
- **Finansal Entegrasyon Güvenliği:** Paraşüt e-Fatura/e-İrsaliye entegrasyonunda, hassas finansal verilerin güvenliği ve API anahtarlarının yetkisiz erişime karşı korunması kritik öneme sahiptir. *(Kural: `baseline_serbest`)*
- **İş Akışı Otomasyonu ve Bildirim Yönetimi:** Kapora, iptal ve ödeme gecikmesi gibi kritik olaylar için (örneğin 2 ay kira ödemesi) manuel müdahale gerektirmeden otomatik uyarı ve süreç tetiklemeleri sağlanmalıdır. *(Kural: `baseline_serbest`)*
