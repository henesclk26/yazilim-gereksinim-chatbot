# M01 — 4 Katmanlı Doğrulamalı Rapor (95.06s)

- Tetiklenen kurallar: kvkk_hassas_veri, rbac_yetkilendirme, denetim_kaydi_audit, cevrimdisi_senkronizasyon, yasal_saklama_arsiv, yedekleme_kurtarma, hesap_ve_link_guvenligi
- İlk eksik: 1 → Kapsama döngüsü sonrası: 0
- Doğrulanan story: 14/14 | Totoloji onarımı: 2

## User Story Listesi

### US-1
Bir danışman olarak, araç kabul süreçlerini düzenlemek için araç girişinde iş emri oluşturup zorunlu verileri kaydetmek istiyorum.
Kabul Kriterleri:
- İş emri açılırken plaka, şasi no, kilometre, marka/model ve müşteri bilgileri girilir.
- İş emri açılırken aracın mevcut durumunu gösteren 4-5 adet fotoğraf sisteme yüklenir.
> **Kanıt (Doğrulandı — Tur 5):** "Araç gelince danışman iş emri açıyo, şikayeti yazıyo, ustaya veriyo."

### US-2
Bir danışman olarak, yasal uyumluluğu sağlamak için araç kabulünde şasi numarasını zorunlu alan olarak kaydetmek istiyorum.
Kabul Kriterleri:
- Araç kabulünde şasi numarası zorunlu alan olarak tanımlanır.
- Şasi numarası olmadan iş emri oluşturulamaz.
> **Kanıt (Doğrulandı — Tur 7, Tur 13):** "Şasi no zorunlu olsun plaka değişebiliyo bazen."

### US-3
Bir usta olarak, arıza tespitini gerçekleştirmek için iş emri üzerinden arıza tespiti yapmak ve müşteri onayı almak istiyorum.
Kabul Kriterleri:
- Usta, iş emri üzerinden arıza tespitini sisteme işler.
- Tamire geçiş için müşteri fiyat onayı zorunludur.
> **Kanıt (Doğrulandı — Tur 5):** "Usta arızayı bulunca müşteriyi arayıp fiyat onayı alıyoz, onaylarsa tamire geçiyoz."

### US-4
Bir danışman olarak, parça onayı sınırını yönetmek için müşteri onayı gerektiren parça tutarlarını kontrol etmek istiyorum.
Kabul Kriterleri:
- Müşteri onayı olmadan 5.000 TL üzerinde parça takılamaz.
- Parça onayı, iş emri üzerinden kayıt altına alınır.
> **Kanıt (Doğrulandı — Tur 9, Tur 13):** "Müşteri fiyat onayı vermeden 2 bin liranın üstünde parça takılmasın."

### US-5
Bir usta olarak, iş emri takibini yapmak için sadece kendisine atanmış iş emrini görüntülemek istiyorum.
Kabul Kriterleri:
- Usta, sadece kendisine atanmış iş emri detaylarını görebilir.
- Usta, iş emri dışındaki fatura ve fiyat bilgilerine erişemez.
> **Kanıt (Doğrulandı — Tur 27):** "Ustalar fiyat ve fatura tutarlarını görmesin, sadece kendi iş emrini görsün."

### US-6
Bir yedek parçacı olarak, eksik parçaları tedarik etmek için depoda bulunmayan parçalar için dışarıdan sipariş oluşturmak istiyorum.
Kabul Kriterleri:
- Parça siparişi, ilgili iş emrine bağlanarak takip edilir.
- Sipariş edilen parçanın hangi araca takılacağı sistemde belirtilir.
> **Kanıt (Doğrulandı — Tur 15):** "Parça depoda yoksa parçacının dışarıdan sipariş etmesi ve takılan araca bağlanması."

### US-7
Bir usta olarak, iş bitişini bildirmek için atölyede büyük ekranlı tablet üzerinden iş bitişini işaretlemek istiyorum.
Kabul Kriterleri:
- Usta, iş bitişini büyük ekranlı tablet arayüzü üzerinden işaretler.
- Tablet arayüzü, atölye ortamına uygun hızlı kullanım sunar.
> **Kanıt (Doğrulandı — Tur 17):** "Ustaların eli yağlı oluyo, bilgisayar başına geçemezler; atölyede büyük ekranlı tabletten tık tık işini bitti işaretlesin yeter."

### US-8
Bir danışman olarak, müşteriyi bilgilendirmek için araç hazır olduğunda müşteriye otomatik SMS ve takip linki göndermek istiyorum.
Kabul Kriterleri:
- Araç hazır olduğunda SMS servisi üzerinden müşteriye bildirim gönderilir.
- Müşteriye, aracın güncel durumunu gösteren giriş gerektirmeyen takip linki ile ulaşılır.
> **Kanıt (Doğrulandı — Tur 11):** "Araç hazır olunca müşteriye otomatik SMS ve girişsiz durum takip linki gitmesi."

### US-9
Bir muhasebeci olarak, finansal kayıtları yönetmek için oluşan faturaları Mikro muhasebe yazılımına aktarmak istiyorum.
Kabul Kriterleri:
- Sistemdeki fatura verileri Mikro muhasebe yazılımına entegre edilir.
- Muhasebeci, sistemden gelen faturaları Mikro'da işler.
> **Kanıt (Doğrulandı — Tur 11):** "Faturaları Mikro'dan kesiyoz, oraya aktarılsa çok iyi olur."

