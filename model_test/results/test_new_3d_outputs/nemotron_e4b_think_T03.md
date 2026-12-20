## User Story Listesi

### US-1
Bir öğrenci olarak, kendi notlarımı ve devamsızlık bilgilerimi görmek istiyorum.
Kabul Kriterleri:
- Öğrenci, sadece kendi notlarını ve devamsızlık bilgilerini görüntüleyebilir.
- Öğrenci, ödevlerini takip edebilir.

### US-2
Bir veli olarak, çocuğumun notlarını ve devamsızlık bilgilerini görmek istiyorum.
Kabul Kriterleri:
- Veli, yalnızca kendi çocuğunun bilgilerini görüntüleyebilir.
- Kardeşleri tek bir hesap üzerinden yönetebilirim.

### US-3
Bir öğretmen olarak, her derste yoklama alabilmek için yoklama kaydı yapabilmek istiyorum.
Kabul Kriterleri:
- Öğretmen, ders bazında yoklama alabilir.
- Sistem, devamsızlık 10 günü geçtiğinde veliye otomatik bildirim göndermelidir.
- Sistem, devamsızlık 20 günü geçtiğinde müdüre otomatik bildirim göndermelidir.

### US-4
Bir öğretmen olarak, dönem notunu hesaplamak için sınav ve performans notlarını girebilmek istiyorum.
Kabul Kriterleri:
- Dönem notu, sınav ortalamasının %70'i ve performans notunun %30'u üzerinden hesaplanır.
- Her dersten yılda iki sınav ve bir performans notu girişi yapılabilir.
- Dönem notu girişi dönem kapanınca kilitlenmeli ve sadece müdür yardımcısı tarafından değiştirilebilmelidir.

### US-5
Bir öğretmen olarak, ödev vermek, öğrenci teslimatlarını almak ve puanlamak için dosya yükleyebilmek istiyorum.
Kabul Kriterleri:
- Öğretmen, ödev için dosya yükleyebilir.
- Öğrenci, ödev teslimatı için dosya yükleyebilir.
- Öğretmen, teslim edilen ödevlere puan verebilir.

### US-6
Bir veli olarak, okuldan duyuruları ve öğretmenimden bireysel mesajları alabilmek istiyorum.
Kabul Kriterleri:
- Sistem, genel duyuruları yayınlayabilmelidir.
- Veli, öğretmenle bireysel mesajlaşma yapabilmelidir.
- Mesai saatleri dışında bildirim gönderimi engellenmelidir.

### US-7
Bir muhasebe görevlisi olarak, yıllık ücreti 10 taksite bölerek tahsilat takibi yapabilmek istiyorum.
Kabul Kriterleri:
- Ödeme planı, her ayın 5'inde 10 taksit olarak otomatik oluşturulmalıdır.
- Kardeş indirimi %10 olarak uygulanabilmelidir.
- Muhasebe, tahsilat durumunu takip edebilmelidir.

### US-8
Bir veli olarak, geciken ödemeler için otomatik hatırlatma alabilmek istiyorum.
Kabul Kriterleri:
- Sistem, ödeme vadesi geçen velilere otomatik hatırlatma göndermelidir.

### US-9
Bir veli olarak, ödeme işlemlerimi iyzico üzerinden gerçekleştirebilmek istiyorum.
Kabul Kriterleri:
- Ödeme entegrasyonu iyzico üzerinden sağlanmalıdır.

### US-10
Bir veli olarak, okuldan gelen bildirimleri SMS ile alabilmek istiyorum.
Kabul Kriterleri:
- Sistem, bildirimler için SMS entegrasyonu sağlamalıdır.

### US-11
Bir idare/sistem yöneticisi olarak, notları MEB e-Okul sistemine aktarabilmek istiyorum.
Kabul Kriterleri:
- Sistem, not verilerini MEB e-Okul formatına uygun olarak dışa aktarabilmelidir.
- Aktarım süreci manuel olarak tetiklenebilir olmalıdır.

### US-12
Bir veli olarak, yoğun dönemlerde (karne günü) sistemin kesintisiz çalışmasını istiyorum.
Kabul Kriterleri:
- Sistem, 450 velinin aynı anda giriş yapabileceği yükü kaldırabilmelidir.
- Sistem, yıl boyunca, özellikle sınav haftalarında kesintisiz erişim sağlamalıdır.

## Gizli Gereksinimler
- **KVKK Uyumu:** Öğrenci ve veli kişisel verileri (isim, kimlik, telefon) KVKK mevzuatına uygun şekilde saklanmalı, şifrelenmeli ve yalnızca yetkili kullanıcılar tarafından erişilebilir olmalıdır. (Gerekçe: Yasal zorunluluk.)
- **Yetkilendirme ve Rol Tabanlı Erişim:** Öğretmen, idare, muhasebe, veli ve öğrenci rolleri arasındaki yetki sınırları net tanımlanmalı ve bu sınırlar sistem tarafından zorunlu kılınmalıdır. (Gerekçe: Güvenlik ve veri bütünlüğü.)
- **Denetim Kaydı (Audit Log):** Not girişi, dönem kilitleme, veri silme veya yetki değişikliği gibi kritik işlemlerin kim tarafından, ne zaman yapıldığı kayıt altına alınmalıdır. (Gerekçe: Hesap verebilirlik ve yasal denetim.)
- **Eşzamanlılık Kontrolü:** Özellikle not girişi veya ödev teslimi gibi kritik verilerde birden fazla kullanıcının aynı anda çakışma yaşamaması için çakışma kontrol mekanizmaları (optimistic/pessimistic locking) kullanılmalıdır. (Gerekçe: Veri bütünlüğü.)
- **Veri Yedekleme ve Kurtarma:** Tüm sistem verileri (notlar, tahsilat, devamsızlık) düzenli ve otomatik olarak yedeklenmeli ve felaket durumunda hızlıca geri yüklenebilmelidir. (Gerekçe: İş sürekliliği.)
- **Çevrimdışı Erişim (Opsiyonel):** Öğretmenlerin ders sırasında internet bağlantısı olmasa bile yoklama alabilmesi için mobil/yerel önbellekleme ve senkronizasyon mekanizması düşünülmelidir. (Gerekçe: Eğitim ortamındaki altyapı sorunlarına karşı dayanıklılık.)