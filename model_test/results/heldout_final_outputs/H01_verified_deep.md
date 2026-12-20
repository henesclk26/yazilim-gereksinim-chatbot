# H01 — VERIFIED_DEEP (özel kreş ve gündüz bakımevi) | 90.89s

- Git: `ae36e95` | SHA-256: `83e39cc23eb6` | Story: 10 | Gizli: 7 | Bir Sistem Olarak: 0 | Kalan Totoloji: 0 | Eski Kural Temiz: True
- Doğrulanan Kanıt: 10/10 | Teyit Gerekli: 0 | Aktör Düzeltme (B5): 0 | Anlamsal Uyarı (B7): 0
- Kapsama: 1 → 1 (+0 story) | Tetikleyiciler: kvkk_hassas_veri, rbac_yetkilendirme, denetim_kaydi_audit, eszamanlilik_cakisma, yasal_saklama_arsiv, yedekleme_kurtarma, surumleme_donem_devri

## User Story Listesi

### US-1
Bir sınıf öğretmeni olarak, günlük yoklamayı hızlıca tamamlamak için öğrenci gelince mobil cihazından yoklamayı almak istiyorum.
Kabul Kriterleri:
- Yoklama işlemi mobil cihaz üzerinden gerçekleştirilir.
- Yoklama verisi çocuk ad soyad ve TC kimlik no ile eşleştirilir.
> **Kanıt (Doğrulandı — Tur 6, Tur 14):** "Sabah çocuk gelince öğretmen telefondan yoklama alıyo."

### US-2
Bir sınıf öğretmeni olarak, çocuğun günlük sağlık ve aktivite takibini yapmak için gün içinde çocuğun yemek, uyku ve ilaç takibini işaretlemek istiyorum.
Kabul Kriterleri:
- Günlük takip kayıtları (yemek, uyku, ilaç) sisteme işlenir.
- İlaç takibi yapılırken alerji ve kronik rahatsızlık verileri kontrol edilir.
> **Kanıt (Doğrulandı — Tur 6):** "Öğlen yemeğini yedi mi, uyudu mu, ilacı varsa verildi mi diye gün içinde işaretliyo."

### US-3
Bir veli olarak, çocuğunun güncel durumunu takip etmek için uygulama üzerinden kendi çocuğunun günlük günlüğünü ve fotoğraflarını görmek istiyorum.
Kabul Kriterleri:
- Günlük kayıtlar velinin mobil uygulaması üzerinden erişilebilir.
- Fotoğraflar yalnızca ilgili çocuğun velisi tarafından görüntülenebilir.
> **Kanıt (Doğrulandı — Tur 6, Tur 10):** "Veli de uygulamadan kendi çocuğunun günlüğünü ve fotoğraflarını görüyo."

### US-4
Bir veli olarak, çocuğunu güvenli bir şekilde teslim almak için yetkili teslim kişisi kontrolünden sonra uygulama üzerinden tek seferlik teslim onayını vermek istiyorum.
Kabul Kriterleri:
- Teslim alma onayı, yetkili listesinde kayıtlı kişilerin ad ve fotoğrafları ile doğrulanır.
- Teslim onayı, denetim kaydı olarak sistemde tutulur.
> **Kanıt (Doğrulandı — Tur 10):** "Yetkili listesinde olmayan dedeye teyzeye bile veli uygulama üstünden onay vermeden çocuk kesin teslim edilmez."

### US-5
Bir servis şoförü olarak, servis hareketlerini anlık raporlamak için çocuğu alıp bıraktığı anlarda mobil cihazından tek tuşla işaretlemek istiyorum.
Kabul Kriterleri:
- Servis alış ve bırakış işlemleri anlık mobil bildirim ile veliye iletilir.
- Servis ücreti aylık 5.500 TL olarak sisteme işlenir.
> **Kanıt (Doğrulandı — Tur 14):** "Şoför çocuğu evden alınca ve kreşe bırakınca telefondan tek tuşla işaretlesin, veliye anında bildirim gitsin."

### US-6
Bir muhasebe görevlisi olarak, finansal işlemleri yönetmek için kreş aidatı ve servis ücreti ödemelerini online kredi kartı veya havale ile tahsil etmek istiyorum.
Kabul Kriterleri:
- Kreş aidatı ve servis ücreti toplam 5.500 TL olarak belirlenmiştir.
- Geciken ödemeler için veliye otomatik SMS gönderilir.
> **Kanıt (Doğrulandı — Tur 12):** "Aylık kreş aidatı ve isteğe bağlı servis ücreti var, ödemeyi kredi kartıyla online veya havale ile alıyoz."

