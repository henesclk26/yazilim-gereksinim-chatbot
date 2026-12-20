## User Story Listesi

### US-1
Bir öğretmen olarak, derste öğrenci sayısını hızlıca kaydetmek için sınıf listesindeki öğrencilerin durumunu tek tıkla işaretleyip dersten sonra yoklama listesini oluşturmak istiyorum.
Kabul Kriterleri:
- Yoklama işlemi en fazla 10 saniye içinde tamamlanabilir.
- Her ders için maksimum 30 öğrenci kayıt edilebilir.
- Yoklama listesi otomatik olarak veritabanına anında kaydedilir.

### US-2
Bir veli olarak, çocuğunun devamsızlık durumunu takip etmek için 10 günlük devamsızlığa ulaşınca SMS ile otomatik uyarı almak istiyorum.
Kabul Kriterleri:
- Devamsızlık 10. günün başında SMS gönderilir.
- SMS sadece veliye, öğretmen veya müdür gönderilmez.
- Sistemde maksimum 2 farklı telefon numarası kaydedilebilir.

### US-3
Bir müdür yardımcısı olarak, öğrencinin dönem notunu güncellemek için dönem kapanışından sonra sınav ortalaması ve performans notunu birleştirebilme istiyorum.
Kabul Kriterleri:
- Dönem kapanışına kadar sadece müdür yardımcısı not değiştirebilir.
- Dönem notu = (Sınav Ortalaması * 0.7) + (Performans Notu * 0.3) formülü ile hesaplanır.
- Not değişikliği yapabilmek için öğrencinin sınıfında en az 2 yıl okuma yetkisi olmalıdır.

### US-4
Bir öğrenci olarak, teslim ettiği ödev durumunu görmek için ödev dosyalarını ve puanlarını kendi hesabından görüntüleyebilmek istiyorum.
Kabul Kriterleri:
- Öğrenci sadece kendi adına kayıtlı ödevleri görebilir.
- Dosya yükleme işlemi maksimum 50 MB boyutunda olabilir.
- Ödev teslim tarihi geçtikten sonra puanlama otomatik olarak 'gecikmiş' olarak işaretlenir.

### US-5
Bir veli olarak, okul duyurularını ve mesajlarını takip etmek için öğretmenle özel yazışma başlatıp mesai saatleri dışında bildirim almamak istiyorum.
Kabul Kriterleri:
- Mesajlaşma sistemi 08:00 - 17:00 arasında aktif çalışır.
- Duyurular okulun genel hesabından yayınlanır ve tüm velilere gönderilir.
- Öğretmen ile veli arasındaki mesaj sayısı günlük olarak maksimum 50'yi geçemez.

### US-6
Bir muhasebe olarak, velilerin taksitlerini takip etmek ve tahsilatı kontrol etmek için yıllık ücreti 10 taksite bölüp her ayın 5'inde otomatik hatırlatma göndermek istiyorum.
Kabul Kriterleri:
- Taksitler her ayın 5. günü saat 09:00'da başlar.
- Kardeş indirimi sadece aynı sınıfta okuyan ve en az 2 kardeş olan velilere uygulanır.
- Geciken ödeme için hatırlatma ilk günün 3. günü SMS ile, 7. günü e-posta ile gönderilir.

### US-7
Bir sistem yöneticisi olarak, MEB e-Okul verilerini manuel girmeden aktarmak için okul içi not ve devamsızlık kayıtlarını otomatik olarak MEB e-Okul'a göndermek istiyorum.
Kabul Kriterleri:
- Aktarım işlemi her gün 18:00'da otomatik başlatılır.
- MEB e-Okul API'sine bağlanma başarısız olursa sistem uyarı verir ve manuel giriş yapmayı önerir.
- Aktarılan verilerde öğrenci kimlik numarası ile tekil birleştirme yapılır.

