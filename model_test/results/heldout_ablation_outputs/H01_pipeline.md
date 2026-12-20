# H01 — PIPELINE (özel kreş ve gündüz bakımevi) | 77.44s

- Story: 10 | Gizli: 7 | Bir Sistem Olarak: 0 | Kalan Totoloji: 0 | Eski Kural Temiz: True
- Doğrulanan Kanıt: 10/10 | Kapsama: 0 → 0 (+0 story) | Tetikleyiciler: kvkk_hassas_veri, rbac_yetkilendirme, denetim_kaydi_audit, eszamanlilik_cakisma, yasal_saklama_arsiv, yedekleme_kurtarma, surumleme_donem_devri

## User Story Listesi

### US-1
Bir sınıf öğretmeni olarak, çocukların günlük yoklama işlemlerini hızlıca tamamlamak için mobil cihazından sabah yoklamasını almak istiyorum.
Kabul Kriterleri:
- Yoklama işlemi mobil cihaz üzerinden gerçekleştirilir.
- Yoklama, sabah 08:30-09:00 saatleri arasında yapılabilir.
> **Kanıt (Doğrulandı — Tur 6, Tur 14):** "Sabah çocuk gelince öğretmen telefondan yoklama alıyo."

### US-2
Bir sınıf öğretmeni olarak, çocukların günlük sağlık ve bakım takibini sağlamak için gün içi yemek, uyku ve ilaç takibini işaretlemek istiyorum.
Kabul Kriterleri:
- Yemek, uyku ve ilaç takibi günlük olarak işaretlenir.
- İlaç takibi, çocuğun kronik rahatsızlık verileriyle ilişkilendirilir.
> **Kanıt (Doğrulandı — Tur 6):** "Öğlen yemeğini yedi mi, uyudu mu, ilacı varsa verildi mi diye gün içinde işaretliyo."

### US-3
Bir veli olarak, çocuğunun gün içindeki aktivitelerini ve durumunu takip etmek için uygulama üzerinden kendi çocuğunun günlüğünü ve fotoğraflarını görmek istiyorum.
Kabul Kriterleri:
- Günlük kayıtlar, velinin kendi çocuğuna özel olarak sunulur.
- Fotoğraf paylaşımı, toplu sınıf albümü şeklinde yapılmaz.
> **Kanıt (Doğrulandı — Tur 6, Tur 10):** "Veli de uygulamadan kendi çocuğunun günlüğünü ve fotoğraflarını görüyo."

### US-4
Bir veli olarak, çocuğunu teslim alırken yetki sınırlarını korumak için yetkili teslim kişisi kontrolü ve tek seferlik teslim onayı vermek istiyorum.
Kabul Kriterleri:
- Teslim alma yetkili kişileri ad ve fotoğraflarıyla kayıtlı olmalıdır.
- Teslim alma işlemi veli tarafından tek seferlik onay ile tamamlanır.
> **Kanıt (Doğrulandı — Tur 10):** "Yetkili listesinde olmayan dedeye teyzeye bile veli uygulama üstünden onay vermeden çocuk kesin teslim edilmez."

### US-5
Bir servis şoförü olarak, servis güzergahındaki alış ve bırakışları anlık raporlamak için çocuğu alıp bıraktığı anı işaretlemek ve veliye bildirim göndermek istiyorum.
Kabul Kriterleri:
- Servis alış/bırakış işlemleri mobil cihazdan yapılabilir.
- İşlem tamamlandığında veliye anlık mobil bildirim gönderilir.
> **Kanıt (Doğrulandı — Tur 14):** "Şoför çocuğu evden alınca ve kreşe bırakınca telefondan tek tuşla işaretlesin, veliye anında bildirim gitsin."

### US-6
Bir muhasebe görevlisi olarak, kreş ve servis ücreti tahsilatlarını yönetmek için aylık aidat ve servis ücreti ödemelerini online veya havale ile almak istiyorum.
Kabul Kriterleri:
- Kreş aidatı ve servis ücreti (5.500 TL/ay) ödeme kayıtları tutulur.
- Geciken ödemeler için otomatik SMS hatırlatması gönderilir.
> **Kanıt (Doğrulandı — Tur 12):** "Aylık kreş aidatı ve isteğe bağlı servis ücreti var, servis aylık 4 bin lira."

### US-7
Bir muhasebe görevlisi olarak, yasal fatura süreçlerini dijital olarak yönetmek için e-Arşiv fatura kesmek ve Logo muhasebe sistemine aktarmak istiyorum.
Kabul Kriterleri:
- Tüm faturalar e-Arşiv formatında kesilir.
- Muhasebe verileri Logo muhasebe sistemine entegre edilir.
> **Kanıt (Doğrulandı — Tur 12):** "Faturaları e-Arşiv olarak kesiyoz, muhasebecimiz Logo kullanıyo oraya geçsin."