### US-10
Bir patron olarak, fiyatlandırma üzerinde nihai kontrol sağlamak için iş emri üzerinde indirim uygulama yetkisi sunmak istiyorum.
Kabul Kriterleri:
- İndirim yetkisi yalnızca patron rolüne tanımlanmıştır.
- İndirim yapıldığında sistemde denetim kaydı oluşturulur.
> **Kanıt (Doğrulandı — Tur 27):** "İndirimi de sadece ben yapabileyim."

### US-11
Bir danışman olarak, garanti takibini sağlamak için yapılan işçiliğe 6 ay garanti verip aynı arıza durumunda uyarı almak istiyorum.
Kabul Kriterleri:
- İşçilik garantisi 6 ay olarak sisteme işlenir.
- Aynı arıza tekrar oluştuğunda sistem ilgili iş emrini uyar.
> **Kanıt (Doğrulandı — Tur 9):** "Yapılan işçiliğe 6 ay garanti veriyoz; aynı arızayla gelirse sistem uyarır."

### US-12
Bir danışman olarak, geçmiş verileri korumak için geçmiş yıllara ait müşteri kayıtlarını silinmeden arşivlemek istiyorum.
Kabul Kriterleri:
- Tüm müşteri ve araç kayıtları yasal süre boyunca silinmez.
- Geçmiş kayıtlar, operasyonel ihtiyaçlar için erişilebilir olmalıdır.
> **Kanıt (Doğrulandı — Tur 11, Tur 25):** "Bir de geçen seneki müşteriler silinmesin."

### US-13
Bir müşteri olarak, araç durumunu takip etmek için giriş yapmadan aracının servis durumunu takip etmek istiyorum.
Kabul Kriterleri:
- Müşteri, sisteme giriş yapmadan durum linki ile araç takibini yapar.
- Takip linki, aracın mevcut durumunu (lifte alındı, parça bekleniyor, hazır) gösterir.
> **Kanıt (Doğrulandı — Tur 23):** "Müşteri sisteme girip bakmasın ama telefonuna link gitse, aracının durumu 'lifte alındı / parça bekleniyor / hazır' diye görse güzel olur."

### US-14
Bir danışman olarak, internet bağlantısı kesilse bile için atölye iş akışının (iş emri oluşturma, durum güncelleme vb.) yerel olarak devam edebilmesi ve bağlantı geri geldiğinde senkronize olması istiyorum.
Kabul Kriterleri:
- Sistem, internet kesintisi sırasında temel operasyonları (iş emri kaydı, durum değişikliği) yerel olarak kaydetmelidir.
- İnternet bağlantısı yeniden kurulduğunda, yerel olarak kaydedilen tüm veriler merkezi sisteme otomatik olarak senkronize edilmelidir.
> **Kanıt (Doğrulandı — Tur 25):** "Valla bilmiyorum ki hız mı güvenlik mi, atölyede internet arada gidip geliyo, o zaman işler durmasın."

## Gizli Gereksinimler
- **Kişisel Veri Güvenliği ve KVKK Uyumu:** Müşteri telefon, plaka ve araç giriş fotoğrafları gibi kişisel veriler KVKK gereği şifrelenerek saklanmalı ve yetkisiz erişime kapatılmalıdır. *(Kural: `kvkk_hassas_veri`)*
- **Rol Bazlı Erişim Kontrolü (RBAC):** Sistemdeki her rolün (Usta, Danışman, Patron, Muhasebeci) sadece kendi görev tanımına uygun veri ve ekranlara erişimi sağlanmalıdır. *(Kural: `rbac_yetkilendirme`)*
- **İşlem Denetim Kaydı (Audit Log):** Fiyat değişiklikleri, müşteri onayı, indirim uygulamaları ve iş emri kilitlenmeleri kim tarafından, ne zaman ve hangi değerle yapıldığı loglanmalıdır. *(Kural: `denetim_kaydi_audit`)*
- **Çevrimdışı Çalışma ve Veri Senkronizasyonu:** Atölye ortamında internet kesintisi yaşandığında, ustaların ve danışmanların kayıt işlemleri yerel olarak tutulmalı ve bağlantı geldiğinde çakışmasız senkronize edilmelidir. *(Kural: `cevrimdisi_senkronizasyon`)*
- **Yasal Belge Saklama ve Arşivleme:** Faturalar ve tüm operasyonel kayıtlar, mevzuatın gerektirdiği yasal süre boyunca silinemez biçimde arşivlenmelidir. *(Kural: `yasal_saklama_arsiv`)*
- **Düzenli Yedekleme ve Felaket Kurtarma:** Tüm operasyonel veriler, müşteri kayıtları ve araç giriş fotoğrafları donanım arızalarına karşı düzenli ve otomatik olarak yedeklenmelidir. *(Kural: `yedekleme_kurtarma`)*
- **Harici Link Güvenliği ve Kimlik Doğrulama:** Müşteriye gönderilen durum takip linkleri, tahmin edilemez token yapısında olmalı ve yetkisiz erişimi engellemelidir. *(Kural: `hesap_ve_link_guvenligi`)*
