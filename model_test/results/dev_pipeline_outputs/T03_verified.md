# T03 — 4 Katmanlı Doğrulamalı Rapor (112.17s)

- Tetiklenen kurallar: kvkk_hassas_veri, rbac_yetkilendirme, denetim_kaydi_audit, eszamanlilik_cakisma, yasal_saklama_arsiv, yedekleme_kurtarma, surumleme_donem_devri, hesap_ve_link_guvenligi
- İlk eksik: 3 → Kapsama döngüsü sonrası: 0
- Doğrulanan story: 16/16 | Totoloji onarımı: 3

## User Story Listesi

### US-1
Bir Öğretmen olarak, öğrenci katılımını düzenli olarak kaydetmek için ders bazında yoklama kaydı tutmak istiyorum.
Kabul Kriterleri:
- Yoklama, ders bazında alınabilmelidir.
- Yoklama kayıtları devamsızlık takibine esas alınır.
> **Kanıt (Doğrulandı — Tur 6):** "Öğretmen her derste yoklama alıyor."

### US-2
Bir Öğretmen olarak, öğrencilere ödev vermek ve teslimatları puanlamak için ödev tanımlamak, öğrenci dosya yüklemesini kabul etmek ve puan vermek istiyorum.
Kabul Kriterleri:
- Ödev tesliminde dosya yükleme özelliği bulunmalıdır.
- Öğretmen, teslim edilen ödevlere puan girebilmelidir.
> **Kanıt (Doğrulandı — Tur 10):** "Öğretmen ödev verir, öğrenci teslim eder, öğretmen puanlar. Dosya yükleyebilsinler."

### US-3
Bir Öğrenci olarak, ödev sorumluluğunu yerine getirmek için ödev dosyasını sisteme yükleyip teslim etmek istiyorum.
Kabul Kriterleri:
- Öğrenci, ödev teslimini dosya yükleyerek gerçekleştirebilmelidir.
- Teslim edilen ödevler öğretmen tarafından puanlanabilir olmalıdır.
> **Kanıt (Doğrulandı — Tur 10):** "Öğretmen ödev verir, öğrenci teslim eder, öğretmen puanlar."

### US-4
Bir Öğretmen olarak, öğrencilerin devamsızlık durumunu takip etmek için devamsızlık sayısına göre otomatik bildirim tetiklemek istiyorum.
Kabul Kriterleri:
- Devamsızlık 10 günü geçtiğinde veliye bildirim gönderilir.
- Devamsızlık 20 günü geçtiğinde müdüre bildirim gönderilir.
> **Kanıt (Doğrulandı — Tur 6):** "Devamsızlık 10 günü geçince veliye, 20 günü geçince müdüre otomatik bildirim gitsin."

### US-5
Bir Öğretmen olarak, öğrencilerin dönem notlarını girmek için yılda iki sınav ve bir performans notu girerek not kaydı oluşturmak istiyorum.
Kabul Kriterleri:
- Not girişi, sınav ve performans notları ile yapılmalıdır.
- Dönem notu, sınav ortalamasının %70'i ile performansın %30'u üzerinden hesaplanır.
> **Kanıt (Doğrulandı — Tur 8):** "Her dersten yılda iki sınav ve bir performans notu var."

### US-6
Bir Muhasebe olarak, taksit tahsilatlarını takip etmek için yıllık ücretin 10 taksitini takip etmek ve geciken velilere hatırlatma göndermek istiyorum.
Kabul Kriterleri:
- Ücret 10 taksitte, her ayın 5'inde tahsil edilir.
- Geciken velilere otomatik hatırlatma gönderilir.
> **Kanıt (Doğrulandı — Tur 14):** "Muhasebe taksit tahsilatını takip eder, geciken velilere hatırlatma gitsin."

### US-7
Bir Muhasebe olarak, aile içi kullanım teşvikini artırmak için kardeş veli hesaplarına %10 indirim uygulamak istiyorum.
Kabul Kriterleri:
- Kardeş indirimi, toplam ücret üzerinden %10 oranında uygulanır.
> **Kanıt (Doğrulandı — Tur 14, Tur 16):** "Kardeş indirimi yüzde 10."

### US-8
Bir Veli olarak, öğretmenlerle iletişim kurmak için bireysel mesajlaşma yoluyla öğretmenlerle yazışmak istiyorum.
Kabul Kriterleri:
- Mesai saatleri dışında veli/öğretmen mesaj bildirimi gönderilmez.
> **Kanıt (Doğrulandı — Tur 12):** "Duyuru ve bireysel veli-öğretmen mesajlaşması."

### US-9
Bir Veli olarak, kendi çocuğunun verilerini güvenle görüntülemek için sadece kendi çocuğunun notlarını ve devamsızlıklarını salt okunur olarak görüntülemek istiyorum.
Kabul Kriterleri:
- Veli, yalnızca kendi çocuğuna ait verileri görüntüleyebilir.
- Öğrenci notları ve devamsızlıkları salt okunur olarak sunulur.
> **Kanıt (Doğrulandı — Tur 20):** "Veliler yalnızca kendi çocuğunu görsün, kardeşler tek hesapta çıksın."

### US-10
Bir Muhasebe olarak, ödemeleri sisteme entegre etmek için iyzico ödeme sistemi üzerinden ücret tahsilatı gerçekleştirmek istiyorum.
Kabul Kriterleri:
- Ödeme işlemleri iyzico entegrasyonu ile yapılmalıdır.
> **Kanıt (Doğrulandı — Tur 16):** "Ödeme için iyzico kullanacağız."

