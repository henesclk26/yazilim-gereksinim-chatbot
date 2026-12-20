# Mühürlü Held-Out — Gerçek Kör İnsan Değerlendirme Raporları (R01–R06)

Bu dosyada 3 farklı sektörden (`H01`, `H03`, `H05`) iki farklı sistem çıktısı kol isimleri, kanıt etiketleri ve kural adları tamamen gizlenerek karışık sırada verilmiştir.

**Puanlama Talimatı:**
1. `heldout_human_blind_sheet.csv` dosyasını Excel veya metin editöründe açın.
2. Her satırda ilgili `report_code` (`R01`–`R06`) raporuna bakıp `altin_gereksinim` maddesinin rapordaki User Story'lerde, kabul kriterlerinde veya gizli gereksinimlerde **doğru ve çarpıtılmadan** karşılanıp karşılanmadığını değerlendirin.
3. `karsilandi_0_1` sütununa **1** (karşılandı) veya **0** (eksik / çarpıtılmış) yazın.
4. Bitince şu komutu çalıştırın: `python model_test/score_human_blind.py`

---

## Rapor R01 — özel kreş ve gündüz bakımevi

### User Story Listesi

**US-1:** Bir sınıf öğretmeni olarak, çocukların günlük yoklama işlemlerini hızlıca tamamlamak için mobil cihazından sabah yoklamasını almak istiyorum.
  - KK1: Yoklama işlemi mobil cihaz üzerinden gerçekleştirilir.
  - KK2: Yoklama, sabah 08:30-09:00 saatleri arasında yapılabilir.

**US-2:** Bir sınıf öğretmeni olarak, çocukların günlük sağlık ve bakım takibini sağlamak için gün içi yemek, uyku ve ilaç takibini işaretlemek istiyorum.
  - KK1: Yemek, uyku ve ilaç takibi günlük olarak işaretlenir.
  - KK2: İlaç takibi, çocuğun kronik rahatsızlık verileriyle ilişkilendirilir.

**US-3:** Bir veli olarak, çocuğunun gün içindeki aktivitelerini ve durumunu takip etmek için uygulama üzerinden kendi çocuğunun günlüğünü ve fotoğraflarını görmek istiyorum.
  - KK1: Günlük kayıtlar, velinin kendi çocuğuna özel olarak sunulur.
  - KK2: Fotoğraf paylaşımı, toplu sınıf albümü şeklinde yapılmaz.

**US-4:** Bir veli olarak, çocuğunu teslim alırken yetki sınırlarını korumak için yetkili teslim kişisi kontrolü ve tek seferlik teslim onayı vermek istiyorum.
  - KK1: Teslim alma yetkili kişileri ad ve fotoğraflarıyla kayıtlı olmalıdır.
  - KK2: Teslim alma işlemi veli tarafından tek seferlik onay ile tamamlanır.

**US-5:** Bir servis şoförü olarak, servis güzergahındaki alış ve bırakışları anlık raporlamak için çocuğu alıp bıraktığı anı işaretlemek ve veliye bildirim göndermek istiyorum.
  - KK1: Servis alış/bırakış işlemleri mobil cihazdan yapılabilir.
  - KK2: İşlem tamamlandığında veliye anlık mobil bildirim gönderilir.

**US-6:** Bir muhasebe görevlisi olarak, kreş ve servis ücreti tahsilatlarını yönetmek için aylık aidat ve servis ücreti ödemelerini online veya havale ile almak istiyorum.
  - KK1: Kreş aidatı ve servis ücreti (5.500 TL/ay) ödeme kayıtları tutulur.
  - KK2: Geciken ödemeler için otomatik SMS hatırlatması gönderilir.

**US-7:** Bir muhasebe görevlisi olarak, yasal fatura süreçlerini dijital olarak yönetmek için e-Arşiv fatura kesmek ve Logo muhasebe sistemine aktarmak istiyorum.
  - KK1: Tüm faturalar e-Arşiv formatında kesilir.
  - KK2: Muhasebe verileri Logo muhasebe sistemine entegre edilir.

**US-8:** Bir sınıf öğretmeni olarak, sınıf yönetimi ve öğrenci takibini kolaylaştırmak için sadece atanmış sınıflara ait öğrenci bilgilerini görüntülemek istiyorum.
  - KK1: Öğretmen ve bakıcılar, kendi sınıfları dışındaki çocuklara erişemez.
  - KK2: Öğretmen ve bakıcılar, çocukların finansal borç bilgilerini göremez.

