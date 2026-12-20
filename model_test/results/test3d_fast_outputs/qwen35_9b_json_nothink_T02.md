## User Story Listesi

### US-1
Bir satış temsilcisi olarak, müşteriden gelen talebi hızlıca sisteme almak için telefon veya e-posta ile gelen talep bilgilerini manuel giriş yaparak sevkiyat kaydını oluşturmak istiyorum.
Kabul Kriterleri:
- Kayıt açılırken müşteri adı, adres ve ürün detayları zorunlu alanlardır.
- Talep kaydedildikten sonra sistem otomatik olarak bir takip numarası üretir.

### US-2
Bir operasyon uzmanı olarak, sevkiyatı doğru araç ve şoförle planlamak için kullanılabilir araç havuzundan kapasite ve soğuk zincir gereksinimine uygun birim seçmek istiyorum.
Kabul Kriterleri:
- Sadece o gün çalışma durumu 'aktif' olan şoförler listelenir.
- Soğuk zincir yükü talep edildiğinde sadece frigorifik araçlar önerilir.

### US-3
Bir depocu olarak, yüklemeyi eksiksiz ve hasarsız tamamlamak için barkod okuyucu ile koli girişini yapmak ve durumunu kaydetmek istiyorum.
Kabul Kriterleri:
- Eksik veya hasarlı koli tespit edildiğinde fotoğraf çekimi zorunludur.
- Fotoğraf yüklendiğinde koli durumu 'hasarlı' veya 'eksik' olarak işaretlenir.

### US-4
Bir şoför olarak, yolculuk sürecini mobil cihazdan yönetmek için Android telefon üzerinden yola çıkma ve teslimat tamamlama işlemlerini onaylamak istiyorum.
Kabul Kriterleri:
- İnternet bağlantısı olmayan bölgelerde son işlem kaydedilemez.
- 'Yola Çıktım' butonuna basıldığında araç konumu Mobiliz entegrasyonu ile güncellenir.

### US-5
Bir şoför olarak, teslimatı güvenli bir şekilde tamamlamak için alıcı yoksa tekrar deneme ve iade prosedürünü uygulamak istiyorum.
Kabul Kriterleri:
- Alıcı imza atmadığında şoför en fazla 2 kez daha teslimat denemesi yapabilir.
- İkinci deneme başarısız olursa sistem otomatik olarak 'depoya iade' durumu işaretler.

### US-6
Bir alıcı olarak, teslimatı dijital olarak onaylamak için mobil cihaz üzerinden elektronik imza atarak irsaliyeyi kapatmak istiyorum.
Kabul Kriterleri:
- Elektronik imza atıldığında kâğıt irsaliye süreci sona erer.
- Alıcı, sadece kendi sevkiyatlarını görebilir.

### US-7
Bir satış müdürü olarak, müşteri fiyat politikalarını güncellemek için anlaşmalı müşteriler için özel fiyat listesini düzenlemek istiyorum.
Kabul Kriterleri:
- Fiyat listesi değişikliklerini sadece satış müdürü yapabilir.
- Değişiklikler anında ilgili sevkiyat planlamalarına yansır.

### US-8
Bir muhasebe uzmanı olarak, ay sonu faturalarını otomatik kesmek ve aktarmak için tüm sevkiyat verilerini kullanarak toplu fatura oluşturmak istiyorum.
Kabul Kriterleri:
- Fiyatlandırma kilo, desi ve mesafeye göre hesaplanır.
- Oluşturulan faturalar Mikro muhasebe programına otomatik aktarılır.

### US-9
Bir lojistik yöneticisi olarak, operasyonel verimliliği aylık olarak değerlendirmek için araç başına gelir, gecikmeli teslimat ve hasar oranlarını raporlamak istiyorum.
Kabul Kriterleri:
- Raporlar sadece ofis çalışanları tarafından görüntülenebilir.
- Gecikmeli teslimat oranı %5'in üzerindeyse sistem uyarı verir.

### US-10
Bir sistem yöneticisi olarak, mobil uygulama güvenliğini sağlamak için şoförlerin hesap ve link erişimlerini kontrol etmek istiyorum.
Kabul Kriterleri:
- Şoförler sadece kendi sevkiyatlarını görebilir.
- Hesap güvenliği için şifre değişikliği ve oturum süresi yönetimi yapılır.

## Gizli Gereksinimler
- **KVKK ve Kişisel Veri Güvenliği:** Şoför isimleri, müşteri adresleri ve telefon numaraları KVKK'ya uygun şekilde şifrelenerek saklanmalı ve yetkisiz erişim engellenmelidir.
- **Çevrimdışı Mod (Offline Mode):** Yol güzergâhında internet çekmeyen yerlerde şoförler temel işlemleri (yola çıkma, teslimat onayı) yapabilmeli ve veriler bağlantı sağlandığında otomatik senkronize edilmelidir.
- **Rol Bazlı Yetkilendirme:** Sistemde ofis çalışanları, şoförler ve yöneticiler için ayrı yetki seviyeleri tanımlanmalı; her rol sadece kendi işlevine uygun ekranlara erişmelidir.
- **Denetim Kaydı (Audit Log):** Fiyat listesi değişiklikleri, sevkiyat durum güncellemeleri ve kullanıcı giriş/çıkışları gibi kritik işlemler tarih ve saat bilgisi ile loglanmalıdır.
- **Düzenli Yedekleme:** Sevkiyat, fatura ve müşteri verileri günlük olarak buluta yedeklenerek veri kaybı riski minimize edilmelidir.
- **Yıl Sonu Devri ve Arşivleme:** Sistem yıl sonu raporlamaları için geçmiş verileri arşivleyebilmeli ve yeni yıla geçişte aktif veriler kesintisiz çalışabilmelidir.
