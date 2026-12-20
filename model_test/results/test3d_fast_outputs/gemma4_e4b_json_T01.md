## User Story Listesi

### US-1
Bir Sekreter olarak, Randevu taleplerini yönetmek için Telefon veya web üzerinden gelen randevu taleplerini sisteme girmek istiyorum.
Kabul Kriterleri:
- Randevu, hasta tarafından web sitesinden alınabilir.
- Sekreter, doktorun müsaitliğini kontrol ederek randevu oluşturabilir.

### US-2
Bir Hasta olarak, Randevu alabilmek için Web sitesi üzerinden randevu oluşturmak istiyorum.
Kabul Kriterleri:
- Hasta, kendi randevularını web sitesinden görüntüleyebilir.
- Hasta, web sitesi üzerinden randevusunu iptal edebilir.

### US-3
Bir Sekreter olarak, Randevu hatırlatma sürecini otomatikleştirmek için Randevudan bir gün önce SMS ile hatırlatma göndermek istiyorum.
Kabul Kriterleri:
- Randevu hatırlatması otomatik olarak gönderilmelidir.
- Sistem, randevuya gelmeyen hastaları takip etmelidir.

### US-4
Bir Sekreter olarak, Devamlı gelmeyen hastaları yönetmek için Üç kez randevuya gelmeyen hastadan depozito talep etme uyarısı almak istiyorum.
Kabul Kriterleri:
- Sistem, hastanın 3. randevusuna gelmemesi durumunda uyarı vermelidir.
- Uyarı, sekretere depozito talep etme yetkisi vermelidir.

### US-5
Bir Sekreter olarak, Hasta bilgilerini eksiksiz tutmak için Hasta kaydında ad, soyad, telefon, TC kimlik numarası, alerjiler, kronik hastalıklar ve tedavi geçmişini tutmak istiyorum.
Kabul Kriterleri:
- Hasta kaydı, tüm belirtilen bilgileri içermelidir.
- Sistem, hasta bilgilerini güvenli bir şekilde saklamalıdır.

### US-6
Bir Doktor olarak, Hasta dosyasındaki röntgen görüntülerini görmek için Hasta dosyasından Dentsoft programındaki röntgen görüntüsünü görüntüleyebilmek istiyorum.
Kabul Kriterleri:
- Sistem, Dentsoft ile entegre olmalıdır.
- Doktor, ilgili hastanın röntgen görüntüsüne erişebilmelidir.

### US-7
Bir Sekreter olarak, Randevu sürelerini esnek ayarlamak için Tedavi türüne göre randevu süresini belirlemek ve gerektiğinde uzatmak istiyorum.
Kabul Kriterleri:
- Muayene randevusu varsayılan 15 dakika olmalıdır.
- Doktor, gerektiğinde randevu süresini uzatma yetkisine sahip olmalıdır.

### US-8
Bir Sekreter olarak, Finansal işlemleri yönetmek için Nakit ve kart ödemelerini kaydetmek ve sigortalı hastalar için e-Arşiv fatura kesmek istiyorum.
Kabul Kriterleri:
- Sistem, nakit ve kart ödemelerini kaydetmelidir.
- Sigortalı hastalar için kesilen faturalar e-Arşiv formatında olmalı ve Paraşüt'e aktarılmalıdır.

## Gizli Gereksinimler
- **Rol Bazlı Yetkilendirme:** Doktorlar yalnızca kendi takip ettikleri hastaların dosyalarını görebilmeli; sekreterler ise tüm şubelerin randevu ve hasta bilgilerine erişebilmelidir.
- **Eşzamanlılık ve Çakışma Kontrolü:** Üç şubede aynı anda 10-15 kullanıcının erişimi olacağı için, aynı doktorun aynı saatte farklı şubelerde randevu almasını engelleyecek çakışma kontrol mekanizması zorunludur.
- **Denetim Kaydı (Audit Log):** Tüm kritik işlemler (randevu oluşturma, iptal etme, hasta bilgisi değiştirme) kim tarafından, ne zaman yapıldığı kaydedilmelidir.
- **Veri Bütünlüğü ve Versiyonlama:** Hasta tedavi geçmişi ve röntgen gibi kritik verilerde yapılan her güncelleme, önceki versiyonunu koruyacak şekilde tutulmalıdır.
- **KVKK ve Hassas Veri Güvenliği:** TC kimlik numarası, alerji ve kronik hastalık gibi hassas sağlık verileri en üst düzeyde şifrelenerek saklanmalı ve yetkisiz erişime kapatılmalıdır.
- **Sistem Erişimi ve Güvenliği:** Web sitesine erişim için güçlü kimlik doğrulama mekanizmaları (şifre politikaları vb.) uygulanmalı ve yetkisiz girişler engellenmelidir.