**US-9:** Bir veli olarak, çocuğunun sağlık ve kimlik bilgilerini güvenle kaydetmek için çocuğun ad soyad, TC kimlik no, alerji ve kronik rahatsızlık bilgilerini sisteme girmek istiyorum.
  - KK1: Çocuk verileri (TC, kan grubu, alerji) hassas veri olarak şifrelenir.
  - KK2: Veri girişi, KVKK uyumlu açık rıza mekanizması ile yapılır.

**US-10:** Bir servis şoförü olarak, yüksek yoğunluklu saatlerde sistemin performansını korumak için sabah 08:30-09:00 arası 80 velinin eşzamanlı kullanımını desteklemek istiyorum.
  - KK1: Sistem, sabah 08:30-09:00 saatleri arasında 80 eşzamanlı kullanıcıyı desteklemelidir.
  - KK2: Servis bildirimleri, yoğun saatlerde gecikme yaşamadan ulaşmalıdır.

### Gizli (Örtük) Gereksinimler

- **GR-1 — KVKK ve Hassas Veri Güvenliği:** TC kimlik no, kan grubu, alerji ve kronik rahatsızlık gibi özel nitelikli veriler, KVKK gereği şifrelenerek saklanmalı ve erişimi sıkı denetim altında tutulmalıdır.
- **GR-2 — Rol Bazlı Erişim Kontrolü (RBAC):** Sınıf öğretmenleri ve yardımcı bakıcılar, sadece kendi sınıflarına ait çocuk verilerine erişebilmeli; finansal veya diğer sınıflara ait verilere erişim kesinlikle engellenmelidir.
- **GR-3 — Denetim Kaydı ve İşlem İzlenebilirliği:** Çocuğun teslim alınması, ilaç verilmesi veya yetkili listesi gibi kritik işlemler, kim tarafından, ne zaman ve hangi değerlerle yapıldığı loglanarak değiştirilemez bir kayıt tutulmalıdır.
- **GR-4 — Eşzamanlılık ve Performans Kontrolü:** Sabah yoğun saatlerinde (08:30-09:00) birden fazla velinin aynı anda servis bildirimlerine erişmesi veya yoklama yapması durumunda veri çakışması yaşanmamalıdır.
- **GR-5 — Yasal Belge Saklama ve Muhasebe Entegrasyonu:** Kreş aidatı ve servis ücretlerine ait tüm faturalar e-Arşiv olarak kesilmeli ve yasal mevzuata uygun olarak Logo muhasebe sistemine aktarılmalıdır.
- **GR-6 — Finansal ve Operasyonel Veri Güvenliği:** Kreş aidatı ve servis ücreti gibi finansal kayıtlar ile çocukların günlük sağlık ve fotoğraf kayıtları, veri kaybına karşı düzenli ve otomatik olarak yedeklenmelidir.
- **GR-7 — Fiyat ve Dönem Geçiş Yönetimi:** Kreş aidatı ve servis ücretleri gibi mali verilerde dönemlik (örneğin, aylık veya dönemlik) değişiklikler yapıldığında, geçmiş dönemlere ait faturalar, ödeme kayıtları ve sözleşme bilgileri bozulmadan, ilgili döneme ait versiyonları ile korunmalıdır.

---

## Rapor R02 — özel kreş ve gündüz bakımevi

### User Story Listesi

**US-1:** Bir öğretmen olarak, çocukların günlük durumunu kaydetmek için çocuğun gelme anında yoklama almak istiyorum.
  - KK1: Öğretmen, çocuk gelince telefondan yoklama alabilmeli.
  - KK2: Öğretmen, öğlen yemeği, uyku ve ilaç verilip verilmediğini gün içinde işaretleyebilmeli.

**US-2:** Bir veli olarak, çocuğunun günlük aktivitesini takip etmek için uygulama üzerinden çocuğunun günlük günlüğünü ve fotoğraflarını görüntülemek istiyorum.
  - KK1: Veli, kendi çocuğuna ait günlüğü ve fotoğrafları görebilmeli.
  - KK2: Fotoğraf paylaşımı sadece ilgili çocuğun velisi tarafından görülmeli, toplu sınıf albümü olmamalı.

**US-3:** Bir veli olarak, çocuğunun güvenli teslimatını sağlamak için yetkili listesinde olmayan kişilere çocuğun teslim edilmesini engellemek istiyorum.
  - KK1: Çocuğun teslim alınabilmesi için veli uygulaması üzerinden onay verilmiş yetkili kişilerin adları ve fotoğrafları kontrol edilmeli.
  - KK2: Yetkili listesinde olmayan kişilere çocuk teslim edilemez.

