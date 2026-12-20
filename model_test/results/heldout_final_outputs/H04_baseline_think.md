# H04 — BASELINE_THINK (evden eve nakliyat ve eşya depolama) | 48.08s

- Git: `pre-git` | SHA-256: `ff7cee75fdff` | Story: 9 | Gizli: 6 | Bir Sistem Olarak: 0 | Kalan Totoloji: 0 | Eski Kural Temiz: True

## User Story Listesi

### US-1
Bir Eksper olarak, müşteri taleplerine uygun fiyat teklifi oluşturmak için eşya hacmi, kat sayısı ve asansör ihtiyacı gibi verileri sisteme girebilmek istiyorum.
Kabul Kriterleri:
- Eksper, keşif sırasında eşya hacmi, kat sayısı ve dış cephe asansör durumu bilgilerini girebilmelidir.
- Eksper, bu verilere dayanarak müşteriye fiyat teklifi sunabilmelidir.

### US-2
Bir Operasyon Sorumlusu olarak, nakliyat işlerini doğru kaynaklarla planlamak için kamyon ve ekip ataması yapabilmek istiyorum.
Kabul Kriterleri:
- Operasyon Sorumlusu, aynı kamyonun aynı gün ve saat aralığında ikinci bir işe atanmasını engelleyebilmelidir.
- Operasyon Sorumlusu, kamyon plakası ve ekip listesi bilgilerini işe atayabilmelidir.

### US-3
Bir Müşteri olarak, taşınma hizmetini güvenle satın almak için kapora ödemesi ve iptal koşullarını yönetebilmek istiyorum.
Kabul Kriterleri:
- Müşteri, %30 kapora ödemesi ile işi kesinleştirebilmelidir.
- Müşteri, taşınmaya 48 saatten az kala iptal ederse kapora iadesinin yapılmaması kuralını görebilmelidir.

### US-4
Bir Şoför olarak, taşıma gününde işini eksiksiz tamamlamak için yükleme ve indirme öncesi fotoğraf çekip müşteriden dijital imza alabilmek istiyorum.
Kabul Kriterleri:
- Şoför, yükleme ve indirme anlarında eşyaların fotoğrafını çekebilmelidir.
- Şoför, müşteriden ekranda dijital imza alabilmelidir.

### US-5
Bir Şoför olarak, internet erişimi olmayan bölgelerde görevini sürdürmek için çevrimdışı fotoğraf ve imza kaydı yapabilmek istiyorum.
Kabul Kriterleri:
- Şoför, internet çekmeyen bölgelerde (bodrum/şehirler arası) fotoğraf ve imza kaydını cihazında tutabilmelidir.
- Şoför, internet bağlantısı geldiğinde kayıtlarını sisteme yükebilmelidir.

### US-6
Bir Depo Sorumlusu olarak, depodaki eşyaları güvenle yönetmek için giren eşyaların detaylarını kaydedebilmek istiyorum.
Kabul Kriterleri:
- Depo Sorumlusu, depoya giren eşya için oda numarası, kutu sayısı ve güvenlik mühür numarası girebilmelidir.
- Depo Sorumlusu, aylık kira bedelini ve sözleşme yenileme durumunu takip edebilmelidir.

### US-7
Bir Muhasebeci olarak, finansal işlemleri doğru yönetmek için fatura ve e-irsaliye süreçlerini entegre edebilmek istiyorum.
Kabul Kriterleri:
- Muhasebeci, sistemden e-İrsaliye ve e-Fatura oluşturabilmelidir.
- Muhasebeci, Paraşüt muhasebe yazılımına veri aktarımı yapabilmelidir.

### US-8
Bir Firma Sahibi olarak, iş akışını ve operasyonel durumu izlemek için araç takip ve operasyonel bildirimleri alabilmek istiyorum.
Kabul Kriterleri:
- Firma Sahibi, Arvento araç takip sistemi üzerinden kamyonun anlık konumunu görebilmelidir.
- Firma Sahibi, depo kirası 2 ay üst üste ödenmediğinde otomatik uyarı alabilmelidir.

### US-9
Bir Müşteri olarak, taşıma gününde bilgilendirilmek için ekip yola çıktığında otomatik SMS alabilmek istiyorum.
Kabul Kriterleri:
- Müşteri, taşıma günü ekip yola çıktığında otomatik SMS ile bilgilendirilmeli.
- Müşteri, taşıma öncesi ve sonrası süreçlerde gerekli bildirimleri alabilmelidir.

## Gizli Gereksinimler
- **Veri Bütünlüğü ve Denetlenebilirlik (Audit Trail):** Tüm kritik işlemler (fiyat değişikliği, atama, iptal, imza onayı) kim tarafından, ne zaman yapıldığına dair değiştirilemez bir kayıt tutulmalıdır. *(Kural: `baseline_think_serbest`)*
- **Ölçeklenebilirlik ve Yoğun Dönem Yönetimi:** Yaz dönemi gibi yoğun dönemlerde sistemin performans kaybı yaşamadan yüksek işlem hacmini yönetebilmesi gerekmektedir. *(Kural: `baseline_think_serbest`)*
- **Yetkilendirme ve Erişim Kontrolü (RBAC):** Şoförlerin sadece kendi işine ait verileri görmesi gibi, roller arası veri erişim kısıtlamaları (örneğin, şoförün fiyat görmemesi) kesinlikle uygulanmalıdır. *(Kural: `baseline_think_serbest`)*
- **Entegrasyon Dayanıklılığı:** Arvento, Paraşüt ve e-Fatura gibi harici sistemlerle API bağlantılarında kesinti yaşandığında, verinin kaybolmaması için yedekleme ve hata yönetimi mekanizmaları olmalıdır. *(Kural: `baseline_think_serbest`)*
- **Kullanıcı Deneyimi (UX) ve Eğitim:** Sahadaki operasyonel personel (şoför, eksper) teknik olmayan kullanıcılar olduğu için, mobil arayüzün hızlı, sezgisel ve minimum eğitimle kullanılabilir olması gerekmektedir. *(Kural: `baseline_think_serbest`)*
- **Felaket Kurtarma ve Yedekleme:** Tüm müşteri, operasyon ve finansal verilerin düzenli olarak yedeklenmesi ve olası bir sistem çökmesi durumunda hızlı bir şekilde geri yüklenebilmesi sağlanmalıdır. *(Kural: `baseline_think_serbest`)*