### US-11
Bir İdare (müdür ve müdür yardımcısı) olarak, dönem notlarını kesinleştirmek için dönem not girişi kilitlendikten sonra değişiklik yapma yetkisine sahip olmak istiyorum.
Kabul Kriterleri:
- Dönem not girişi, dönem kapanışında kilitlenir.
- Not girişi kilidini yalnızca müdür yardımcısı değiştirebilir.
> **Kanıt (Doğrulandı — Tur 8):** "Dönem kapanınca not girişi kilitlensin, sonra sadece müdür yardımcısı değiştirebilsin."

### US-12
Bir Veli olarak, notları MEB e-Okul'a aktarmak için sistemdeki not verilerini MEB e-Okul'a aktarmak istiyorum.
Kabul Kriterleri:
- Sistem, not verilerini MEB e-Okul'a aktarma entegrasyonuna sahip olmalıdır.
> **Kanıt (Doğrulandı — Tur 16):** "Notlar MEB e-Okul'a elle giriliyor, aktarılabilirse süper olur."

### US-13
Bir Öğrenci olarak, sistemde kesintisiz erişim sağlamak için yıl boyunca ve özellikle sınav haftalarında sisteme kesintisiz erişim sağlamak istiyorum.
Kabul Kriterleri:
- Sistem, yıl boyunca kesintisiz erişim sağlamalıdır.
- Sınav haftalarında erişim performansı yüksek olmalıdır.
> **Kanıt (Doğrulandı — Tur 20):** "Sistem yıl boyunca açık olsun, özellikle sınav haftalarında."

### US-14
Bir Veli olarak, kendi çocuğunun bilgilerini güvenle görüntüleyebilsin için sistem, velinin yalnızca kendi kayıtlı çocuğuna ait verileri göstermelidir istiyorum.
Kabul Kriterleri:
- Veli girişi yapıldığında, sistem sadece o veliye atanmış öğrencileri listelemelidir.
- Birden fazla çocuğu olan veli, tüm çocuklarını tek bir veli hesabı altında görebilmelidir.
> **Kanıt (Doğrulandı — Tur 20):** "Veliler yalnızca kendi çocuğunu görsün, kardeşler tek hesapta çıksın."

### US-15
Bir Veli olarak, önemli olaylar hakkında anlık bilgilendirme alabilsin için sistem, belirlenen kurallara göre velilere SMS ile otomatik bildirim göndermelidir istiyorum.
Kabul Kriterleri:
- Devamsızlık 10 günü geçtiğinde veliye SMS gönderilmelidir.
- Devamsızlık 20 günü geçtiğinde müdüre SMS gönderilmelidir.
> **Kanıt (Doğrulandı — Tur 6, Tur 12, Tur 16):** "Bildirim için de SMS."

### US-16
Bir Veli olarak, yoğun dönemlerde kesintisiz hizmet alabilsin için sistem, karne gününde 450 eşzamanlı veli erişim yükünü sorunsuz yönetebilmelidir istiyorum.
Kabul Kriterleri:
- Sistem, en az 450 eşzamanlı kullanıcı yükünü %99.9 başarı oranıyla kaldırabilmelidir.
> **Kanıt (Doğrulandı — Tur 18):** "Karne gününde 450 veli aynı anda giriyor. Sistem çökmesin."

## Gizli Gereksinimler
- **Kişisel Veri Güvenliği ve KVKK Uyumu:** Öğrenci ve velilere ait TC kimlik no, telefon, adres gibi kişisel veriler KVKK gereği şifreli saklanmalı ve erişim denetimi sağlanmalıdır. *(Kural: `kvkk_hassas_veri`)*
- **Rol Bazlı Erişim Kontrolü (RBAC):** Sistemdeki tüm kullanıcılar (Öğretmen, Veli, Muhasebe, İdare) için veri ve ekran erişim sınırları kesin olarak ayrıştırılmalıdır. *(Kural: `rbac_yetkilendirme`)*
- **Denetim Kaydı (Audit Log) Zorunluluğu:** Not girişi kilidi, indirim tanımlamaları ve ödev teslimatları gibi kritik işlemlerin kim tarafından, ne zaman ve hangi değerle yapıldığı loglanmalıdır. *(Kural: `denetim_kaydi_audit`)*
- **Yüksek Eşzamanlılık ve Performans Garantisi:** Karne gününde beklenen 450 eşzamanlı kullanıcı yükü altında sistemin çökmemesi için veri tabanı kilitleme ve performans optimizasyonu yapılmalıdır. *(Kural: `eszamanlilik_cakisma`)*
- **Yasal Belge Saklama ve Mevzuat Uyumu:** Muhasebe ve e-Okul entegrasyonları nedeniyle fatura, e-arşiv ve resmi not kayıtlarının mevzuat gereği silinemez biçimde arşivlenmesi zorunludur. *(Kural: `yasal_saklama_arsiv`)*
- **Veri Bütünlüğü ve Felaket Kurtarma:** Öğrenci ödev dosyaları, notlar ve finansal taksit kayıtları gibi kritik verilerin donanım arızalarına karşı düzenli ve otomatik yedeklenmesi sağlanmalıdır. *(Kural: `yedekleme_kurtarma`)*
- **Dönem ve Mali Dönem Geçiş Yönetimi:** Yıllık ücret taksitleri ve kardeş indirimi gibi mali kuralların dönemler arası değişikliklere rağmen geçmiş kayıtları bozmadan sürümlenmesi gerekir. *(Kural: `surumleme_donem_devri`)*
- **Harici Kullanıcı Güvenliği:** Velilerin sisteme erişimi, sadece kendi çocuğuna ait verileri görmesi kısıtlamasıyla, güvenli oturum yönetimi ve yetkilendirme ile sağlanmalıdır. *(Kural: `hesap_ve_link_guvenligi`)*