**US-4:** Bir muhasebe görevlisi olarak, finansal işlemleri yönetmek için aylık kreş aidatı ve servis ücreti ödemelerini takip etmek istiyorum.
  - KK1: Sistem, aylık kreş aidatı ve isteğe bağlı servis ücretini (5.500 TL) kaydetmeli.
  - KK2: Geciken velilere otomatik SMS gönderilmeli.

**US-5:** Bir muhasebe görevlisi olarak, finansal kayıtları tutmak için ödeme işlemlerini e-Arşiv faturası olarak kesmek istiyorum.
  - KK1: Kesilen faturalar e-Arşiv formatında olmalı.
  - KK2: Muhasebe sistemi Logo ile entegre çalışmalı.

**US-6:** Bir servis şoförü olarak, servis güzergahını takip etmek için çocuğu alıp bıraktığı anları sisteme bildirmek istiyorum.
  - KK1: Şoför, çocuğu evden alırken ve kreşe bırakırken telefondan tek tuşla işaretleme yapabilmeli.
  - KK2: Bu işlem veliye anında bildirim göndermeli.

**US-7:** Bir öğretmen olarak, finansal sorumluluktan muaf olmak için sadece kendi sınıfındaki çocukların aidat borç bilgilerini görmesi istiyorum.
  - KK1: Öğretmenler, kendi sınıfı dışındaki çocukların aidat borçlarını görmemelidir.

**US-8:** Bir sistem olarak, yüksek eş zamanlı kullanıcı trafiğini yönetmek için sabah saatlerinde yüksek kullanıcı yükünü sorunsuz karşılamak istiyorum.
  - KK1: Sabah 08:30-09:00 arasında aynı anda 80 veli sisteme eriştiğinde performans düşüşü yaşanmamalı.

### Gizli (Örtük) Gereksinimler

- **GR-1 — Veri Bütünlüğü ve Tutarlılığı:** Çocukların sağlık bilgileri (kan grubu, alerjiler, kronik rahatsızlıklar) en yüksek güvenlik seviyesinde tutulmalı ve yetkisiz erişime kapatılmalıdır.
- **GR-2 — Performans ve Ölçeklenebilirlik:** Kreşin büyümesi (örneğin 85 çocuktan 150 çocuğa çıkması) durumunda sistemin performansını koruyacak mimari kararlar alınmalıdır.
- **GR-3 — Mobil Kullanıcı Deneyimi (UX):** Özellikle öğretmenler ve bakıcılar için günlük görevleri yerine getirirken hızlı ve sezgisel bir mobil arayüz sunulmalıdır, karmaşık menülerden kaçınılmalıdır.
- **GR-4 — Güvenlik ve Yetkilendirme (RBAC):** Rol tabanlı erişim kontrolü (RBAC) titizlikle uygulanmalı; örneğin, servis şoförünün finansal verilere erişimi kesinlikle olmamalıdır.
- **GR-5 — Erişilebilirlik ve Yedeklilik:** Sistem kritik bir hizmet olduğu için, veri kaybını önlemek amacıyla düzenli ve otomatik yedekleme mekanizmaları kurulmalıdır.
- **GR-6 — İletişim Güvenilirliği:** Otomatik SMS bildirimlerinin (gecikme, kesinti vb.) güvenilir bir üçüncü parti SMS sağlayıcısı üzerinden yönetilmesi ve bu sağlayıcı ile yedekleme planı yapılması gerekmektedir.

---

## Rapor R03 — özel sürücü kursu

### User Story Listesi

**US-1:** Bir kayıt sekreteri olarak, kursiyer kayıtlarını sisteme işlemek için kursiyer evraklarını tarayarak kayıt açmak istiyorum.
  - KK1: Kayıt açılırken kursiyer ad soyad, TC kimlik no, telefon ve ehliyet sınıfı bilgileri girilir.
  - KK2: Kayıt açılırken kursiyer için taksit planı oluşturulur.

**US-2:** Bir kayıt sekreteri olarak, kursiyer dosyasını eksiksiz oluşturmak için kursiyer dosyasına gerekli tüm belgeleri yüklemek istiyorum.
  - KK1: Kursiyer dosyası; sağlık raporu, adli sicil kaydı ve öğrenim belgesi gibi belgeleri içermelidir.
  - KK2: Sistem, kursiyerin yazılı ve direksiyon sınav haklarını takip etmelidir.

**US-3:** Bir kayıt sekreteri olarak, direksiyon derslerini planlamak için teorik sınavı geçen kursiyer için uygun eğitmen ve araç seçmek istiyorum.
  - KK1: Direksiyon dersi planlanırken aynı araca veya aynı eğitmene aynı saatte birden fazla ders atanamaz.
  - KK2: Direksiyon dersi planlanabilmesi için kursiyerin teorik sınavı geçmiş olması gerekir.

