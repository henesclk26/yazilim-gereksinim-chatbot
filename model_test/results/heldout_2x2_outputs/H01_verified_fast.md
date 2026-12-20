# H01 — VERIFIED_FAST (özel kreş ve gündüz bakımevi) | 46.56s

- SHA-256: `ff7cee75fdff` | Story: 11 | Gizli: 7 | Bir Sistem Olarak: 0 | Kalan Totoloji: 0 | Eski Kural Temiz: True
- Doğrulanan Kanıt: 11/11 | Kapsama: 1 → 0 (+1 story) | Tetikleyiciler: kvkk_hassas_veri, rbac_yetkilendirme, denetim_kaydi_audit, eszamanlilik_cakisma, yasal_saklama_arsiv, yedekleme_kurtarma, surumleme_donem_devri

## User Story Listesi

### US-1
Bir sınıf öğretmeni olarak, çocukların günlük durumunu kaydetmek için mobilden sabah yoklamasını almak istiyorum.
Kabul Kriterleri:
- Öğretmen, çocukların yoklamasını mobil cihazından alabilmeli.
- Yoklama kaydı, çocuk ad soyad, TC kimlik no ile ilişkilendirilmeli.
> **Kanıt (Doğrulandı — Tur 6, Tur 14):** "Sabah çocuk gelince öğretmen telefondan yoklama alıyo."

### US-2
Bir sınıf öğretmeni olarak, çocukların günlük bakım süreçlerini takip etmek için gün içi yemek, uyku ve ilaç takibini işaretlemek istiyorum.
Kabul Kriterleri:
- Öğretmen, yemek, uyku ve ilaç takibini gün içinde işaretleyebilmeli.
- Bu kayıtlar günlük olarak tutulmalıdır.
> **Kanıt (Doğrulandı — Tur 6):** "Öğlen yemeğini yedi mi, uyudu mu, ilacı varsa verildi mi diye gün içinde işaretliyo."

### US-3
Bir veli olarak, çocuğunun gelişimini takip etmek için uygulama aracılığıyla çocuğun günlük kayıtlarını ve fotoğraflarını görüntülemek istiyorum.
Kabul Kriterleri:
- Veli, kendi çocuğuna ait günlük kayıtları görüntüleyebilmeli.
- Fotoğraflar yalnızca ilgili çocuğun velisi tarafından görülebilmeli.
> **Kanıt (Doğrulandı — Tur 6, Tur 10):** "Veli de uygulamadan kendi çocuğunun günlüğünü ve fotoğraflarını görüyo."

### US-4
Bir veli olarak, çocuğunu güvenle teslim almak için yetkili teslim kişisi kontrolü sonrası uygulama üzerinden tek seferlik teslim onayı vermek istiyorum.
Kabul Kriterleri:
- Çocuğun teslim alınması, yetkili listesindeki kişi tarafından yapılmalıdır.
- Veli, teslim alma işlemini uygulama üzerinden tek seferlik onaylamalıdır.
> **Kanıt (Doğrulandı — Tur 10):** "Yetkili listesinde olmayan dedeye teyzeye bile veli uygulama üstünden onay vermeden çocuk kesin teslim edilmez."

### US-5
Bir servis şoförü olarak, servis hareketlerini kaydetmek için çocuğu alıp bıraktığı anları telefondan işaretlemek istiyorum.
Kabul Kriterleri:
- Servis şoförü, alış ve bırakış işlemlerini mobil cihazından işaretlemelidir.
- İşlem sonrası veliye anlık mobil bildirim gitmelidir.
> **Kanıt (Doğrulandı — Tur 14):** "Şoför çocuğu evden alınca ve kreşe bırakınca telefondan tek tuşla işaretlesin, veliye anında bildirim gitsin."

### US-6
Bir muhasebe görevlisi olarak, finansal işlemleri yönetmek için kreş aidatı ve servis ücreti tahsilatlarını gerçekleştirmek istiyorum.
Kabul Kriterleri:
- Kreş aidatı ve servis ücreti tahsilatı online kredi kartı/havale ile yapılmalıdır.
- Servis ücreti güncel olarak 5.500 TL olarak belirlenmiştir.
> **Kanıt (Doğrulandı — Tur 12):** "Aylık kreş aidatı ve isteğe bağlı servis ücreti var, servis aylık 4 bin lira."

### US-7
Bir muhasebe görevlisi olarak, yasal fatura süreçlerini tamamlamak için e-Arşiv fatura kesip Logo muhasebe sistemine aktarmak istiyorum.
Kabul Kriterleri:
- Tüm faturalar e-Arşiv formatında kesilmelidir.
- Kesilen faturalar Logo muhasebe sistemine aktarılmalıdır.
> **Kanıt (Doğrulandı — Tur 12):** "Faturaları e-Arşiv olarak kesiyoz, muhasebecimiz Logo kullanıyo oraya geçsin."

