# H01 — BASELINE_NOTHINK (özel kreş ve gündüz bakımevi) | 26.35s

- Git: `pre-git` | SHA-256: `eb74c7db74d4` | Story: 8 | Gizli: 6 | Bir Sistem Olarak: 1 | Kalan Totoloji: 0 | Eski Kural Temiz: True

## User Story Listesi

### US-1
Bir öğretmen olarak, çocukların günlük durumunu kaydetmek için çocuğun gelme anında yoklama almak istiyorum.
Kabul Kriterleri:
- Öğretmen, çocuk gelince telefondan yoklama alabilmeli.
- Öğretmen, öğlen yemeği, uyku ve ilaç verilip verilmediğini gün içinde işaretleyebilmeli.

### US-2
Bir veli olarak, çocuğunun günlük aktivitesini takip etmek için uygulama üzerinden çocuğunun günlük günlüğünü ve fotoğraflarını görüntülemek istiyorum.
Kabul Kriterleri:
- Veli, kendi çocuğuna ait günlüğü ve fotoğrafları görebilmeli.
- Fotoğraf paylaşımı sadece ilgili çocuğun velisi tarafından görülmeli, toplu sınıf albümü olmamalı.

### US-3
Bir veli olarak, çocuğunun güvenli teslimatını sağlamak için yetkili listesinde olmayan kişilere çocuğun teslim edilmesini engellemek istiyorum.
Kabul Kriterleri:
- Çocuğun teslim alınabilmesi için veli uygulaması üzerinden onay verilmiş yetkili kişilerin adları ve fotoğrafları kontrol edilmeli.
- Yetkili listesinde olmayan kişilere çocuk teslim edilemez.

### US-4
Bir muhasebe görevlisi olarak, finansal işlemleri yönetmek için aylık kreş aidatı ve servis ücreti ödemelerini takip etmek istiyorum.
Kabul Kriterleri:
- Sistem, aylık kreş aidatı ve isteğe bağlı servis ücretini (5.500 TL) kaydetmeli.
- Geciken velilere otomatik SMS gönderilmeli.

### US-5
Bir muhasebe görevlisi olarak, finansal kayıtları tutmak için ödeme işlemlerini e-Arşiv faturası olarak kesmek istiyorum.
Kabul Kriterleri:
- Kesilen faturalar e-Arşiv formatında olmalı.
- Muhasebe sistemi Logo ile entegre çalışmalı.

### US-6
Bir servis şoförü olarak, servis güzergahını takip etmek için çocuğu alıp bıraktığı anları sisteme bildirmek istiyorum.
Kabul Kriterleri:
- Şoför, çocuğu evden alırken ve kreşe bırakırken telefondan tek tuşla işaretleme yapabilmeli.
- Bu işlem veliye anında bildirim göndermeli.

### US-7
Bir öğretmen olarak, finansal sorumluluktan muaf olmak için sadece kendi sınıfındaki çocukların aidat borç bilgilerini görmesi istiyorum.
Kabul Kriterleri:
- Öğretmenler, kendi sınıfı dışındaki çocukların aidat borçlarını görmemelidir.

### US-8
Bir sistem olarak, yüksek eş zamanlı kullanıcı trafiğini yönetmek için sabah saatlerinde yüksek kullanıcı yükünü sorunsuz karşılamak istiyorum.
Kabul Kriterleri:
- Sabah 08:30-09:00 arasında aynı anda 80 veli sisteme eriştiğinde performans düşüşü yaşanmamalı.

## Gizli Gereksinimler
- **Veri Bütünlüğü ve Tutarlılığı:** Çocukların sağlık bilgileri (kan grubu, alerjiler, kronik rahatsızlıklar) en yüksek güvenlik seviyesinde tutulmalı ve yetkisiz erişime kapatılmalıdır. *(Kural: `baseline_serbest`)*
- **Performans ve Ölçeklenebilirlik:** Kreşin büyümesi (örneğin 85 çocuktan 150 çocuğa çıkması) durumunda sistemin performansını koruyacak mimari kararlar alınmalıdır. *(Kural: `baseline_serbest`)*
- **Mobil Kullanıcı Deneyimi (UX):** Özellikle öğretmenler ve bakıcılar için günlük görevleri yerine getirirken hızlı ve sezgisel bir mobil arayüz sunulmalıdır, karmaşık menülerden kaçınılmalıdır. *(Kural: `baseline_serbest`)*
- **Güvenlik ve Yetkilendirme (RBAC):** Rol tabanlı erişim kontrolü (RBAC) titizlikle uygulanmalı; örneğin, servis şoförünün finansal verilere erişimi kesinlikle olmamalıdır. *(Kural: `baseline_serbest`)*
- **Erişilebilirlik ve Yedeklilik:** Sistem kritik bir hizmet olduğu için, veri kaybını önlemek amacıyla düzenli ve otomatik yedekleme mekanizmaları kurulmalıdır. *(Kural: `baseline_serbest`)*
- **İletişim Güvenilirliği:** Otomatik SMS bildirimlerinin (gecikme, kesinti vb.) güvenilir bir üçüncü parti SMS sağlayıcısı üzerinden yönetilmesi ve bu sağlayıcı ile yedekleme planı yapılması gerekmektedir. *(Kural: `baseline_serbest`)*