**US-4:** Bir direksiyon eğitmeni olarak, ders takibini gerçekleştirmek için derse katılımını ve çalışılan konuyu işaretlemek istiyorum.
  - KK1: Eğitmen, ders sırasında öğrencinin katılımını sisteme işleyebilmelidir.
  - KK2: Eğitmen, ders sırasında çalışılan konuyu sisteme işaretleyebilmelidir.

**US-5:** Bir kursiyer olarak, ders ve ödeme durumunu takip etmek için mobil web üzerinden ders, sınav ve taksit durumunu görüntülemek istiyorum.
  - KK1: Kursiyer, mobil web tarayıcısı üzerinden sisteme erişebilmelidir.
  - KK2: Kursiyer, kalan ders saatlerini ve ödeme taksit kayıtlarını görüntüleyebilmelidir.

**US-6:** Bir kurs müdürü olarak, kursiyer ders haklarını yönetmek için b sınıfı için zorunlu direksiyon ders saatlerini belirlemek istiyorum.
  - KK1: B sınıfı kursiyerleri için zorunlu direksiyon ders saati 16 olarak belirlenmiştir.
  - KK2: Sistem, zorunlu ders saatine ulaşılmadan kursiyere ehliyet verilmesini engellemelidir.

**US-7:** Bir kursiyer olarak, ders iptali durumunu yönetmek için ders iptali durumunda ders hakkının yanıp yanmadığını kontrol etmek istiyorum.
  - KK1: Direksiyon dersi en geç 24 saat önce iptal edilmezse ders hakkı yanmış olarak kaydedilmelidir.

**US-8:** Bir kursiyer olarak, ders ve sınav hatırlatması almak için ders ve sınav tarihinden bir gün önce otomatik SMS almak istiyorum.
  - KK1: Ders ve sınav tarihinden 1 gün önce kursiyere otomatik SMS gönderilmelidir.
  - KK2: SMS servisi entegrasyonu üzerinden bildirim sağlanmalıdır.

**US-9:** Bir kurs müdürü olarak, MEBBİS ile veri paylaşımı yapmak için MEBBİS sistemine uyumlu kursiyer ve ders listesini aktarmak istiyorum.
  - KK1: Sistem, MEBBİS uyumlu veri aktarımı/entegrasyonu sağlamalıdır.
  - KK2: Aktarımda kursiyer ve ders listesi verileri kullanılmalıdır.

**US-10:** Bir kayıt sekreteri olarak, kursiyer bilgilerini sisteme girmek için kursiyer ad soyad, TC kimlik no, telefon ve ehliyet sınıfı (B/A2/C) bilgilerini kaydetmek istiyorum.
  - KK1: Kursiyer ad soyad, TC kimlik no, telefon ve ehliyet sınıfı (B/A2/C) bilgileri eksiksiz kaydedilmeli.

**US-11:** Bir kayıt sekreteri olarak, ödeme taksitlerini yönetmek için iyzico ödeme sistemi üzerinden kredi kartı taksit tahsilatını gerçekleştirmek istiyorum.
  - KK1: İyzico ödeme sistemi entegrasyonu ile kredi kartı taksit tahsilatı yapılabilmeli.

**US-12:** Bir kayıt sekreteri olarak, planlama tutarlılığını sağlamak için çakışan kaynak atamalarını engellemek istiyorum.
  - KK1: İki sekreter eşzamanlı planlama yaparken aynı araca veya aynı eğitmene aynı saatte ders atanmasını engelleyecek mekanizma çalışmalı.

**US-13:** Bir kursiyer olarak, ders ve taksit durumunu görmek için telefondan kalan ders sayısını ve ödeme taksitlerini görüntülemek istiyorum.
  - KK1: Kursiyer, mobil cihazlar üzerinden kalan ders sayısını ve ödeme taksitlerini görüntüleyebilmeli.

### Gizli (Örtük) Gereksinimler

