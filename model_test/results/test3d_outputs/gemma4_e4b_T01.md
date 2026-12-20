Harika. Bir kıdemli yazılım iş analisti olarak, bu transkriptteki tüm açık gereksinimleri yapılandırılmış User Story'lere dönüştüreceğim ve sektör bilgimi kullanarak kritik gizli gereksinimleri belirleyeceğim.

---

## User Story Listesi

### US-1
Bir sekreter olarak, telefon veya WhatsApp üzerinden gelen randevu taleplerini sisteme girebilmek için randevu oluşturma özelliğini kullanmak istiyorum.
Kabul Kriterleri:
- Randevu oluşturulurken hasta bilgileri (Ad, Soyad, Telefon, TC Kimlik No) girilebilmelidir.
- Randevu oluşturulurken ilgili doktor, şube ve randevu tipi seçilebilmelidir.

### US-2
Bir hasta olarak, kliniğin web sitesini kullanarak kendi randevumu kendim oluşturmak istiyorum.
Kabul Kriterleri:
- Hasta, web sitesi üzerinden müsait doktor ve zaman dilimlerini görebilmelidir.
- Hasta, randevu oluşturma sürecini tamamlayıp onay almalıdır.

### US-3
Bir hasta olarak, web sitesini kullanarak mevcut randevılarımı görüntülemek ve iptal etmek istiyorum.
Kabul Kriterleri:
- Hasta, sisteme giriş yaptıktan sonra tüm randevilerini listeleyebilmelidir.
- Hasta, randevu iptali talebindeyken, iptalin en geç 24 saat öncesinden yapılıp yapılamayacağını kontrol edebilmelidir.

### US-4
Bir sekreter olarak, doktorların farklı şubelerdeki çalışma düzenine uygun olarak randevu takvimini yönetmek istiyorum.
Kabul Kriterleri:
- Sekreter, her doktorun hangi şubede ve hangi günlerde çalıştığını sisteme tanımlayabilmelidir.
- Randevu oluşturulurken, doktorun o günkü çalışma şubesi otomatik olarak önerilmelidir.

### US-5
Bir sekreter olarak, farklı tedavi türlerine göre (Muayene, Dolgu, Kanal Tedavisi vb.) randevu sürelerini belirleyebilmek istiyorum.
Kabul Kriterleri:
- Randevu tipi seçildiğinde, ilgili standart süre (örn. Muayene: 15 dk) otomatik olarak atanmalıdır.
- Doktor, gerektiğinde bu standart süreyi manuel olarak uzatabilmelidir.

### US-6
Bir sekreter olarak, randevuya gelmeyen hastalar için otomatik hatırlatma göndermek istiyorum.
Kabul Kriterleri:
- Randevudan bir gün önce hastaya otomatik SMS gönderilmelidir.
- Hasta, bu hatırlatma SMS'ini almalıdır.

### US-7
Bir sekreter olarak, belirli bir sayıda randevuya gelmeyen hastalar için sistemin uyarı vermesini istiyorum.
Kabul Kriterleri:
- Sistem, bir hastanın üç kez randevuya gelmediği durumları tespit etmelidir.
- Sistem, bu durumları sekretere uyarı olarak bildirmelidir.

### US-8
Bir sekreter olarak, randevu sırasında hastanın geçmiş verilerini (Alerjiler, Kronik Hastalıklar, Tedavi Geçmişi) tek bir ekranda görebilmek istiyorum.
Kabul Kriterleri:
- Randevu ekranında, hastanın temel demografik bilgileri ile tıbbi geçmişi yan yana görüntülenebilmelidir.

### US-9
Bir doktor olarak, hastanın mevcut röntgen görüntülerini hasta dosyasından doğrudan görüntüleyebilmek istiyorum.
Kabul Kriterleri:
- Hasta dosyası açıldığında, entegre bir arayüz ile Dentsoft programındaki ilgili röntgen görüntülerine erişilebilmelidir.

### US-10
Bir muhasebe/finans sorumlusu olarak, yapılan ödemeleri (Nakit/Kart) sisteme kaydedebilmek ve sigortalı hastalar için fatura oluşturabilmek istiyorum.
Kabul Kriterleri:
- Ödeme türü (Nakit/Kart) seçilerek ödeme kaydı oluşturulmalıdır.
- Sigortalı hastalar için, sistem ilgili sigorta şirketine uygun fatura formatını oluşturabilmelidir.

### US-11
Bir muhasebe sorumlusu olarak, oluşturulan faturaları Paraşüt muhasebe yazılımına aktarabilmek istiyorum.
Kabul Kriterleri:
- Sistem, oluşturulan faturaları belirlenen API/entegrasyon yoluyla Paraşüt'e aktarabilmelidir.
- Faturalar e-Arşiv formatında oluşturulmalıdır.

### US-12
Bir doktor olarak, yalnızca kendi takip ettiğim hastaların dosyalarını görüntüleyebilmek istiyorum.
Kabul Kriterleri:
- Doktor girişi yapıldığında, sistem varsayılan olarak o doktorun randevularını ve hasta geçmişini filtrelemelidir.

## Gizli Gereksinimler

* **Yetkilendirme ve Rol Tabanlı Erişim (RBAC):** Sekreter, Doktor, Hasta (Web), Yönetici gibi farklı rollerin sistem üzerinde hangi verilere (örneğin, doktor sadece kendi hastasını, sekreter tüm şubeleri) erişebileceği kesin olarak tanımlanmalıdır.
* **Veri Bütünlüğü ve Çakışma Kontrolü:** Aynı anda birden fazla sekreterin aynı doktorun takvimini kullanması durumunda, randevu çakışmalarını (double booking) önlemek için eşzamanlı kullanım kontrol mekanizması zorunludur.
* **KVKK ve Hassas Veri Güvenliği:** TC Kimlik Numarası, Alerjiler ve Kronik Hastalıklar gibi hassas kişisel sağlık verileri (PHI), yetkisiz erişime karşı şifrelenmeli ve sadece gerekli roller tarafından görüntülmelidir.
* **Denetim Kaydı (Audit Log):** Kimin, ne zaman, hangi hastanın dosyasında hangi değişikliği (randevu değişikliği, veri güncellemesi vb.) yaptığını kaydeden detaylı bir denetim izi tutulmalıdır.
* **Sistem Erişilebilirliği ve Performans:** Sabahları 10-15 kullanıcının aynı anda yoğun kullanım yapacağı göz önüne alındığında, sistemin yüksek eşzamanlı yük altında gecikmesiz çalışması gerekmektedir.
* **Veri Bütünlüğü (Röntgen Entegrasyonu):** Dentsoft ile entegrasyon kurulurken, görüntülerin veri bütünlüğünü koruduğundan ve dosya silinmesi durumunda referansın kaybolmadığından emin olunmalıdır.
* **Yedekleme ve Felaket Kurtarma (DR):** Kritik hasta verileri (tedavi geçmişi, alerjiler) düzenli ve güvenli bir şekilde yedeklenmeli ve olası bir sistem çökmesi durumunda hızlıca kurtarılabilmelidir.