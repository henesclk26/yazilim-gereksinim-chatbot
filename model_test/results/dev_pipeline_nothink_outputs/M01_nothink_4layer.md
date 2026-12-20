# M01 — think=False + 4 Katman (55.54s)

## User Story Listesi

### US-1
Bir danışman olarak, araç kabul işlemlerini başlatmak için araç girişinde iş emri açıp 4-5 adet fotoğraf çekmek istiyorum.
Kabul Kriterleri:
- Araç kabulünde iş emri açılmalıdır.
- Araç giriş anında 4-5 adet fotoğraf çekilmelidir.
> **Kanıt (Doğrulandı — Tur 5):** "Araç gelince danışman iş emri açıyo, şikayeti yazıyo, ustaya veriyo."

### US-2
Bir usta olarak, arıza tespitini gerçekleştirmek için arıza tespitini yapıp müşteri fiyat onayı aldıktan sonra tamire başlamak istiyorum.
Kabul Kriterleri:
- Usta, müşteri fiyat onayı aldıktan sonra tamire geçmelidir.
- Usta, yalnızca kendi iş emrini görmelidir.
> **Kanıt (Doğrulandı — Tur 5):** "Usta arızayı bulunca müşteriyi arayıp fiyat onayı alıyo, onaylarsa tamire geçiyoz."

### US-3
Bir yedek parçacı olarak, eksik parçaları temin etmek için depoda bulunmayan parçaları dışarıdan sipariş etmek ve takılan araca bağlamak istiyorum.
Kabul Kriterleri:
- Parça siparişi, depoda bulunmayan parçalar için yapılmalıdır.
- Sipariş edilen parça, ilgili araca bağlanmalıdır.
> **Kanıt (Doğrulandı — Tur 15):** "Parça depoda yoksa parçacının dışarıdan sipariş etmesi ve takılan araca bağlanması."

### US-4
Bir müşteri olarak, servis durumunu takip etmek için araç hazır olduğunda otomatik SMS ve girişsiz durum takip linki almak istiyorum.
Kabul Kriterleri:
- Araç hazır olduğunda otomatik SMS gönderilmelidir.
- Müşteri, giriş yapmadan araç durumunu takip edebilmelidir.
> **Kanıt (Doğrulandı — Tur 11):** "Araç hazır olunca müşteriye otomatik SMS ve girişsiz durum takip linki gitmesi."

### US-5
Bir muhasebeci olarak, finansal kayıtları düzenlemek için yapılan işlemlerin faturalarını Mikro muhasebe yazılımına aktarmak istiyorum.
Kabul Kriterleri:
- Faturalar Mikro muhasebe yazılımına aktarılmalıdır.
- Tüm işlemler faturalandırılmalıdır.
> **Kanıt (Doğrulandı — Tur 11):** "Faturaların Mikro muhasebe yazılımına aktarılması."

### US-6
Bir danışman olarak, araç kabul bilgilerini kaydetmek için araç plaka, şasi no, kilometre, marka/model ve müşteri bilgilerini sisteme girmek istiyorum.
Kabul Kriterleri:
- Şasi numarası zorunlu alandır.
- Araç kabulünde plaka, şasi no, kilometre bilgileri girilmelidir.
> **Kanıt (Doğrulandı — Tur 7):** "Plaka, şasi no, kilometre, müşteri adı telefonu, aracın marka modeli, bir de yapılan işlemler ve değişen parçalar tutulmalı."

### US-7
Bir usta olarak, iş emri kapsamındaki işlemleri tamamlamak için iş emri üzerindeki yapılan işlemleri büyük ekranlı tabletten işaretlemek istiyorum.
Kabul Kriterleri:
- Ustalar, atölyede büyük ekranlı tabletten işlem yapabilmelidir.
- İş emri tamamlandığında bu durum sisteme işlenmelidir.
> **Kanıt (Doğrulandı — Tur 17):** "Ustaların eli yağlı oluyo, bilgisayar başına geçemezler; atölyede büyük ekranlı tabletten tık tık işini bitti işaretlesin yeter."