- **GR-1 — KVKK ve Kişisel Veri Güvenliği:** TC kimlik no, sağlık raporu ve adli sicil kaydı gibi hassas veriler KVKK uyarınca şifrelenerek saklanmalı ve erişimi sıkı denetim altında tutulmalıdır.
- **GR-2 — Rol Bazlı Yetkilendirme (RBAC):** Eğitmenler, sadece kendi öğrencilerine ait ders programlarını görmeli; muhasebe ve ödeme borç bilgilerine erişim yetkisi kesinlikle olmamalıdır.
- **GR-3 — Denetim Kaydı (Audit Log):** Ders iptali veya ders hakkının yanması gibi kritik operasyonel değişiklikler, kim tarafından ve ne zaman yapıldığı bilgisiyle loglanmalıdır.
- **GR-4 — Eşzamanlılık ve Çakışma Kontrolü:** İki sekreterin aynı anda planlama yaparken aynı araca veya aynı eğitmene çakışma yapmasını önlemek için eşzamanlılık kontrol mekanizması kurulmalıdır.
- **GR-5 — Yasal Belge Saklama ve Arşivleme:** MEBBİS entegrasyonu ve muhasebe süreçleri gereği, kursiyer ve ders listesi gibi resmi veriler mevzuat gereği yasal süre boyunca silinemez biçimde arşivlenmelidir.
- **GR-6 — Kimlik Doğrulama, Hesap ve Harici Link Güvenliği:** Kursiyerlerin mobil web üzerinden sisteme erişimi, güvenli oturum yönetimi ve yetkilendirme mekanizmaları ile korunmalıdır.
- **GR-7 — Veri Bütünlüğü ve Felaket Kurtarma:** Sistem, müşteri verilerini (kayıtlar, finansal işlemler, ders/fotoğraf kayıtları) donanım arızası veya veri kaybına karşı düzenli ve otomatik olarak yedeklemeli ve bu yedeklerden hızlı kurtarma (Disaster Recovery) yeteneğine sahip olmalıdır.

---

## Rapor R04 — optik ve gözlük mağazası (2 şubeli + ortak atölye)

### User Story Listesi

**US-1:** Bir optisyen olarak, SGK provizyon bilgisini alarak faturalandırma sürecini hızlandırmak için reçeteyi sisteme kaydetme ve SGK Medula üzerinden provizyon sorgulama istiyorum.
  - KK1: SGK Medula entegrasyonu ile provizyon sorgulaması yapılabilmeli.
  - KK2: Reçete tarihi 10 günü geçmişse sistem optisyeni SGK geçersizliği konusunda uyarmalı.

**US-2:** Bir optisyen olarak, müşteriye uygun çerçeveyi seçip atölye siparişini oluşturmak için çerçeve barkodunu okutarak atölyeye sipariş düşürmek istiyorum.
  - KK1: Çerçeve barkod okuyucu ile sisteme tanımlanmalı.
  - KK2: Standart stok camlar için teslim süresi 2 iş günü olmalı.

**US-3:** Bir mağaza müdürü olarak, satışlarda belirlenen indirim limitini aşan talepleri onaylamak için optisyenin yaptığı indirim taleplerini inceleyip onaylamak istiyorum.
  - KK1: Optisyen çerçevede en fazla yüzde 10 indirim yapabilmeli.
  - KK2: Yüzde 10 üzeri indirimler mağaza müdürü onayı gerektirmeli.

**US-4:** Bir cam kesim teknisyeni olarak, sipariş edilen gözlüğü hazırlayıp müşteriye teslimata hazır hale getirmek için camı kesip montajı tamamladıktan sonra siparişi hazır işaretlemek istiyorum.
  - KK1: Özel üretim progresif camlar için teslim süresi 7 iş günü olmalı.
  - KK2: Atölye teknisyeni yalnızca cam ölçülerini ve çerçeve kodunu görmeli.

**US-5:** Bir optisyen olarak, müşterinin reçete bilgilerini ve göz ölçülerini eksiksiz kaydetmek için müşterinin adını, TC kimlik numarasını ve tüm göz ölçülerini kaydetmek istiyorum.
  - KK1: Müşteri ad soyad, TC kimlik no, telefon, doktor adı ve reçete tarihi kaydedilmeli.
  - KK2: Sağ/sol göz sferik, silindirik, aks ve odak mesafesi (PD) ölçümleri tutulmalı.

**US-6:** Bir mağaza müdürü olarak, şube operasyonlarındaki stok tutarsızlık riskini minimize etmek için iki şube arasındaki çerçeve stok seviyelerini gerçek zamanlı olarak güncellemek istiyorum.
  - KK1: İki şube arasında anlık ortak çerçeve stok düşümü sağlanmalı.
  - KK2: Cumartesi günlerinde iki şubede eşzamanlı kasa ve stok işlemleri takılmadan çalışmalı.

**US-7:** Bir muhasebeci olarak, satış işlemlerini yasal mevzuata uygun şekilde faturalandırmak ve muhasebeleştirmek için e-Arşiv fatura kesip Mikro muhasebe sistemine aktarmak istiyorum.
  - KK1: e-Arşiv fatura kesimi yapılmalı.
  - KK2: Satış kayıtları Mikro muhasebe sistemine aktarılmalı.

