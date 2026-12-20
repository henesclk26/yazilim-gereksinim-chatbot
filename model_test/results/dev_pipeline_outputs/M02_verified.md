# M02 — 4 Katmanlı Doğrulamalı Rapor (97.31s)

- Tetiklenen kurallar: kvkk_hassas_veri, rbac_yetkilendirme, denetim_kaydi_audit, eszamanlilik_cakisma, yasal_saklama_arsiv, yedekleme_kurtarma, surumleme_donem_devri
- İlk eksik: 3 → Kapsama döngüsü sonrası: 0
- Doğrulanan story: 14/15 | Totoloji onarımı: 0

## User Story Listesi

### US-1
Bir kiracı olarak, yaşadığı dairede oluşan arızayı hızlıca bildirmek için arıza bildirimini sisteme kaydetmek istiyorum.
Kabul Kriterleri:
- Arıza bildirimi blok, daire no ve arızanın tam yerini içermelidir.
- Teknik Bakım Ekibi arızayı giderdikten sonra kaydı kapatabilmelidir.
> **Kanıt (Doğrulandı — Tur 5):** "Sakin arıza bildiriyo mesela asansör bozuldu ya da su sızıntısı var"

### US-2
Bir ev sahibi olarak, aylık aidat borcunu kolayca ödemek için online kart ödemesi yapmak istiyorum.
Kabul Kriterleri:
- Ödeme, iyzico veya Param entegrasyonları üzerinden gerçekleştirilebilir.
- Aidat son ödeme günü her ayın 15'idir.
> **Kanıt (Doğrulandı — Tur 11):** "Online kredi kartıyla ödeme için de iyzico ya da Param olabilir"

### US-3
Bir kiracı olarak, taşınma durumunda borç sorumluluğunu devretmek için borç devrini ev sahibine aktarmak istiyorum.
Kabul Kriterleri:
- Kiracı çıkış kaydı ile borç otomatik olarak ev sahibine devredilmelidir.
- Borç devri işlemi muhasebe görevlisi tarafından onaylanmalıdır.
> **Kanıt (Doğrulandı — Tur 9):** "Kiracı çıkınca eski borç ev sahibine geçer"

### US-4
Bir güvenlik olarak, misafir girişini güvenli bir şekilde yönetmek için misafir plakasını ve daire numarasını sisteme girmek istiyorum.
Kabul Kriterleri:
- Misafir girişi yapıldığında daire sakinine onay bildirimi gitmelidir.
- Misafir aracı 24 saatten fazla kalırsa güvenliğe uyarı düşmelidir.
> **Kanıt (Doğrulandı — Tur 15):** "Güvenlik kapıda gelen misafirin plakasını ve hangi daireye geldiğini yazıyo"

### US-5
Bir ev sahibi olarak, ortak alanları planlı kullanmak için ortak alan rezervasyonu yapmak istiyorum.
Kabul Kriterleri:
- Bir daire ortak alan için haftada en fazla 2 saat rezervasyon yapabilir.
- Rezervasyon talepleri sistem üzerinden yönetilmelidir.
> **Kanıt (Doğrulandı — Tur 27):** "Ortak alan rezervasyonu da olsun, mesela tenis kortu veya toplantı odası"

### US-6
Bir yönetim kurulu olarak, yıl sonu mali şeffaflığı sağlamak için genel kurul için kalem kalem gelir-gider bilançosu raporu çıkarmak istiyorum.
Kabul Kriterleri:
- Rapor, tüm gelir ve gider kayıtlarını detaylı olarak içermelidir.
- Rapor, genel kurul toplantısı için hazır olmalıdır.
> **Kanıt (Doğrulandı — Tur 21):** "Yıl sonunda genel kurulda tüm gelir gider bilançosunu kalem kalem sakinlere şeffafça göstermek istiyoruz"

### US-7
Bir muhasebe görevlisi olarak, finansal verileri otomatik senkronize etmek için banka hesap hareketlerini otomatik eşleştirmek istiyorum.
Kabul Kriterleri:
- Sistem, banka hesap hareketlerini entegrasyon yoluyla çekmelidir.
- Otomatik eşleştirme, aidat ve demirbaş ödemeleri için yapılmalıdır.
> **Kanıt (Doğrulandı — Tur 11):** "Banka hesap hareketlerini çekip otomatik eşleştirse süper olur"

### US-8
Bir ev sahibi olarak, kendi finansal durumunu takip etmek için sadece kendi dairesine ait borç ve genel site gelir-giderini görüntülemek istiyorum.
Kabul Kriterleri:
- Kullanıcı, sadece kendi daire numarasına ait borç bilgilerini görebilmelidir.
- Kullanıcı, genel site gelir-gider raporuna erişebilmelidir.
> **Kanıt (Doğrulandı — Tur 23):** "Ama komşu komşunun borcunu görmesin, herkes sadece kendi dairesini ve genel site gelir-giderini görsün"

### US-9
Bir ev sahibi olarak, sistem kullanımını kolaylaştırmak için yaşlılar için büyük yazılı ve sade bir arayüz kullanmak istiyorum.
Kabul Kriterleri:
- Arayüz, yaşlı kullanıcılar için sade ve büyük yazılı olmalıdır.
- Sistem, temel işlevleri internet bağlantısı kesildiğinde sürdürebilmelidir.
> **Kanıt (Doğrulandı — Tur 17):** "Sitede yaşlı sakinlerimiz de var, çok karışık olmasın, büyük yazılı sade bir telefon ekranı olsa herkes rahat kullanır"

