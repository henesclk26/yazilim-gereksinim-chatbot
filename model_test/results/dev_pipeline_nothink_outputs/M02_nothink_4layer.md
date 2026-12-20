# M02 — think=False + 4 Katman (71.1s)

## User Story Listesi

### US-1
Bir ev sahibi olarak, finansal yükümlülüklerini düzenli yerine getirmek için aidat borcunu online kart ile ödeme imkanı sunmak istiyorum.
Kabul Kriterleri:
- Aidat son ödeme günü her ayın 15'idir.
- Gecikme durumunda aylık yüzde 5 gecikme tazminatı işler.
> **Kanıt (Doğrulandı — Tur 11):** "aylık aidat tahakkuk ediliyo, online kart ödemesi"

### US-2
Bir kiracı olarak, taşınma durumunda borç devrini sağlamak için kiracı çıkınca eski borç ev sahibine geçmesini sağlamak istiyorum.
Kabul Kriterleri:
- Borç devri, kiracı çıkışında otomatik olarak gerçekleşir.
> **Kanıt (Doğrulandı — Tur 9):** "Kiracı çıkınca eski borç ev sahibine geçer"

### US-3
Bir güvenlik olarak, misafir girişini güvenli bir şekilde kaydetmek için kapıda misafir plakası ve daire no girerek sakine onay bildirimini göndermek istiyorum.
Kabul Kriterleri:
- Misafir aracı 24 saatten fazla kalırsa güvenliğe uyarı düşer.
> **Kanıt (Doğrulandı — Tur 15):** "Güvenliğin kapıda misafir plakası ve daire no girmesi, daire sakinine onay bildirimi gitmesi"

### US-4
Bir ev sahibi olarak, ortak alan kullanımını planlamak için ortak alan rezervasyonu yaparak kullanım hakkını kullanmak istiyorum.
Kabul Kriterleri:
- Bir daire ortak alan için haftada en fazla 2 saat rezervasyon yapabilir.
> **Kanıt (Doğrulandı — Tur 27):** "Ortak alan (tenis kortu, toplantı odası) rezervasyonu"

### US-5
Bir teknik bakım ekibi olarak, arıza bildirimlerini yönetmek için sakinin arıza bildirimini alıp arızayı gidererek kaydı kapatmak istiyorum.
Kabul Kriterleri:
- Arıza kaydı, blok, daire no, metrekare bilgilerini içermelidir.
> **Kanıt (Doğrulandı — Tur 5):** "Sakin arıza bildiriyo mesela asansör bozuldu ya da su sızıntısı var, teknik ekip gidip yapıyo kapatıyo."

### US-6
Bir yönetim kurulu olarak, yıl sonu mali durumunu şeffafça görmek için yıl sonu genel kurul için kalem kalem gelir-gider bilançosu raporunu çıkarmak istiyorum.
Kabul Kriterleri:
- Rapor, tüm genel gelir-gider kayıtlarını içermelidir.
> **Kanıt (Doğrulandı — Tur 21):** "Yıl sonu genel kurul için kalem kalem gelir-gider bilançosu raporu çıkarılması"

### US-7
Bir muhasebe görevlisi olarak, finansal işlemleri otomatikleştirmek için aylık aidat tahakkukunu gerçekleştirip banka hareketlerini otomatik eşleştirmek istiyorum.
Kabul Kriterleri:
- Sistem, banka hesap hareketleri entegrasyonunu kullanır.
> **Kanıt (Doğrulandı — Tur 11):** "Aylık aidat tahakkuku, banka hesap hareketlerinin otomatik eşleştirilmesi"

### US-8
Bir ev sahibi olarak, kendi mali durumunu kontrol etmek için sadece kendi dairesine ait borç ve genel site gelir-giderini görüntülemek istiyorum.
Kabul Kriterleri:
- Kullanıcı, sadece kendi daire verilerini görebilir.
> **Kanıt (Doğrulandı — Tur 23):** "Komşu komşunun borcunu göremez; herkes kendi dairesini ve genel gelir-gideri görsün."

### US-9
Bir ev sahibi olarak, sistemden kolayca faydalanmak için yaşlı sakinler için büyük yazılı ve sade bir telefon ekranı ile arayüzü kullanmak istiyorum.
Kabul Kriterleri:
- Arayüz, yaşlı kullanıcılar için sade ve büyük yazılı olmalıdır.
> **Kanıt (Doğrulandı — Tur 17):** "Sitede yaşlı sakinlerimiz de var, çok karışık olmasın, büyük yazılı sade bir telefon ekranı olsa herkes rahat kullanır."

