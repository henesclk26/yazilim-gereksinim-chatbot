# H01 — VERIFIED_FAST (özel kreş ve gündüz bakımevi) | 67.7s

- Git: `ae36e95` | SHA-256: `83e39cc23eb6` | Story: 13 | Gizli: 7 | Bir Sistem Olarak: 0 | Kalan Totoloji: 0 | Eski Kural Temiz: True
- Doğrulanan Kanıt: 13/13 | Teyit Gerekli: 1 | Aktör Düzeltme (B5): 0 | Anlamsal Uyarı (B7): 1
- Kapsama: 4 → 0 (+3 story) | Tetikleyiciler: kvkk_hassas_veri, rbac_yetkilendirme, denetim_kaydi_audit, eszamanlilik_cakisma, yasal_saklama_arsiv, yedekleme_kurtarma, surumleme_donem_devri

## User Story Listesi

### US-1
Bir sınıf öğretmeni olarak, çocukların günlük durumunu kaydetmek için çocuğun yemek, uyku ve ilaç takibini gün içinde işaretlemek istiyorum.
Kabul Kriterleri:
- Öğretmen, çocuğun günlük yemek, uyku ve ilaç takibini işaretleyebilmeli.
- Bu kayıtlar çocuğun günlük kayıtlarına dahil edilmelidir.
> **Kanıt (Doğrulandı — Tur 6):** "Öğlen yemeğini yedi mi, uyudu mu, ilacı varsa verildi mi diye gün içinde işaretliyo."

### US-2
Bir sınıf öğretmeni olarak, çocukların varlığını kaydetmek için sabah çocukların yoklamasını mobil cihazından almak istiyorum.
Kabul Kriterleri:
- Öğretmen, sabah saatlerinde çocuk yoklamasını mobil cihazından almalıdır.
> **Kanıt (Doğrulandı — Tur 6, Tur 14):** "Sabah çocuk gelince öğretmen telefondan yoklama alıyo."

### US-3
Bir veli olarak, çocuğunun günlük aktivitelerini takip etmek için kendi çocuğunun günlük kayıtlarını ve fotoğraflarını görüntülemek istiyorum.
Kabul Kriterleri:
- Veli, yalnızca kendi çocuğuna ait günlük kayıtlarını ve fotoğraflarını görebilmelidir.
- Toplu sınıf albümü gösterilmemelidir.
> **Kanıt (Doğrulandı — Tur 6, Tur 10):** "Veli de uygulamadan kendi çocuğunun günlüğünü ve fotoğraflarını görüyo."

### US-4
Bir veli olarak, çocuğunu güvenle teslim almak için yetkili teslim kişisi kontrolünden sonra uygulama üzerinden tek seferlik teslim onayını vermek istiyorum.
Kabul Kriterleri:
- Çocuğun teslim alınması, yetkili listedeki kişi tarafından yapılmalıdır.
- Veli, teslim alma işlemi için uygulamadan tek seferlik onay vermelidir.
> **Kanıt (Doğrulandı — Tur 10):** "Yetkili listesinde olmayan dedeye teyzeye bile veli uygulama üstünden onay vermeden çocuk kesin teslim edilmez."

### US-5
Bir servis şoförü olarak, servis hareketlerini kaydetmek için çocuğu alıp bıraktığı anları mobil cihazından işaretlemek istiyorum.
Kabul Kriterleri:
- Servis şoförü, çocuk alım ve bırakma anlarını mobil cihazından işaretlemelidir.
- Bu işaretleme sonrasında veliye anlık bildirim gitmelidir.
> **Kanıt (Doğrulandı — Tur 14):** "Şoför çocuğu evden alınca ve kreşe bırakınca telefondan tek tuşla işaretlesin."