### US-10
Bir güvenlik olarak, misafir takibini otomatikleştirmek için misafir plakasının 24 saatlik kalma süresini takip etmek istiyorum.
Kabul Kriterleri:
- Sistem, misafir plakasının giriş saatini kaydetmelidir.
- 24 saat sınırını aşan araçlar için güvenlik ekibine uyarı gönderilmelidir.
> **Kanıt (Doğrulandı — Tur 13):** "Misafir aracı 24 saatten fazla kalırsa güvenliğe uyarı düşsün"

### US-11
Bir teknik bakım ekibi olarak, arıza bildirimlerini yönetmek için arıza kaydını inceleyip arızayı giderek kapatmak istiyorum.
Kabul Kriterleri:
- Teknik ekip, arıza kaydının detaylarını (blok, daire no) görebilmelidir.
- Arıza giderildikten sonra kayıt 'kapalı' olarak güncellenmelidir.
> **Kanıt (Doğrulandı — Tur 5):** "Sakin arıza bildiriyo mesela asansör bozuldu ya da su sızıntısı var, teknik ekip gidip yapıyo kapatıyo"

### US-12
Bir muhasebe görevlisi olarak, finansal süreçleri yönetmek için aylık aidat ve demirbaş ödemelerini sisteme kaydetmek istiyorum.
Kabul Kriterleri:
- Sistem, aidat ve demirbaş ödemelerini kayıt altına almalıdır.
- Aidat son ödeme günü 15'i geçilirse aylık %5 gecikme tazminatı uygulanmalıdır.
> **Kanıt (Doğrulandı — Tur 7):** "Blok, daire no, metrekare, ev sahibi ve varsa kiracı bilgileri, araç plakaları, bir de aylık aidat ve ekstra demirbaş ödemeleri tutulacak"

### US-13 `[TEYİT GEREKLİ]`
Bir ev sahibi olarak, aidat ödeme sürecini sorunsuz tamamlamak için sistem, ödeme yaparken SMS servisi entegrasyonunu kullanarak kullanıcıya bildirim göndermelidir istiyorum.
Kabul Kriterleri:
- Ödeme başarılı olduğunda SMS gönderilir.
- SMS servisi ile başarılı bir şekilde entegre olur.
> **Kanıt (Teyit gerekli — eşleşmedi):** "SMS"

### US-14
Bir ev sahibi olarak, finansal gizliliğini korumak için sistem, kullanıcıya yalnızca kendi daire borcunu ve genel site gelir-giderini göstermeli; komşunun borç bilgilerini gizlemelidir istiyorum.
Kabul Kriterleri:
- Kullanıcı A, Kullanıcı B'nin borç detaylarını göremez.
- Kullanıcı A, sadece kendi daire borcunu görebilir.
> **Kanıt (Doğrulandı — Tur 23):** "komşu komşunun borcunu göremez; herkes kendi dairesini ve genel gelir-gideri görür"

### US-15
Bir teknik bakım ekibi olarak, sistem kesintisi yaşamadan hizmet sunmak için sistem, aidat son gününde (aylık 15'i) 200 eşzamanlı kullanıcı yükü altında kilitlenmeden 7/24 çalışmalıdır istiyorum.
Kabul Kriterleri:
- Sistem, 200 eşzamanlı kullanıcıya %99.9 çalışma süresi sunar.
- Aidat son günü sistemde performans düşüşü gözlemlenmez.
> **Kanıt (Doğrulandı — Tur 25):** "Aidatlar her ayın 15'i artık. Aidat son gününde 200 kişi birden girip ödeme yapıyo, o gün site kilitlenmesin. Gece gündüz açık olsun."

## Gizli Gereksinimler
- **Kişisel Veri Güvenliği ve KVKK Uyumu:** Sistemde tutulan telefon, plaka ve daire bilgileri gibi kişisel veriler, KVKK gereği şifrelenerek saklanmalı ve yalnızca yetkili rollere açılmalıdır. *(Kural: `kvkk_hassas_veri`)*
- **Rol Bazlı Erişim Kontrolü (RBAC):** Güvenlik, mali verileri görmez; ev sahibi komşusunun borcunu göremez. Bu, tüm kullanıcı rolleri arasında kesin veri erişim sınırlarının tanımlanmasını gerektirir. *(Kural: `rbac_yetkilendirme`)*
- **Denetim Kaydı (Audit Log) Zorunluluğu:** Borç devri, aidat ödeme durumu ve genel kurul raporu gibi kritik finansal ve hukuki işlemlerin kim tarafından, ne zaman ve hangi değerle değiştirildiğinin loglanması zorunludur. *(Kural: `denetim_kaydi_audit`)*
- **Yüksek Eşzamanlılık ve Performans Garantisi:** Aidat son ödeme günü gibi yoğun dönemlerde (200 eşzamanlı kullanıcı), sistemin kilitlenmeden 7/24 kesintisiz çalışması için veritabanı kilitleme ve yük yönetimi mimarisi gereklidir. *(Kural: `eszamanlilik_cakisma`)*
- **Yasal Finansal Belge Arşivleme:** Aidat, demirbaş ve gelir-gider kayıtları, yasal mevzuat gereği silinemez biçimde arşivlenmeli ve genel kurul raporları bu kayıtlara dayanmalıdır. *(Kural: `yasal_saklama_arsiv`)*
- **Veri Bütünlüğü ve Felaket Kurtarma:** Tüm finansal veriler, arıza kayıtları ve misafir giriş logları, donanım arızalarına karşı düzenli ve otomatik yedekleme mekanizması ile korunmalıdır. *(Kural: `yedekleme_kurtarma`)*
- **Mali Dönem Geçişi ve Geçmiş Koruma:** Aidat son ödeme tarihi gibi iş kurallarındaki değişiklikler (10'dan 15'e geçiş gibi) geçmiş kayıtları bozmadan, yeni kurallarla yönetilmelidir. *(Kural: `surumleme_donem_devri`)*