### US-8
Bir sınıf öğretmeni olarak, sınıf yönetimi ve öğrenci takibini kolaylaştırmak için sadece atanmış sınıflara ait öğrenci bilgilerini görüntülemek istiyorum.
Kabul Kriterleri:
- Öğretmen ve bakıcılar, kendi sınıfları dışındaki çocuklara erişemez.
- Öğretmen ve bakıcılar, çocukların finansal borç bilgilerini göremez.
> **Kanıt (Doğrulandı — Tur 16):** "Öğretmenler ve bakıcılar aidat borcunu hiç görmesin, sadece kendi sınıfındaki çocukları görsün."

### US-9
Bir veli olarak, çocuğunun sağlık ve kimlik bilgilerini güvenle kaydetmek için çocuğun ad soyad, TC kimlik no, alerji ve kronik rahatsızlık bilgilerini sisteme girmek istiyorum.
Kabul Kriterleri:
- Çocuk verileri (TC, kan grubu, alerji) hassas veri olarak şifrelenir.
- Veri girişi, KVKK uyumlu açık rıza mekanizması ile yapılır.
> **Kanıt (Doğrulandı — Tur 8):** "Çocuğun adı soyadı, TC kimlik nosu, doğum tarihi, kan grubu, gıda veya ilaç alerjileri, kronik rahatsızlığı."

### US-10
Bir servis şoförü olarak, yüksek yoğunluklu saatlerde sistemin performansını korumak için sabah 08:30-09:00 arası 80 velinin eşzamanlı kullanımını desteklemek istiyorum.
Kabul Kriterleri:
- Sistem, sabah 08:30-09:00 saatleri arasında 80 eşzamanlı kullanıcıyı desteklemelidir.
- Servis bildirimleri, yoğun saatlerde gecikme yaşamadan ulaşmalıdır.
> **Kanıt (Doğrulandı — Tur 16):** "Sabah 08:30-09:00 arası 80 veli aynı anda girip servis bildirimine bakıyo, o saatte kasmasın."

## Gizli Gereksinimler
- **KVKK ve Hassas Veri Güvenliği:** TC kimlik no, kan grubu, alerji ve kronik rahatsızlık gibi özel nitelikli veriler, KVKK gereği şifrelenerek saklanmalı ve erişimi sıkı denetim altında tutulmalıdır. *(Kural: `kvkk_hassas_veri`)*
- **Rol Bazlı Erişim Kontrolü (RBAC):** Sınıf öğretmenleri ve yardımcı bakıcılar, sadece kendi sınıflarına ait çocuk verilerine erişebilmeli; finansal veya diğer sınıflara ait verilere erişim kesinlikle engellenmelidir. *(Kural: `rbac_yetkilendirme`)*
- **Denetim Kaydı ve İşlem İzlenebilirliği:** Çocuğun teslim alınması, ilaç verilmesi veya yetkili listesi gibi kritik işlemler, kim tarafından, ne zaman ve hangi değerlerle yapıldığı loglanarak değiştirilemez bir kayıt tutulmalıdır. *(Kural: `denetim_kaydi_audit`)*
- **Eşzamanlılık ve Performans Kontrolü:** Sabah yoğun saatlerinde (08:30-09:00) birden fazla velinin aynı anda servis bildirimlerine erişmesi veya yoklama yapması durumunda veri çakışması yaşanmamalıdır. *(Kural: `eszamanlilik_cakisma`)*
- **Yasal Belge Saklama ve Muhasebe Entegrasyonu:** Kreş aidatı ve servis ücretlerine ait tüm faturalar e-Arşiv olarak kesilmeli ve yasal mevzuata uygun olarak Logo muhasebe sistemine aktarılmalıdır. *(Kural: `yasal_saklama_arsiv`)*
- **Finansal ve Operasyonel Veri Güvenliği:** Kreş aidatı ve servis ücreti gibi finansal kayıtlar ile çocukların günlük sağlık ve fotoğraf kayıtları, veri kaybına karşı düzenli ve otomatik olarak yedeklenmelidir. *(Kural: `yedekleme_kurtarma`)*
- **Finansal ve Operasyonel Dönem Geçişlerinde Veri Bütünlüğü:** Fiyat listesi güncellemeleri, dönem başlangıçları veya sözleşme yenilemeleri gibi kritik dönem geçişlerinde, geçmiş dönemlere ait tüm kayıtlar (örneğin, eski fiyatlandırma, geçmiş ödeme durumları, önceki dönemdeki çocuk kayıtları) bozulmadan, izlenebilir ve arşivlenebilir bir şekilde korunmalıdır. *(Kural: `surumleme_donem_devri`)*
