# H02 — VERIFIED_DEEP (halı yıkama ve kuru temizleme fabrikası) | 92.44s

- Git: `ae36e95` | SHA-256: `83e39cc23eb6` | Story: 13 | Gizli: 7 | Bir Sistem Olarak: 0 | Kalan Totoloji: 0 | Eski Kural Temiz: True
- Doğrulanan Kanıt: 13/13 | Teyit Gerekli: 0 | Aktör Düzeltme (B5): 0 | Anlamsal Uyarı (B7): 0
- Kapsama: 3 → 0 (+3 story) | Tetikleyiciler: kvkk_hassas_veri, rbac_yetkilendirme, denetim_kaydi_audit, eszamanlilik_cakisma, cevrimdisi_senkronizasyon, yasal_saklama_arsiv, yedekleme_kurtarma

## User Story Listesi

### US-1
Bir çağrı merkezi personeli olarak, yeni siparişleri sisteme işlemek için müşteri bilgilerini ve halı detaylarını sisteme girmek istiyorum.
Kabul Kriterleri:
- Sipariş metrekare fiyat listesine göre otomatik hesaplanır.
- 10 metrekare altındaki siparişler kabul edilir ancak 10 metrekare üzerinden ücretlendirilir.
> **Kanıt (Doğrulandı — Tur 8):** "Müşteri adı, telefonu, açık adresi, halının cinsi (makine mi yün mü ipek mi), metrekaresi, adet sayısı, toplam tutar bi de halıda yırtık ya da çıkmayan leke varsa alırken çekilen fotoğrafı."

### US-2
Bir servis şoförü olarak, teslim alım işlemlerini gerçekleştirmek için halıya suya dayanıklı barkod etiketi yapıştırıp hasar/leke fotoğrafı çekmek istiyorum.
Kabul Kriterleri:
- Barkod okutulduğunda halının cinsi ve metrekare bilgileri sisteme işlenir.
- Teslim alım öncesi yırtık veya leke fotoğrafları sisteme kaydedilir.
> **Kanıt (Doğrulandı — Tur 6):** "Şoför kapıya gidip halıları alırken suya dayanıklı barkod etiketi yapıştırıyo, telefonla okutup kaydediyo."

### US-3
Bir yıkama ekibi olarak, halıları işleme sürecine almak için halı cinsine göre metrekare ölçümü yapıp yıkama ve kalite kontrol onayı vermek istiyorum.
Kabul Kriterleri:
- İpek ve el dokuma halılar müşteri onayı olmadan yıkamaya sokulamaz.
- Metrekare ölçümü ve yıkama süreci sisteme kaydedilir.
> **Kanıt (Doğrulandı — Tur 6):** "Fabrikada metrekare ölçülüp yıkanıyo, kuruyunca kaliteci onaylıyo."

### US-4
Bir kalite kontrol ekibi olarak, halıların teslimata hazır olduğunu doğrulamak için yıkama sonrası halinin kalitesini kontrol edip onaylamak istiyorum.
Kabul Kriterleri:
- Kalite kontrol onayı verilmeden halı teslimat aşamasına geçemez.
- Onaylanan halı teslimat listesine eklenir.
> **Kanıt (Doğrulandı — Tur 6):** "Kuruyunca kaliteci onaylıyo."

### US-5
Bir servis şoförü olarak, teslimat ve tahsilat işlemlerini tamamlamak için teslimat yapıp tahsilat almak ve Bluetooth yazıcıdan fiş basmak istiyorum.
Kabul Kriterleri:
- Teslimat sırasında tahsilat işlemi gerçekleştirilir.
- Bluetooth taşınabilir fiş yazıcısı ile makbuz basılır.
> **Kanıt (Doğrulandı — Tur 6, Tur 16):** "Sonra tekrar şoför teslim edip parasını alıyo."

### US-6
Bir servis şoförü olarak, müşteriyi bilgilendirmek için halılar hazır olduğunda ve teslimata çıkarken müşteriye otomatik SMS almak istiyorum.
Kabul Kriterleri:
- Halı teslimata çıkmadan önce müşteriye otomatik SMS gönderilir.
- SMS içeriğinde sipariş durumu belirtilir.
> **Kanıt (Doğrulandı — Tur 12):** "Halılar hazır olunca ve teslimata çıkınca müşteriye otomatik SMS gitsin."

### US-7
Bir patron olarak, işletmenin finansal ve operasyonel kurallarını yönetmek için fiyat listesini ve iskontoları değiştirmek istiyorum.
Kabul Kriterleri:
- Fiyat listesi ve iskontolar sadece yetkili patron tarafından güncellenebilir.
- Değişiklikler denetim kaydına işlenir.
> **Kanıt (Doğrulandı — Tur 16):** "Fiyat listesini ve iskontoyu sadece patron değiştirebilsin."

### US-8
Bir servis şoförü olarak, iş akışını kesintisiz sürdürmek için internet çekmeyen yerlerde kayıt girmek ve bağlantı geldiğinde senkronize etmek istiyorum.
Kabul Kriterleri:
- Mobil uygulama çevrimdışı modda çalışabilmelidir.
- Bağlantı geldiğinde yerel kayıtlar çakışmasız senkronize edilmelidir.
> **Kanıt (Doğrulandı — Tur 14):** "Şoförler bodrum katta apartman girişinde internet çekmeyince kayıt giremiyo, internet yokken de çalışsın sonra atsın merkeze."