**US-8:** Bir optisyen olarak, müşteri memnuniyetini artırmak için gözlük hazır olduğunda müşteriye otomatik bildirim göndermek istiyorum.
  - KK1: Gözlük hazır olduğunda müşteriye otomatik SMS gönderilmeli.
  - KK2: Müşteri kalan ödemeyi yaparak gözlüğü teslim almalı.

**US-9:** Bir optisyen olarak, yasal zorunluluk gereği reçete kayıtlarını güvenli bir şekilde saklamak için gözlük reçetelerini yasal zorunluluk gereği 5 yıl boyunca silinmeden saklamak istiyorum.
  - KK1: Gözlük reçeteleri yasal zorunluluk gereği 5 yıl boyunca silinmeden saklanmalı.
  - KK2: Reçete kayıtları 5 yıl boyunca veri kaybı olmadan saklanmalı.

### Gizli (Örtük) Gereksinimler

- **GR-1 — Kişisel ve Hassas Veri Güvenliği (KVKK):** Müşterinin TC kimlik numarası, sağlık verileri (reçete, ölçümler) ve telefon bilgileri KVKK gereği şifrelenerek saklanmalı ve erişimi sıkı denetim altında tutulmalıdır.
- **GR-2 — Rol Bazlı Erişim Kontrolü (RBAC):** Sistemdeki kullanıcı rolleri (Optisyen, Teknisyen, Müdür, Muhasebeci) arasında veri erişim sınırları kesin olarak ayrıştırılmalıdır. Örneğin, teknisyen satış fiyatı ve TC kimlik no gibi hassas verilere erişemez.
- **GR-3 — Denetim Kaydı (Audit Log) Zorunluluğu:** Fiyat, indirim, reçete kaydı, teslimat ve onay gibi kritik işlemler kim tarafından, ne zaman ve hangi değerden hangi değere değiştirildiğine dair değiştirilemez loglanmalıdır.
- **GR-4 — Eşzamanlılık ve Stok Çakışma Kontrolü:** İki şubede eşzamanlı stok düşümü ve kasa işlemleri yapılırken veri tabanı kilitlemeleri ile çifte rezervasyon veya veri çakışması engellenmelidir.
- **GR-5 — Yasal Belge Saklama ve Arşivleme:** Mevzuat gereği gözlük reçeteleri ve e-Arşiv faturaları, yasal süre boyunca silinmez ve güvenli bir şekilde arşivlenmelidir.
- **GR-6 — Düzenli Yedekleme ve Felaket Kurtarma:** Tüm operasyonel veriler (stok, müşteri, fatura, reçete) donanım arızası veya veri kaybına karşı düzenli ve otomatik olarak yedeklenmelidir.
- **GR-7 — Dış Kullanıcı Erişim Güvenliği:** Müşteri, hasta veya veli gibi dış paydaşların sisteme erişimi (örneğin sipariş takibi veya onay linkleri aracılığıyla) yalnızca tekil, tahmin edilemez tokenlar, SMS/OTP veya güçlü parola politikaları ile korunmalıdır.

---

## Rapor R05 — özel sürücü kursu

### User Story Listesi

**US-1:** Bir Sekreter olarak, kursiyer kaydını sisteme girmek için kursiyer bilgilerini sisteme kaydetmek istiyorum.
  - KK1: Ad, soyad, TC kimlik no, telefon, ehliyet sınıfı, sağlık raporu, adli sicil kaydı, öğrenim belgesi, biyometrik fotoğraf ve yazılı/direksiyon sınav hakları kaydedilebilmeli.
  - KK2: Kursiyer ödeme taksitleri sisteme işlenmeli.

**US-2:** Bir Sekreter olarak, direksiyon ders randevusu oluşturmak için uygun eğitmen ve eğitim aracını seçerek ders randevusu oluşturmak istiyorum.
  - KK1: Öğrenci teorik sınavını geçmeden direksiyon dersi planlanamamalı.
  - KK2: Aynı araca ve aynı eğitmene aynı saatte ikinci ders atanamaz.

**US-3:** Bir Direksiyon Eğitmeni olarak, dersin gerçekleştiğini kaydetmek için ders sırasında öğrencinin geldiğini ve çalıştığı konuyu işaretlemek istiyorum.
  - KK1: Eğitmen, dersin başlangıcını ve bitişini sisteme girebilmeli.
  - KK2: Eğitmen, ders sırasında işlenen konuyu işaretleyebilmeli.