### US-10
Bir ev sahibi olarak, sistem kesintisi yaşamadan hizmet almak için aidat son gününde 200 eşzamanlı kullanıcıda kilitlenmeden 7/24 çalışmak istiyorum.
Kabul Kriterleri:
- Sistem, aidat son gününde 200 eşzamanlı kullanıcıyı desteklemelidir.
> **Kanıt (Doğrulandı — Tur 25):** "Aidat son gününde 200 kişi birden girip ödeme yapıyo, o gün site kilitlenmesin. Gece gündüz açık olsun."

### US-11
Bir ev sahibi olarak, online ödeme yapmak için aylık aidatları iyzico veya Param ile ödemek istiyorum.
Kabul Kriterleri:
- Sistem, iyzico veya Param entegrasyonları ile online ödeme kabul etmelidir.
- Aidat ödemeleri, belirlenen son ödeme gününde sorunsuz gerçekleşmelidir.
> **Kanıt (Doğrulandı — Tur 11):** "Online kredi kartıyla ödeme için de iyzico ya da Param olabilir"

### US-12
Bir ev sahibi olarak, önemli durumları anında öğrenmek için kritik olaylar için SMS ile bildirim göndermek istiyorum.
Kabul Kriterleri:
- Sistem, kritik olaylar için SMS servisi üzerinden bildirim göndermelidir.
- SMS bildirimleri, tüm kullanıcı gruplarına ulaşacak şekilde yapılandırılmalıdır.
> **Kanıt (Doğrulandı — Tur 11):** "Online kredi kartıyla ödeme için de iyzico ya da Param olabilir, bir de SMS."

### US-13
Bir ev sahibi olarak, borç gizliliğini korumak için sadece kendi daire borcunu görmek istiyorum.
Kabul Kriterleri:
- Her kullanıcı, yalnızca kendi daire numarasına ait borç bilgilerini görebilmelidir.
- Güvenlik personeli, mali verileri kesinlikle görmemelidir.
> **Kanıt (Doğrulandı — Tur 23):** "Ama komşu komşunun borcunu göremez; herkes kendi dairesini ve genel gelir-gideri görür"

### US-14
Bir ev sahibi olarak, ortak kullanım alanlarının etkin yönetimi için ortak alanları rezervasyon sistemi üzerinden yönetmek istiyorum.
Kabul Kriterleri:
- Tenis kortu ve toplantı odası gibi ortak alanlar rezervasyon sistemi ile yönetilmelidir.
- Her daire, haftalık toplam 2 saat ile sınırlı ortak alan rezervasyonu yapabilmelidir.
> **Kanıt (Doğrulandı — Tur 27):** "Ortak alan rezervasyonu da olsun, mesela tenis kortu veya toplantı odası; bir daire haftada en fazla 2 saat ayırabilsin."

## Gizli Gereksinimler
- **KVKK ve Kişisel Veri Güvenliği:** Daire sakinlerinin telefon ve araç plakası gibi kişisel verileri KVKK gereği şifreli saklanmalı ve erişim denetimi sağlanmalıdır. *(Kural: `kvkk_hassas_veri`)*
- **Rol Bazlı Yetkilendirme (RBAC):** Sistemdeki tüm roller (Yönetim Kurulu, Muhasebe, Güvenlik vb.) arasında veri erişim sınırları kesin olarak ayrıştırılmalıdır. *(Kural: `rbac_yetkilendirme`)*
- **Denetim Kaydı (Audit Log):** Aidat borcu devri, borç durumu veya herhangi bir veri değişikliği kim tarafından ne zaman yapıldığı loglanmalıdır. *(Kural: `denetim_kaydi_audit`)*
- **Eşzamanlılık ve Çakışma Kontrolü:** Aidat son gününde 200 kullanıcının aynı anda işlem yapması durumunda sistemin kilitlenmemesi için eşzamanlılık kontrolü yapılmalıdır. *(Kural: `eszamanlilik_cakisma`)*
- **Yasal Belge Saklama ve Arşivleme:** Aidat ödemeleri ve gelir-gider kayıtları, yasal mevzuata uygun olarak silinemez biçimde arşivlenmelidir. *(Kural: `yasal_saklama_arsiv`)*
- **Düzenli Yedekleme ve Felaket Kurtarma:** Tüm finansal ve operasyonel veriler (aidat, arıza kayıtları) veri kaybına karşı düzenli ve otomatik yedeklenmelidir. *(Kural: `yedekleme_kurtarma`)*
- **Sürümleme ve Geçmiş Kayıt Koruma:** Fiyat listesi, sözleşme, tasarım dosyası veya mali dönem geçişlerinde (örneğin yıl sonu) tüm kayıtların (arıza geçmişi, aidat ödeme geçmişi, sözleşme versiyonları) bozulmadan, izlenebilir bir şekilde sürümlenmesi ve geçmişe dönük erişilebilir olması gerekmektedir. *(Kural: `surumleme_donem_devri`)*
