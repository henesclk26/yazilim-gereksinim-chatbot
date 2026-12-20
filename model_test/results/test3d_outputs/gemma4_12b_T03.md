## User Story Listesi

### US-1
Bir öğretmen olarak, her ders sonunda öğrencilerin devam durumunu hızlıca işaretleyebilmek için dijital yoklama alabilmek istiyorum.
Kabul Kriterleri:
- Öğretmen, sınıf listesi üzerinden öğrencilerin "Var/Yok" durumunu seçebilmelidir.
- Yoklama alındığında sistem otomatik olarak devamsızlık gün sayısını hesaplamalıdır.

### US-2
Bir sistem yöneticisi olarak, devamsızlık takibini otomatize etmek için belirli gün sayısına göre otomatik bildirim tetiklemek istiyorum.
Kabul Kriterleri:
- Öğrencinin devamsızlığı 10 günü geçtiğinde veliye otomatik SMS/Bildirim gönderilmelidir.
- Öğrencinin devamsızlığı 20 günü geçtiğinde okul müdürüne otomatik bildirim gönderilmelidir.

### US-3
Bir öğretmen olarak, sınav ve performans sonuçlarını sisteme girip dönem sonu notlarını otomatik hesaplatmak istiyorum.
Kabul Kriterleri:
- Sistem; sınav ortalamasının %70'i ve performans notunun %30'u formülüne göre dönem notunu hesaplamalıdır.
- Dönem kapandıktan sonra not girişi öğretmenler için kilitlenmeli, sadece müdür yardımcısı yetkisiyle düzenleme yapılabilmelidir.

### US-4
Bir öğretmen olarak, öğrencilere ödev tanımlayıp dosyalarını yükleyebilmek ve puanlayabilmek istiyorum.
Kabul Kriterleri:
- Öğretmen ödev açıklaması ekleyip dosya (PDF, Görsel vb.) yükleyebilmelidir.
- Öğrenci ödevini sisteme yükleyebilmelidir.
- Öğretmen, yüklenen ödevi inceleyip puan verebilmelidir.

### US-5
Bir veli olarak, çocuğumun notlarını, devamsızlık durumunu ve ödevlerini takip edebilmek için kişiselleştirilmiş bir panel görmek istiyorum.
Kabul Kriterleri:
- Veli, sadece kendi çocuğuna ait verileri görebilmelidir.
- Birden fazla çocuğu olan veliler, tek bir hesap üzerinden tüm çocuklarının verilerine erişebilmelidir.

### US-6
Bir veli olarak, öğretmenle iletişim kurarken özel hayatımı korumak için mesai saatleri dışında bildirim almamak istiyorum.
Kabul Kriterleri:
- Veli ve öğretmen arasında mesajlaşma özelliği bulunmalıdır.
- Mesai saatleri dışında gönderilen mesajlar için veliye anlık bildirim (push notification) gitmemelidir.

### US-7
Bir muhasebe görevlisi olarak, öğrenci ödemelerini takip etmek ve kardeş indirimlerini otomatik hesaplamak istiyorum.
Kabul Kriterleri:
- Yıllık ücret 10 taksit olacak şekilde sisteme tanımlanmalıdır.
- Aynı veliye ait birden fazla öğrenci varsa %10 kardeş indirimi otomatik uygulanmalıdır.
- Ödemesi geciken velilere sistem tarafından otomatik hatırlatma mesajı gönderilmelidir.

### US-8
Bir idareci olarak, okul duyurularını tüm velilere ve öğrencilere tek bir noktadan iletmek istiyorum.
Kabul Kriterleri:
- İdare paneli üzerinden genel duyuru yayınlanabilmelidir.
- Yayınlanan duyurular tüm kullanıcıların (veli/öğrenci) ana sayfasında görünmelidir.

### US-9
Bir muhasebe görevlisi olarak, ödeme süreçlerini manuel takip etmek yerine güvenli bir ödeme altyapısı kullanmak istiyorum.
Kabul Kriterleri:
- Sistem iyzico ödeme geçidi ile entegre çalışmalıdır.
- Ödeme başarılı olduğunda muhasebe ekranında otomatik olarak "Ödendi" statüsüne geçmelidir.

### US-10
Bir idareci olarak, sınav sonuçlarını manuel veri girişinden kurtarmak için e-Okul sistemine veri aktarımı yapmak istiyorum.
Kabul Kriterleri:
- Sistem, MEB e-Okul formatına uygun veri dışa aktarımı (Excel veya doğrudan API varsa entegrasyon) sağlamalıdır.

## Gizli Gereksinimler
- **KVKK ve Veri Güvenliği:** Öğrenci ve veli kişisel verileri (TCKN, telefon, adres) KVKK mevzuatına uygun şekilde şifrelenerek saklanmalı ve sadece yetkili roller (İdare, Muhasebe, Öğretmen) tarafından erişilebilir olmalıdır.
- **Rol Bazlı Yetkilendirme (RBAC):** Öğrenciler sadece kendi verilerini, öğretmenler sadece kendi sınıflarını, muhasebe sadece finansal verileri görebilecek şekilde sıkı bir yetkilendirme mimarisi kurulmalıdır.
- **Yüksek Eşzamanlılık (Concurrency):** Karne dönemi gibi yoğun zamanlarda 450+ velinin aynı anda sisteme yüklenmesine karşı sistemin ölçeklenebilir (Auto-scaling) olması ve çökmemesi gerekir.
- **Denetim Kaydı (Audit Log):** Not değişiklikleri ve finansal işlemler gibi kritik veriler üzerinde kimin, ne zaman, hangi veriyi değiştirdiğine dair sistem tarafından otomatik kayıt tutulmalıdır.
- **Veri Arşivleme:** Geçmiş yıllara ait notlar ve ödev dosyaları sistem performansını etkilememesi için arşivlenmeli, ancak ihtiyaç halinde sorgulanabilir durumda tutulmalıdır.
- **Çevrimdışı Çalışma/Senkronizasyon:** Öğretmenlerin internetin zayıf olduğu sınıflarda yoklama alabilmesi için basit bir çevrimdışı kayıt ve internet geldiğinde senkronizasyon özelliği değerlendirilmelidir.