### US-8
Bir veli olarak, karne gününde tüm bilgileri tek seferde görüntülemek için 450 velinin aynı anda sisteme giriş yapmasını destekleyebilmek istiyorum.
Kabul Kriterleri:
- Karne günü (1. haftanın 2. günü) sistem maksimum 500 kullanıcıyı aynı anda desteklemelidir.
- Giriş sırasında herhangi bir işlem gecikmesi 2 saniyeden uzun sürmemelidir.
- Sistem, karne gününde kesintisiz çalışmalı ve veri kaybı olmamalıdır.

### US-9
Bir veli olarak, sadece kendi çocuğunun bilgilerini görmemek için güvenlik sağlamak için velilerin sadece kendi kaydındaki öğrenciye erişim sağlaması istiyorum.
Kabul Kriterleri:
- Veliler tek bir hesapla birden fazla kardeşi görebilir ancak her kardeşin ayrı notları ve durumları görünür.
- Yanlış bir öğrenciye erişmeye çalışıldığında sistem 'Yetki Yok' hatası verir.
- Kardeşler tek hesapta giriş yapamaz, her biri için ayrı kullanıcı adı ve şifre gereklidir.

### US-10
Bir sistem yöneticisi olarak, yıl sonu devri sırasında verileri korumak için veritabanını düzenli olarak yedekleyip eski yılın verilerini arşivlemek istiyorum.
Kabul Kriterleri:
- Yedekleme işlemi her hafta Cuma günü saat 02:00'da otomatik yapılır.
- Eski yıl verileri en az 1 yıl boyunca güvenli bir şekilde saklanmalıdır.
- Veritabanı yedeklemesi başarısız olursa sistem 5 dakika içinde tekrar denemeyi başlatır.

### US-11
Bir veli olarak, sistem dışındaki durumlarda erişim sağlamak için internet bağlantısı olmayan durumlarda temel işlemleri yapabilmek istiyorum.
Kabul Kriterleri:
- Sistem çevrimdışı modda çalışırken en az 100 işlemi kaydedebilmelidir.
- İnternet bağlantısı geri geldiğinde sistemde tutulan veriler otomatik olarak senkronize edilir.
- Çevrimdışı modda kullanıcılar sadece okuma/yazma işlemlerini yapabilir, silme veya düzenleme işlemi yapılamaz.

## Gizli Gereksinimler
- **KVKK ve Kişisel Veri Güvenliği:** Öğrenci, veli ve öğretmen isimleri, kimlik numaraları, adresler ve telefon numaraları KVKK'ya uygun şekilde şifrelenerek saklanmalı ve yalnızca yetkili kullanıcılar görebilmelidir.
- **Rol Bazlı Yetkilendirme:** Sistemde her kullanıcı için kesin rol tanımları (öğretmen, veli, müdür, öğrenci) oluşturulmalı ve yetkiler bu roller üzerinden otomatik olarak yönetilmelidir.
- **Denetim Kaydı (Audit Log):** Tüm kullanıcı işlemleri (not değişikliği, ödev silme, ücret tahsilatı) sistemde zaman damgasıyla birlikte kaydedilmeli ve değişiklikler geriye dönük olarak izlenebilmelidir.
- **Eşzamanlılık ve Çakışma Kontrolü:** Karne gününde veya sınav haftalarında birden fazla kullanıcı aynı anda kritik bir kaydı (ör. not değişikliği) düzenlemeye çalıştığında sistem çakışmayı algılayıp işlemi bloke etmelidir.
- **Hesap ve Link Güvenliği:** Tüm kullanıcılar için iki faktörlü kimlik doğrulama (2FA) zorunluluğu getirilmeli ve şifreler en az 8 karakterden oluşmalı, her 90 günde bir değiştirilmelidir.
- **Versiyonlama ve Güncelleme Yönetimi:** Sistemde yeni özellikler eklenirken mevcut veriler bozulmadan güncellenmeli ve eski versiyonlar yedek olarak saklanarak geri dönüş imkanı sağlanmalıdır.