### US-9
Bir servis şoförü olarak, iş yükünü yönetmek için sadece kendi rotasındaki müşterileri görebilmek istiyorum.
Kabul Kriterleri:
- Sistem, şoförün atanmış rotasına göre müşteri listesini filtreler.
- Yetkisiz rotalardaki müşteriler şoför tarafından görünmez.
> **Kanıt (Doğrulandı — Tur 16):** "Şoförler sadece kendi rotalarındaki müşterileri görsün."

### US-10
Bir servis şoförü olarak, iş akışını hızlandırmak için günde 300 sipariş yoğunluğunda sistemin çökmemesini sağlamak istiyorum.
Kabul Kriterleri:
- Sistem, yüksek eşzamanlı işlem yükünü yönetebilmelidir.
- Veri tabanı kilitlemeleri minimumda tutulmalıdır.
> **Kanıt (Doğrulandı — Tur 16):** "Bayram öncesi günde 300 sipariş geliyo, sistem çökmesin."

### US-11
Bir servis şoförü olarak, müşteri bilgilerini kaydetmek için müşteri adı, telefon ve açık adres bilgilerini sisteme girmek istiyorum.
Kabul Kriterleri:
- Müşteri adı, telefon ve açık adres bilgileri doğru kaydedilmeli.
- Sistem, müşteri bilgilerini doğru bir şekilde tutmalıdır.
> **Kanıt (Doğrulandı — Tur 8):** "Müşteri adı, telefonu, açık adresi, halının cinsi (makine mi yün mü ipek mi), metrekaresi, adet sayısı, toplam tutar bi de halıda yırtık ya da çıkmayan leke varsa alırken çekilen fotoğrafı."

### US-12
Bir servis şoförü olarak, sipariş verilerini muhasebele aktarmak için aylık faturaları Mikro muhasebe programına aktarmak istiyorum.
Kabul Kriterleri:
- Mikro muhasebe programı ile entegrasyon sağlanmalıdır.
- Tüm faturalar Mikro muhasebe programına aktarılabilmelidir.
> **Kanıt (Doğrulandı — Tur 12):** "Aylık faturalar da Mikro muhasebe programına aktarılsın."

### US-13
Bir servis şoförü olarak, internet kesintilerinde veri kaydetmek için internet bağlantısı yokken kayıt oluşturup sonradan senkronize etmek istiyorum.
Kabul Kriterleri:
- Sistem, internet bağlantısı kesildiğinde veri kaydetme özelliğine sahip olmalıdır.
- Kayıtlar, internet geldiğinde merkeze otomatik olarak gönderilmelidir.
> **Kanıt (Doğrulandı — Tur 14):** "Şoförler bodrum katta apartman girişinde internet çekmeyince kayıt giremiyo, internet yokken de çalışsın sonra atsın merkeze."

## Gizli Gereksinimler
- **KVKK ve Kişisel Veri Güvenliği:** Müşteri adı, telefon, açık adres ve hasar/leke fotoğrafları gibi kişisel ve özel nitelikli veriler KVKK uyarınca şifrelenerek saklanmalı ve yetkisiz erişime kapatılmalıdır. *(Kural: `kvkk_hassas_veri`)*
- **Rol Bazlı Yetkilendirme (RBAC):** Sistem, tanımlanan rollere (Çağrı Merkezi, Şoför, Patron, Yıkama Ekibi) göre ekran ve veri erişim sınırlarını kesin olarak uygulamalıdır. *(Kural: `rbac_yetkilendirme`)*
- **Denetim Kaydı (Audit Log):** Fiyat listesi, iskontolar, halı cinsine göre yıkama onayı ve hasar/leke kayıtları gibi kritik veriler kim tarafından, ne zaman ve hangi değerden hangi değere değiştirildiğine dair değiştirilemez loglanmalıdır. *(Kural: `denetim_kaydi_audit`)*
- **Eşzamanlılık ve Çakışma Kontrolü:** Bayram öncesi gibi yoğun dönemlerde birden fazla kullanıcının aynı kayıt üzerinde işlem yapması durumunda veri çakışması engellenmeli ve veri bütünlüğü korunmalıdır. *(Kural: `eszamanlilik_cakisma`)*
- **Çevrimdışı Çalışma (Offline) ve Veri Senkronizasyonu:** Servis şoförlerinin bodrum kat gibi internet erişimi kısıtlı bölgelerde kayıt girebilmesi için verilerin cihazda yerel kuyrukta tutulması ve bağlantı geldiğinde çakışmasız senkronize edilmesi gerekmektedir. *(Kural: `cevrimdisi_senkronizasyon`)*
- **Yasal Belge Saklama ve Arşivleme:** Mikro muhasebe programına aktarılan faturalar ve tüm mali kayıtlar, yürürlükteki mevzuatın gerektirdiği yasal saklama süresi boyunca silinemez biçimde arşivlenmelidir. *(Kural: `yasal_saklama_arsiv`)*
- **Kritik İş Verilerinin Yedeklenmesi:** Müşteri, fatura, fotoğraf ve kayıt gibi kritik verilerin donanım arızası veya veri kaybına karşı düzenli ve otomatik olarak yedeklenmesini talep etmektedir. *(Kural: `yedekleme_kurtarma`)*