**US-4:** Bir Kursiyer olarak, kendi ders ve sınav programını takip etmek için web arayüzü üzerinden kalan ders sayısını ve ödeme taksitlerini görüntülemek istiyorum.
  - KK1: Kursiyer, kalan direksiyon ders sayısını görebilmeli.
  - KK2: Kursiyer, ödeme taksitlerini görüntüleyebilmeli.

**US-5:** Bir Kurs Müdürü olarak, kursiyer ve ders listesini dış sisteme aktarmak için MEBBİS sistemine uyumlu veri aktarımı gerçekleştirmek istiyorum.
  - KK1: Kursiyer ve ders listesi MEBBİS formatında dışa aktarılabilmeli.
  - KK2: Sistem, MEBBİS entegrasyonuna uygun veri yapısına sahip olmalı.

**US-6:** Bir Kursiyer olarak, ders ve sınav hatırlatması almak için ders ve sınavdan 1 gün önce otomatik SMS almak istiyorum.
  - KK1: Sistem, ders ve sınav tarihinden 1 gün önce kursiyere SMS göndermeli.
  - KK2: SMS gönderimi iyzico entegrasyonu ile tetiklenmeli.

**US-7:** Bir Kursiyer olarak, ders iptali durumunu yönetmek için dersini en geç 24 saat önce iptal etme kuralına uymak istiyorum.
  - KK1: Öğrenci, dersini 24 saat öncesinden iptal etmelidir.
  - KK2: 24 saat içinde iptal edilmeyen ders hakkı yanmış sayılmalıdır.

**US-8:** Bir Kursiyer olarak, direksiyon ders zorunluluğunu tamamlamak için b sınıfı için gerekli direksiyon ders saatini tamamlamak istiyorum.
  - KK1: B sınıfı kursiyerleri için zorunlu direksiyon ders saati 16 saattir.
  - KK2: Sistem, ders tamamlanma durumunu takip etmelidir.

### Gizli (Örtük) Gereksinimler

- **GR-1 — Veri Bütünlüğü ve Çakışma Önleme:** Sistem, aynı anda birden fazla kullanıcı tarafından yapılan ders planlama işlemlerinde veri tutarlılığını sağlamalıdır (Concurrency Control).
- **GR-2 — Yetkilendirme ve Erişim Kontrolü (RBAC):** Eğitmenlerin sadece kendi atandığı dersleri görmesi, muhasebecilerin ise sadece finansal verileri görmesi için katmanlı yetkilendirme mekanizması kurulmalıdır.
- **GR-3 — Performans ve Ölçeklenebilirlik:** Ayda 120 kursiyer gibi mevcut hacmin ötesinde, gelecekteki büyüme potansiyeline uygun bir altyapı mimarisi tasarlanmalıdır.
- **GR-4 — Hata Yönetimi ve Loglama:** Tüm kritik işlemler (kayıt, ders atama, iptal) için detaylı log tutulmalı; sistem hataları anında yöneticiye bildirilmelidir.
- **GR-5 — Güvenlik (API ve İletişim):** MEBBİS gibi harici sistemlerle veri alışverişi yapılırken, tüm API çağrıları güvenli (HTTPS/SSL) olmalı ve kimlik doğrulaması yapılmalıdır.
- **GR-6 — Kullanıcı Deneyimi (UX) ve Mobil Uyumluluk:** Kursiyerlerin mobil cihazlarından kolayca erişebileceği, sezgisel ve mobil uyumlu bir web arayüzü tasarlanmalıdır.

---

## Rapor R06 — optik ve gözlük mağazası (2 şubeli + ortak atölye)

### User Story Listesi

**US-1:** Bir Optisyen olarak, müşteri gözlük reçetesini sisteme girmek için müşteri bilgilerini ve reçete detaylarını kaydetmek istiyorum.
  - KK1: Müşteri adı, soyadı, TC kimlik no, telefon, doktor adı ve reçete tarihi girilebilmeli.
  - KK2: Sağ ve sol göz için sferik, silindirik, aks ve odak mesafesi (PD) değerleri ayrı ayrı kaydedilebilmeli.

**US-2:** Bir Optisyen olarak, SGK provizyonunu sorgulamak için müşteri reçetesi ile SGK Medula optik ekranı üzerinden provizyon sorgulaması yapabilmek istiyorum.
  - KK1: SGK Medula entegrasyonu ile reçete ve provizyon verisi aktarılabilmeli.

**US-3:** Bir Optisyen olarak, siparişi oluşturmak için seçilen çerçeve ve cam bilgilerini sisteme girerek atölyeye sipariş göndermek istiyorum.
  - KK1: Seçilen çerçeve kodu ve cam markası/kaplaması siparişe dahil edilmeli.
  - KK2: Sipariş, atölye sistemine düşürülmelidir.