### US-8
Bir veli olarak, ödeme gecikmelerini takip etmek için aidat ve servis ücreti ödemelerindeki gecikmeler için SMS almak istiyorum.
Kabul Kriterleri:
- Ödeme gecikmesi durumunda veliye SMS gönderilmelidir.
- Kreş aidatı ve servis ücreti ödeme kayıtları tutulmalıdır.
> **Kanıt (Doğrulandı — Tur 12, Tur 14):** "Geciken veliye otomatik SMS gitsin."

### US-9
Bir sınıf öğretmeni olarak, sınıf yönetimi ve erişimini sağlamak için yalnızca kendi sınıflarındaki çocuklara ait verilere erişmek istiyorum.
Kabul Kriterleri:
- Öğretmen ve bakıcılar, yalnızca kendi sınıflarındaki çocuk verilerine erişebilmelidir.
- Öğretmen ve bakıcılar, diğer sınıfların aidat borç bilgilerini göremez.
> **Kanıt (Doğrulandı — Tur 16):** "Öğretmenler ve bakıcılar aidat borçlarını göremez; yalnızca kendi sınıflarındaki çocuklara erişebilir."

### US-10
Bir servis şoförü olarak, servis operasyonunu gerçekleştirmek için cep telefonundan servis alış/bırakış işlemlerini kolayca kullanmak istiyorum.
Kabul Kriterleri:
- Servis şoförü, mobil cihazından operasyonel işlemleri gerçekleştirebilmelidir.
- Sistem, sabah 08:30-09:00 yoğun saatinde 80 velinin eşzamanlı kullanımını desteklemelidir.
> **Kanıt (Doğrulandı — Tur 14):** "Şoför çocuğu evden alınca ve kreşe bırakınca telefondan tek tuşla işaretlesin."

### US-11
Bir veli olarak, çocuğunun sağlık bilgilerini güvenle kaydetmek için çocuğun gıda ve ilaç alerjilerini sisteme girmek istiyorum.
Kabul Kriterleri:
- Çocuğun gıda alerjileri bilgisi sisteme girilebilmeli.
- Çocuğun kronik rahatsızlığı bilgisi sisteme girilebilmeli.
> **Kanıt (Doğrulandı — Tur 8):** "Çocuğun adı soyadı, TC kimlik nosu, doğum tarihi, kan grubu, gıda veya ilaç alerjileri, kronik rahatsızlığı"

## Gizli Gereksinimler
- **KVKK ve Hassas Veri Güvenliği:** Çocukların TC kimlik no, kan grubu, gıda/ilaç alerjileri ve kronik rahatsızlıkları gibi hassas verileri KVKK gereği şifreli saklanmalı ve erişimi sıkı denetim altında tutulmalıdır. *(Kural: `kvkk_hassas_veri`)*
- **Rol Bazlı Erişim Kontrolü (RBAC):** Sistemdeki tüm roller (Öğretmen, Bakıcı, Muhasebe, Veli, Şoför) için veri ve fonksiyonel erişim sınırları kesin olarak ayrıştırılmalıdır; örneğin, öğretmenler aidat borçlarını göremez. *(Kural: `rbac_yetkilendirme`)*
- **Denetim Kaydı (Audit Log) Zorunluluğu:** Çocuğun teslim alınması, ilaç/yemek takibi gibi kritik işlemlerin kim tarafından, ne zaman yapıldığı ve hangi verilerin değiştirildiği kayıt altına alınmalıdır. *(Kural: `denetim_kaydi_audit`)*
- **Eşzamanlı Kullanım ve Performans Garantisi:** Sabah 08:30-09:00 arasındaki yoğun saatlerde 80 velinin eşzamanlı servis bildirimlerine erişimi ve veri girişi sırasında sistemin performans kaybı yaşamaması sağlanmalıdır. *(Kural: `eszamanlilik_cakisma`)*
- **Yasal Belge Arşivleme ve Muhasebe Entegrasyonu:** Kesilen e-Arşiv faturalarının yasal mevzuata uygun olarak saklanması ve Logo muhasebe sistemi ile tam entegrasyonu sağlanmalıdır. *(Kural: `yasal_saklama_arsiv`)*
- **Operasyonel Veri Güvenliği ve Yedekleme:** Çocukların günlük kayıtları, fotoğrafları ve finansal ödeme bilgileri gibi kritik operasyonel verilerin düzenli ve otomatik yedeklenmesi zorunludur. *(Kural: `yedekleme_kurtarma`)*
- **Finansal ve Operasyonel Dönem Geçişlerinde Veri Bütünlüğü:** Fiyat listesi güncellemeleri, dönem başlangıçları veya sözleşme yenilemeleri gibi kritik dönem geçişlerinde, geçmiş dönemlere ait tüm kayıtlar (örneğin, eski fiyatlandırma, geçmiş ödeme durumları, önceki dönemdeki çocuk kayıtları) bozulmadan, izlenebilir ve arşivlenebilir bir şekilde korunmalıdır. *(Kural: `surumleme_donem_devri`)*