### US-7
Bir muhasebe görevlisi olarak, yasal mali kayıtları tutmak için finansal işlemleri e-Arşiv fatura keserek Logo muhasebe sistemine aktarmak istiyorum.
Kabul Kriterleri:
- Tüm faturalar e-Arşiv formatında düzenlenir.
- Muhasebe verileri Logo muhasebe sistemine entegre edilir.
> **Kanıt (Doğrulandı — Tur 12):** "Faturaları e-Arşiv olarak kesiyoz, muhasebecimiz Logo kullanıyo oraya geçsin."

### US-8
Bir sınıf öğretmeni olarak, sınıf yönetimi ve veri erişimini sağlamak için yalnızca kendi sınıfındaki çocukların verilerine erişmek istiyorum.
Kabul Kriterleri:
- Öğretmen ve bakıcılar, aidat borçları gibi mali bilgilere erişemez.
- Erişim yetkisi, sadece ilgili sınıfın çocuklarıyla sınırlandırılmıştır.
> **Kanıt (Doğrulandı — Tur 16):** "Öğretmenler ve bakıcılar aidat borcunu hiç görmesin, sadece kendi sınıfındaki çocukları görsün."

### US-9
Bir veli olarak, çocuğunun hassas sağlık bilgilerini kaydetmek için çocuğun ad soyad, TC kimlik no, kan grubu, alerji ve kronik rahatsızlık bilgilerini sisteme girmek istiyorum.
Kabul Kriterleri:
- Tüm kişisel ve sağlık verileri (TC, alerji, kronik) kayıt altına alınır.
- Yetkili kişilerin adları ve fotoğrafları sisteme tanımlanır.
> **Kanıt (Doğrulandı — Tur 8):** "Çocuğun adı soyadı, TC kimlik nosu, doğum tarihi, kan grubu, gıda veya ilaç alerjileri, kronik rahatsızlığı..."

### US-10
Bir veli olarak, sistem performansını garanti altına almak için yoğun saatlerde servis bildirimlerine kesintisiz erişmek istiyorum.
Kabul Kriterleri:
- Sistem, sabah 08:30-09:00 arasındaki eşzamanlı 80 veli kullanımını desteklemelidir.
- Servis bildirimleri bu yoğunlukta gecikme olmadan ulaşmalıdır.
> **Kanıt (Doğrulandı — Tur 16):** "Sabah 08:30-09:00 arası 80 veli aynı anda girip servis bildirimine bakıyo, o saatte kasmasın."

## Gizli Gereksinimler
- **KVKK ve Kişisel Veri Güvenliği:** TC kimlik no, kan grubu, gıda/ilaç alerjileri ve kronik rahatsızlık gibi hassas veriler KVKK uyarınca şifrelenerek saklanmalı ve sıkı erişim denetimine tabi tutulmalıdır. *(Kural: `kvkk_hassas_veri`)*
- **Rol Bazlı Yetkilendirme (RBAC):** Sınıf öğretmenleri ve yardımcı bakıcılar, sadece kendi sınıflarındaki çocukların verilerine erişebilmeli ve aidat borçları gibi mali bilgilere erişim yetkisi olmamalıdır. *(Kural: `rbac_yetkilendirme`)*
- **Denetim Kaydı (Audit Log):** Çocuğun teslim alınması, ilaç verilmesi ve yetkili kişilerin sisteme eklenmesi gibi kritik işlemler kim tarafından, ne zaman yapıldığı ve hangi değerlerin değiştiği loglanmalıdır. *(Kural: `denetim_kaydi_audit`)*
- **Eşzamanlılık ve Çakışma Kontrolü:** Sabah 08:30-09:00 saatleri arasındaki yoğun kullanımda (80 veli), servis bildirimleri ve yoklama gibi paylaşımlı kayıtlarda veri çakışması yaşanmamalıdır. *(Kural: `eszamanlilik_cakisma`)*
- **Yasal Belge Saklama ve Arşivleme:** Kreş aidatı ve servis ücretlerine ait tüm faturalar e-Arşiv olarak kesilmeli ve yasal saklama süresi boyunca silinemez biçimde arşivlenmelidir. *(Kural: `yasal_saklama_arsiv`)*
- **Düzenli Yedekleme ve Felaket Kurtarma:** Çocukların günlük yoklama, sağlık kayıtları ve velilerin ödeme kayıtları gibi kritik veriler, donanım arızasına karşı düzenli ve otomatik olarak yedeklenmelidir. *(Kural: `yedekleme_kurtarma`)*
- **Sürümleme, Dönem Devri ve Geçmiş Koruması:** Kreş aidatı ve servis ücreti gibi mali tarifeler dönemler arasında güncellendiğinde (örneğin 4.000 TL'den 5.500 TL'ye), geçmiş dönem kayıtları ve işlemler bozulmadan korunmalıdır. *(Kural: `surumleme_donem_devri`)*