**US-4:** Bir Atölye Teknisyeni olarak, siparişi tamamlamak için camı kesip çerçeveye takma işlemini gerçekleştirmek istiyorum.
  - KK1: Teknisyen sadece cam ölçülerini ve çerçeve kodunu görmelidir.
  - KK2: İşlem tamamlandığında sipariş durumu 'hazır' olarak işaretlenmelidir.

**US-5:** Bir Müşteri olarak, gözlüğünü teslim almak için gözlük hazır olduğunda otomatik SMS bildirimi almak istiyorum.
  - KK1: Atölye tarafından 'hazır' işaretlendiğinde müşteriye otomatik SMS gönderilmelidir.
  - KK2: Müşteri gelip kalan ödemeyi yapabilmelidir.

**US-6:** Bir Optisyen olarak, stok durumunu kontrol etmek için tüm şubelerin çerçeve stok durumunu anlık olarak görebilmek istiyorum.
  - KK1: Bir şubede satılan çerçeve, diğer şubelerin stoklarında otomatik olarak düşmelidir.
  - KK2: Çerçeve stok takibi Excel yerine sistem üzerinden yapılmalıdır.

**US-7:** Bir Optisyen olarak, indirim uygulamak için seçilen çerçeve üzerinde indirim yapabilmek istiyorum.
  - KK1: Optisyen standart olarak en fazla %10 indirim uygulayabilmelidir.
  - KK2: Bu oranın üstündeki indirimler için mağaza müdürünün onayı alınmalıdır.

**US-8:** Bir Mağaza Müdürü olarak, belirli koşullarda indirim onaylamak için optisyenin uyguladığı %10 üzeri indirim taleplerini onaylayabilmek istiyorum.
  - KK1: İndirim talebi, sistem üzerinden müdür onayı ile onaylanmalıdır.

**US-9:** Bir Optisyen olarak, reçete geçerliliğini kontrol etmek için reçete tarihi üzerinden sistem uyarı alabilmek istiyorum.
  - KK1: Reçete tarihi 10 günü geçmişse sistem optisyeni uyarmalıdır.
  - KK2: Standart teslim süresi 3 iş günü olarak belirlenmelidir.

**US-10:** Bir Sistem olarak, teslimat süresini belirlemek için sipariş türüne göre farklı teslimat süreleri uygulamak istiyorum.
  - KK1: Standart stok camlar için teslimat süresi 2 iş günü olmalıdır.
  - KK2: Özel üretim progresif camlar için teslimat süresi 7 iş günü olmalıdır.

**US-11:** Bir Muhasebeci olarak, finansal kayıt tutmak için satış faturalarını e-Arşiv olarak kesip Mikro sistemine aktarmak istiyorum.
  - KK1: Tüm satışlar için e-Arşiv fatura oluşturulmalıdır.
  - KK2: Oluşturulan faturalar Mikro muhasebe sistemine aktarılmalıdır.

### Gizli (Örtük) Gereksinimler

- **GR-1 — Performans ve Ölçeklenebilirlik:** Cumartesi günleri iki şubede aynı anda yoğunluk yaşansa bile kasa ekranlarında performans düşüşü veya takılma yaşanmamalıdır.
- **GR-2 — Veri Bütünlüğü ve Senkronizasyon:** Şubeler arası stok güncellemeleri (satış/iade) anlık ve tutarlı bir şekilde senkronize edilmelidir.
- **GR-3 — Yasal Uyumluluk (Arşivleme):** Kanunen zorunlu olan gözlük reçeteleri, silinme talebi olsa dahi en az 5 yıl boyunca güvenli bir şekilde saklanmalıdır.
- **GR-4 — Güvenlik ve Yetkilendirme (RBAC):** Atölye teknisyenlerinin, müşteri gizliliğini korumak adına TC kimlik numarası ve satış fiyatı gibi hassas ticari verileri görmesi kesinlikle engellenmelidir.
- **GR-5 — Entegrasyon Güvenilirliği:** SGK Medula entegrasyonunda kesinti veya veri aktarım hatası durumunda, bu durumun ilgili optisyene anlık olarak bildirilmesi gerekir.
- **GR-6 — Kullanıcı Deneyimi (UX) ve Hız:** Optisyenlerin reçete giriş ve sipariş verme süreçleri, mevcut manuel (klasör/Excel) yöntemlerine kıyasla minimum tıklama ve maksimum hızda tamamlanmalıdır.

---