### US-8
Bir patron olarak, finansal ve operasyonel kararlar almak için 5.000 TL üzerindeki parça değişimlerinde müşteri onayı almak ve indirim yetkisini kullanmak istiyorum.
Kabul Kriterleri:
- Müşteri onayı olmadan 5.000 TL üzeri parça takılmaz.
- İndirim yetkisi yalnızca patron'a aittir.
> **Kanıt (Doğrulandı — Tur 9):** "Müşteri onayı olmadan 5.000 TL üzerinde parça takılamaz."

### US-9
Bir usta olarak, yapılan işçiliğe 6 ay garanti vermek için tamamlanan işçilik için 6 ay garanti kaydı oluşturmak istiyorum.
Kabul Kriterleri:
- İşçilik kaydında 6 ay garanti süresi belirtilmeli.
- Aynı arıza ile geri gelen araç için sistem uyarı üretmeli.
> **Kanıt (Doğrulandı — Tur 9):** "yapılan işçiliğe 6 ay garanti verilir; aynı arızayla gelirse sistem uyarır"

### US-10
Bir müşteri olarak, internet kesintilerinde iş akışını sürdürmek için internet bağlantısı kesildiğinde iş emirlerini kaydetmek istiyorum.
Kabul Kriterleri:
- Sistem, internet kesintisi sırasında iş akışını durdurmamalı.
- Bu durum, atölyede kesintiler yaşansa dahi işlerin devam etmesini sağlamalı.
> **Kanıt (Doğrulandı — Tur 25):** "atölyede internet kesintilerinde işlerin durmaması"

### US-11
Bir danışman olarak, geçmiş müşteri verilerini korumak için tüm müşteri kayıtlarını silmemek istiyorum.
Kabul Kriterleri:
- Sistem, geçmiş yıllara ait tüm müşteri kayıtlarını silmemelidir.
- Müşteri verileri, sistemde kalıcı olarak saklanmalıdır.
> **Kanıt (Doğrulandı — Tur 25):** "geçen yıllardaki müşteri kayıtlarının silinmemesi"

## Gizli Gereksinimler
- **KVKK ve Kişisel Veri Güvenliği:** Müşteri adı, telefon ve araç plakası gibi kişisel veriler KVKK gereği şifreli saklanmalı ve yetkisiz erişime kapatılmalıdır. *(Kural: `kvkk_hassas_veri`)*
- **Rol Bazlı Yetkilendirme (RBAC):** Usta, sadece kendi iş emrini görmeli; fiyat ve fatura tutarları gibi diğer rollerin verilerine erişimi kesinlikle engellenmelidir. *(Kural: `rbac_yetkilendirme`)*
- **Denetim Kaydı (Audit Log):** Müşteri onayı ile yapılan fiyat değişiklikleri ve indirim uygulamaları, kim tarafından, ne zaman yapıldığı ile kayıt altına alınmalıdır. *(Kural: `denetim_kaydi_audit`)*
- **Çevrimdışı Çalışma (Offline) ve Veri Senkronizasyonu:** Atölyede internet kesintisi yaşandığında, ustaların tablet üzerinden girdiği tüm iş emri verileri yerel olarak tutulmalı ve bağlantı geldiğinde çakışmasız senkronize edilmelidir. *(Kural: `cevrimdisi_senkronizasyon`)*
- **Yasal Belge Saklama ve Arşivleme:** Yapılan tüm faturalar ve iş emri kayıtları, mevzuat gereği silinmemeli ve yasal süre boyunca arşivlenmelidir. *(Kural: `yasal_saklama_arsiv`)*
- **Düzenli Yedekleme ve Felaket Kurtarma:** Tüm müşteri kayıtları ve araç giriş fotoğrafları, donanım arızalarına karşı düzenli ve otomatik olarak yedeklenmelidir. *(Kural: `yedekleme_kurtarma`)*
- **Dış Kullanıcı Erişim Güvenliği ve Token Yönetimi:** Müşterilerin araç durumunu takip edebileceği harici linkler (Tur 23) ve olası müşteri girişi (Tur 24), tekil, tahmin edilemez tokenlar, SMS/OTP veya güçlü parola mekanizmaları ile korunmalıdır. Oturum zaman aşımı zorunludur. *(Kural: `hesap_ve_link_guvenligi`)*