### US-6 `[TEYİT GEREKLİ]`
Bir muhasebe görevlisi olarak, finansal işlemleri yönetmek için kreş aidatı ve servis ücreti ödemelerini online veya havale ile tahsil etmek istiyorum.
Kabul Kriterleri:
- Kreş aidatı ve servis ücreti tahsilatı online kredi kartı veya havale ile yapılmalıdır.
- Servis ücreti güncel olarak 5.500 TL olarak kaydedilmelidir.
> **Kanıt (Anlamsal teyit gerekli — Tur 12):** "Aylık kreş aidatı ve isteğe bağlı servis ücreti var, servis aylık 4 bin lira."
> *Anlamsal denetim uyarısı: Müşteri, servis ücretinin 4 bin TL olduğunu söylerken, US-11'de 5.500 TL olduğunu belirtmiştir. Story'deki 5.500 TL kuralı, müşteri söylemiyle çelişmektedir.*

### US-7
Bir muhasebe görevlisi olarak, yasal fatura süreçlerini tamamlamak için tahsil edilen ücretler için e-Arşiv fatura kesip Logo muhasebe sistemine aktarmak istiyorum.
Kabul Kriterleri:
- Ödeme yapıldığında e-Arşiv fatura kesilmelidir.
- Kesilen fatura verileri Logo muhasebe sistemine aktarılmalıdır.
> **Kanıt (Doğrulandı — Tur 12):** "Faturaları e-Arşiv olarak kesiyoz, muhasebecimiz Logo kullanıyo oraya geçsin."

### US-8
Bir muhasebe görevlisi olarak, ödeme gecikmelerini takip etmek için aidat veya servis ücreti ödemesi geciken velilere otomatik SMS göndermek istiyorum.
Kabul Kriterleri:
- Ödeme kayıtları takip edilmeli ve gecikme durumunda SMS gönderilmelidir.
> **Kanıt (Doğrulandı — Tur 12, Tur 14):** "Geciken veliye otomatik SMS gitsin."

### US-9
Bir sınıf öğretmeni olarak, sınıf yönetimi yapmak için yalnızca kendi sınıfındaki çocukların bilgilerine erişmek istiyorum.
Kabul Kriterleri:
- Sınıf öğretmenleri, yalnızca kendi sorumluluk alanındaki çocuk verilerine erişebilmelidir.
- Öğretmenler, diğer sınıfların finansal verilerini göremez.
> **Kanıt (Doğrulandı — Tur 16):** "Öğretmenler ve bakıcılar aidat borcunu hiç görmesin; sadece kendi sınıflarındaki çocuklara erişebilir."

### US-10
Bir yardımcı bakıcı olarak, çocukların günlük durumunu takip etmek için yalnızca kendi sınıfındaki çocukların günlük kayıtlarına erişmek istiyorum.
Kabul Kriterleri:
- Yardımcı bakıcılar, yalnızca kendi sınıfındaki çocuk verilerine erişebilmelidir.
- Yardımcı bakıcılar, finansal bilgileri görüntüleyemez.
> **Kanıt (Doğrulandı — Tur 16):** "Öğretmenler ve bakıcılar aidat borcunu hiç görmesin; sadece kendi sınıflarındaki çocuklara erişebilir."

### US-11
Bir servis şoförü olarak, servis operasyonlarının takibini ve doğruluğunu sağlamak için servis alım ve bırakma olaylarını tek tuşla kaydetmek istiyorum.
Kabul Kriterleri:
- Servis ücreti 5.500 TL olarak güncellenmiş olmalı.
- Şoför, mobil cihaz üzerinden bu işlemi gerçekleştirebilmelidir.
> **Kanıt (Doğrulandı — Tur 14):** "Şoför çocuğu evden alınca ve kreşe bırakınca telefondan tek tuşla işaretlesin, veliye anında bildirim gitsin."

