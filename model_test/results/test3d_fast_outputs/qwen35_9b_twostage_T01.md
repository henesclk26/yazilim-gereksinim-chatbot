## User Story Listesi

### US-1
Bir sekreter olarak, randevu süresini tedavi türüne göre doğru ayarlamak için muayene, dolgu ve kanal tedavisi için farklı sabit süreler tanımlanabilmeli ve doktorlar gerekirse bu süreyi uzatabilmelidir. istiyorum.
Kabul Kriterleri:
- Muayene randevuları 15 dakika, dolgu randevuları 30 dakika, kanal tedavisi randevuları 60 dakika olarak varsayılan sürelerle oluşturulur.
- Doktorlar kendi takvimlerinde mevcut randevu süresini uzatabilir.

### US-2
Bir sekreter olarak, hastaların gelmemesi durumunda depozito talep edebilmek için sistem, üç kez randevusuna gelmeyen hastalar için sekretere peşin depozito talebi uyarısı vermelidir. istiyorum.
Kabul Kriterleri:
- Hasta üç kez üst üste randevusuna gelmediğinde sistem sekretere otomatik uyarı verir.
- Uyarı mesajında hastanın adı ve depozito talep gerekçesi yer alır.

### US-3
Bir sekreter olarak, hasta dosyasındaki röntgen görüntülerine hızlıca erişmek için hasta dosyasından Dentsoft programında çekilen röntgen görüntüleri doğrudan görüntülenmelidir. istiyorum.
Kabul Kriterleri:
- Dentsoft entegrasyonu ile hasta kaydı açıldığında ilgili röntgen görüntüleri otomatik olarak listelenir.
- Görüntüler Dentsoft'taki gibi tıklanarak detaylı incelenebilir.

### US-4
Bir sekreter olarak, sigortalı hastalar için fatura işlemlerini kolaylaştırmak için anlaşmalı sigortalı hastalar için sistem otomatik olarak sigorta şirketine fatura kesmelidir. istiyorum.
Kabul Kriterleri:
- Sigortalı hasta seçildiğinde ilgili sigorta şirketinin API'si üzerinden fatura oluşturulur ve gönderilir.
- Fatura detayları ekranda görüntülenir.

### US-5
Bir sekreter olarak, muhasebe departmanına doğru finansal kayıtları aktarmak için tüm faturalar ve ödemeler Paraşüt muhasebe programına otomatik olarak aktarılmalıdır. istiyorum.
Kabul Kriterleri:
- Paraşüt entegrasyonu ile oluşturulan faturalar ve ödeme kayıtları otomatik olarak aktarılır.
- Aktarma işlemi başarılı olduğunda sistem onay mesajı verir.

### US-6
Bir sekreter olarak, randevu iptallerini yönetmek için hastalar veya sekreterler randevuları en geç 24 saat öncesine kadar iptal edebilmelidir. istiyorum.
Kabul Kriterleri:
- Randevu tarihinden 24 saatten fazla süre geçmişse iptal butonu sistem tarafından gizlenir.
- 24 saat içinde yapılan iptaller onaylanır ve ilgili şubeye bildirilir.

### US-7
Bir hasta olarak, telefondan kendi randevularını yönetmek için web sitesinden telefon üzerinden randevu alabilmeli, mevcut randevularını görebilmeli ve iptal edebilmelidir. istiyorum.
Kabul Kriterleri:
- Mobil uyumlu web sitesi üzerinden hasta kendi ismiyle giriş yapar.
- Hasta sadece kendi oluşturduğu randevuları listeleyebilir ve iptal edebilir.

### US-8
Bir hasta olarak, randevu hatırlatmalarını almak için bir gün önceden randevusu yaklaşan hastaya SMS gönderilmelidir. istiyorum.
Kabul Kriterleri:
- Randevu tarihinden 1 gün önce hasta telefon numarasına otomatik SMS gönderilir.
- SMS içeriğinde randevu tarihi, saat ve şube bilgisi yer alır.

### US-9
Bir doktor olarak, sadece kendi hastalarını görmek için doktorlar sisteme giriş yaptığında sadece kendi kayıtlı hastalarının dosyalarına erişebilmelidir. istiyorum.
Kabul Kriterleri:
- Doktorun oturum açtığı kullanıcı adı ve yetkisi, görüntülenebilir hasta listesini filtreler.
- Başka bir doktorun hastası listesinde görünmez.

### US-10
Bir sekreter olarak, çoklu şubede aynı anda çalışabilmek için sistem sabah saatlerinde üç şubede toplam 10-15 kişi tarafından aynı anda kullanılabilir şekilde tasarlanmalıdır. istiyorum.
Kabul Kriterleri:
- Sistem 15 kullanıcı eşzamanlı bağlantıya dayalı olarak performans kaybetmeden çalışır.
- Her şubenin kendi randevu takvimi ve sekreter yetkileri ayrı ayrı yönetilir.

### US-11
Bir hasta olarak, hasta bilgilerini sisteme girebilmek için randevu alırken hasta ad soyad, telefon, TC kimlik numarası, alerjiler ve kronik hastalıkları girmelidir. istiyorum.
Kabul Kriterleri:
- Randevu formunda TC kimlik numarası zorunlu alan olarak işaretlenir.
- Alerji ve kronik hastalık bilgileri kaydedilir ve doktor görünümünde listelenir.

### US-12
Bir sekreter olarak, hasta verilerini güvenli bir şekilde tutmak için hasta dosyasında tedavi geçmişi ve röntgen görüntüleri saklanmalıdır. istiyorum.
Kabul Kriterleri:
- Her randevu işlemi hasta geçmişine kronolojik olarak eklenir.
- Röntgen görüntüleri Dentsoft entegrasyonu ile otomatik olarak dosyaya bağlanır.
