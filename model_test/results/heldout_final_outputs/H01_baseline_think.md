# H01 — BASELINE_THINK (özel kreş ve gündüz bakımevi) | 46.15s

- Git: `pre-git` | SHA-256: `ff7cee75fdff` | Story: 10 | Gizli: 6 | Bir Sistem Olarak: 2 | Kalan Totoloji: 0 | Eski Kural Temiz: True

## User Story Listesi

### US-1
Bir Öğretmen olarak, çocukların günlük yoklamasını yapmak için telefondan yoklama kaydı almak istiyorum.
Kabul Kriterleri:
- Çocuk gelince yoklama alınır.
- Yoklama kaydı gün içinde tutulur.

### US-2
Bir Öğretmen olarak, çocuğun günlük sağlık ve aktivite durumunu kaydetmek için yemek, uyku, ilaç gibi durumları işaretlemek istiyorum.
Kabul Kriterleri:
- Öğlen yemeği, uyku ve ilaç verilip verilmediği işaretlenir.
- Gün içinde bu durumlar kaydedilir.

### US-3
Bir Veli olarak, kendi çocuğunun güncel durumunu takip etmek için uygulamadan çocuğun günlük günlüğünü ve fotoğraflarını görmek istiyorum.
Kabul Kriterleri:
- Veli, kendi çocuğunun günlüğünü görebilir.
- Günlük fotoğraflar veli tarafından görüntülenebilir.

### US-4
Bir Sistem olarak, çocukların temel ve hassas bilgilerini güvenle saklamak için çocuğun kimlik, sağlık ve alerji bilgilerini kaydetmek istiyorum.
Kabul Kriterleri:
- Çocuğun adı, soyadı, TC kimlik numarası ve doğum tarihi kayıtlı olmalıdır.
- Kan grubu, gıda/ilaç alerjileri ve kronik rahatsızlık bilgileri tutulmalıdır.

### US-5
Bir Veli olarak, çocuğunu güvenli bir şekilde teslim etmek için yetkili kişilerin listesini yönetmek ve teslimat onayı vermek istiyorum.
Kabul Kriterleri:
- Çocuğu teslim alabilecek yetkili kişilerin adları ve fotoğrafları kayıtlı olmalıdır.
- Yetkili listesinde olmayan kişilere teslimat için veli onayı zorunludur.

### US-6
Bir Muhasebe Görevlisi olarak, kurumun finansal işlemlerini yönetmek için aidat ve servis ücretlerini takip etmek ve faturalandırmak istiyorum.
Kabul Kriterleri:
- Aylık kreş aidatı ve isteğe bağlı servis ücreti (5.500 TL) yönetilir.
- Faturalar e-Arşiv olarak kesilir ve Logo sistemine aktarılır.

### US-7
Bir Veli olarak, ödeme takibini sürdürmek için ödeme yaparken otomatik hatırlatma almak istiyorum.
Kabul Kriterleri:
- Ödeme kredi kartı veya havale ile yapılabilir.
- Geciken veliye otomatik SMS gönderilir.

### US-8
Bir Servis Şoförü olarak, servis rotasını doğru takip etmek için çocuğu alıp bıraktığı anı işaretlemek ve bildirim göndermek istiyorum.
Kabul Kriterleri:
- Şoför, çocuk evden alınırken ve kreşe bırakılırken tek tuşla işaretleme yapar.
- İşaretleme yapıldığında veliye anında bildirim gider.

### US-9
Bir Öğretmen olarak, finansal bilgileri yetki sınırları içinde görmek için sadece kendi sınıfındaki çocukların aidat borcunu görüntülemek istiyorum.
Kabul Kriterleri:
- Öğretmenler ve yardımcı bakıcılar, sadece kendi sınıflarındaki borçları görür.
- Diğer sınıfların finansal verilerine erişim engellenir.

### US-10
Bir Sistem olarak, kullanıcı deneyimini yüksek tutmak için yoğun kullanıcı trafiğini sorunsuz yönetmek istiyorum.
Kabul Kriterleri:
- Sabah 08:30-09:00 saatleri arasında 80 veli aynı anda sisteme girse de performans düşmemelidir.
- Sistem, 85 çocuk ve 4 sınıf gibi mevcut kapasiteyi sorunsuz yönetmelidir.

## Gizli Gereksinimler
- **KVKK ve Hassas Veri Güvenliği:** TC kimlik numarası, kan grubu ve sağlık bilgileri gibi hassas veriler en üst düzey şifreleme ve erişim kısıtlamaları ile korunmalıdır. *(Kural: `baseline_think_serbest`)*
- **Denetim ve İzlenebilirlik (Audit Trail):** Kim, ne zaman, hangi işlemi (örneğin, ilacın verilmesi, yoklama yapılması, teslimat onayı) gerçekleştirdiğine dair detaylı ve değiştirilemez bir kayıt tutulmalıdır. *(Kural: `baseline_think_serbest`)*
- **Kullanıcı Dostu Arayüz (UX):** Teknolojik altyapısı zayıf olabilecek öğretmenler ve bakıcılar için günlük iş akışları (yoklama, loglama) minimum tıklama ile tamamlanabilir olmalıdır. *(Kural: `baseline_think_serbest`)*
- **Çevrimdışı Çalışma Yeteneği:** İnternet bağlantısının kesildiği durumlarda bile öğretmenlerin yoklama ve günlük loglama işlemlerini yapabilmesi ve bağlantı geldiğinde senkronize edebilmesi gerekmektedir. *(Kural: `baseline_think_serbest`)*
- **Ölçeklenebilirlik:** Mevcut 85 çocuk kapasitesinin ötesinde, kurumun gelecekteki büyüme potansiyelini (örneğin 200+ çocuk) destekleyecek mimari bir yapıya sahip olması gerekir. *(Kural: `baseline_think_serbest`)*
- **Bildirim Güvenilirliği:** Servis bildirimleri ve ödeme hatırlatmaları gibi kritik bildirimlerin, SMS veya uygulama içi bildirimler aracılığıyla %99.9 başarı oranıyla velilere ulaşması sağlanmalıdır. *(Kural: `baseline_think_serbest`)*