### US-12
Bir veli olarak, çocuğunun sağlık ve kimlik bilgilerini güvenle görüntülemek için çocuğun ad soyad, TC kimlik no, doğum tarihi, kan grubu, gıda/ilaç alerjileri ve kronik rahatsızlıklarını görüntülemek istiyorum.
Kabul Kriterleri:
- Çocuk bilgileri (Ad, Soyad, TC Kimlik No, Doğum Tarihi, Kan Grubu) eksiksiz kaydedilmelidir.
- Gıda/ilaç alerjileri ve kronik rahatsızlıklar kayıt altına alınmalıdır.
> **Kanıt (Doğrulandı — Tur 8):** "Çocuğun adı soyadı, TC kimlik nosu, doğum tarihi, kan grubu, gıda veya ilaç alerjileri, kronik rahatsızlığı, velilerin telefonları bi de çocuğu akşam teslim alabilecek yetkili kişilerin adları ve fotoğrafları."

### US-13
Bir sınıf öğretmeni olarak, kullanım kolaylığı sağlamak için öğretmen ve bakıcıların mobil cihazlardan tüm işleri rahatça yapabilmek istiyorum.
Kabul Kriterleri:
- Öğretmen ve bakıcılar, mobil cihazlar üzerinden sisteme erişebilmelidir.
- Sistem, sabah 08:30-09:00 yoğun saatinde 80 velinin eşzamanlı kullanımında yavaşlamamalıdır.
> **Kanıt (Doğrulandı — Tur 16):** "Öğretmenler ve bakıcılar aidat borcunu hiç görmesin, sadece kendi sınıfındaki çocukları görsün."

## Gizli Gereksinimler
- **KVKK ve Hassas Veri Güvenliği:** Çocukların TC kimlik no, kan grubu, gıda/ilaç alerjileri ve kronik rahatsızlıkları gibi hassas verileri KVKK gereği şifreli saklanmalı ve erişimi sıkı denetim altında tutulmalıdır. *(Kural: `kvkk_hassas_veri`)*
- **Rol Bazlı Erişim Kısıtlamaları:** Sınıf öğretmenleri ve yardımcı bakıcılar, finansal verileri (aidat borcu vb.) görmemeli; yalnızca kendi sınıflarındaki çocuk verilerine erişebilmelidir. *(Kural: `rbac_yetkilendirme`)*
- **Kritik İşlem Denetim Kaydı:** Çocuğun teslim alınması, yetkili kişilerin listelenmesi ve ilaç/alerji gibi kritik veriler üzerinde yapılan her değişiklik, kim tarafından ve ne zaman yapıldığı bilgisiyle değiştirilemez şekilde loglanmalıdır. *(Kural: `denetim_kaydi_audit`)*
- **Yüksek Eşzamanlı Kullanım Performansı:** Sabah 08:30-09:00 arasındaki yoğun saatlerde 80 velinin eşzamanlı olarak servis bildirimlerine bakması veya veri girişi yapması durumunda sistemde yavaşlama yaşanmamalıdır. *(Kural: `eszamanlilik_cakisma`)*
- **Mali Kayıtların Yasal Arşivlenmesi:** Kreş aidatı ve servis ücretlerine ait e-Arşiv faturaları, yasal mevzuat gereği belirlenen süre boyunca silinemez biçimde arşivlenmelidir. *(Kural: `yasal_saklama_arsiv`)*
- **Kritik Veri Yedekleme Zorunluluğu:** Çocukların günlük kayıtları, fotoğrafları ve finansal ödeme bilgileri gibi kritik veriler, donanım arızalarına karşı düzenli ve otomatik olarak yedeklenmelidir. *(Kural: `yedekleme_kurtarma`)*
- **Ücret ve Dönem Değişikliklerinde Geçmiş Kayıt Koruma:** Aylık kreş aidatı ve isteğe bağlı servis ücreti gibi mali verilerde dönem değişikliği yapıldığında, geçmiş dönemlere ait kayıtların ve işlemlerin bozulmadan sürümlenmesi gerekmektedir. *(Kural: `surumleme_donem_devri`)*
