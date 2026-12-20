# M02 — gemma4_e4b_think_json (warm=47.48s, think_chars=4304)

## User Story Listesi

### US-1
Bir site sakini olarak, aidat borcunu zamanında ödemek için aylık aidat tahakkukunu takip etmek istiyorum.
Kabul Kriterleri:
- Aidat ödeme son günü her ayın 15'i olarak belirlenir.
- Ödeme gecikmesi durumunda aylık %5 gecikme tazminatı otomatik uygulanır.

### US-2
Bir site yöneticisi olarak, site genelindeki finansal şeffaflığı sağlamak için yıl sonu genel kurul raporunu oluşturmak istiyorum.
Kabul Kriterleri:
- Rapor, tüm gelir ve gider kalemlerini detaylı olarak göstermelidir.
- Rapor, tüm sakinlerin erişimine sunulmalıdır.

### US-3
Bir site sakini olarak, arıza taleplerini hızlıca iletmek için arıza bildiriminde gerekli tüm bilgileri girmek istiyorum.
Kabul Kriterleri:
- Bildirimde blok, daire no, metrekare ve arızanın tam yeri belirtilmelidir.
- Bildirim, teknik ekibe otomatik olarak atanmalıdır.

### US-4
Bir kapı güvenlik görevlisi olarak, misafir girişini güvenli bir şekilde kaydetmek için misafir plakasını ve daire bilgisini sisteme girmek istiyorum.
Kabul Kriterleri:
- Misafir girişi, plaka ve daire bilgisi ile kaydedilmelidir.
- Misafir 24 saatten fazla siteden çıkmazsa güvenlik görevisine uyarı düşmelidir.

### US-5
Bir site sakini olarak, misafir girişini onaylamak için kapıdaki güvenlik bildirimini alıp onaylamak istiyorum.
Kabul Kriterleri:
- Misafir bilgileri (ad, giriş saati) sakinin telefonuna bildirim olarak düşmelidir.
- Sakinin onayı, misafirin siteye girişini onaylamalıdır.

### US-6
Bir site yöneticisi olarak, ortak alan kullanımını düzenlemek için ortak alan rezervasyonu yapmak istiyorum.
Kabul Kriterleri:
- Bir daire haftada en fazla 2 saat ortak alan kullanabilmelidir.
- Rezervasyon talepleri ilgili yetkili tarafından onaylanmalıdır.

### US-7
Bir site yöneticisi olarak, borç devrini yönetmek için kiracı çıkışında borcu ev sahibine aktarmak istiyorum.
Kabul Kriterleri:
- Kiracı borçları, çıkış işlemiyle ev sahibine otomatik olarak devredilmelidir.
- Borç devri işlemi, muhasebe görevlisi tarafından onaylanmalıdır.

### US-8
Bir site yöneticisi olarak, site sakinlerine bilgi ulaştırmak için duyuruları farklı kanallardan iletmek istiyorum.
Kabul Kriterleri:
- Duyurular, uygulama içi bildirim, e-posta ve SMS kanalları üzerinden gönderilmelidir.
- Duyuru içeriği, hedef kullanıcı grubuna göre filtrelenebilmelidir.

### US-9
Bir site sakini olarak, sistemi kolay kullanmak için yaşlılar için sade arayüz kullanmak istiyorum.
Kabul Kriterleri:
- Arayüz, büyük yazılar ve sade navigasyon içermelidir.
- Temel işlevler, karmaşık menüler olmadan erişilebilir olmalıdır.

### US-10
Bir site yöneticisi olarak, ödeme işlemlerini otomatikleştirmek için banka ve ödeme sistemleriyle entegre olmak istiyorum.
Kabul Kriterleri:
- Banka hesap hareketleri otomatik çekilip aidat ödemeleriyle eşleştirilmelidir.
- Ödeme işlemleri iyzico veya Param gibi online ödeme sistemleri üzerinden yapılabilmelidir.

## Gizli Gereksinimler
- **Rol Bazlı Yetkilendirme (RBAC):** Muhasebe, güvenlik ve sakinler gibi her rolün, kendi yetki sınırları dışındaki verilere (örneğin güvenlik görevlisinin mali verileri görmemesi) erişimi kesinlikle engellenmelidir.
- **KVKK ve Kişisel Veri Güvenliği:** Tüm kişisel veriler (isim, adres, araç plakası, telefon) şifrelenerek saklanmalı ve yetkisiz erişime karşı korunmalıdır.
- **Denetim Kaydı (Audit Log):** Özellikle finansal işlemler, borç devirleri ve genel kurul kararları gibi kritik veriler üzerinde kimin, ne zaman ve hangi değişikliği yaptığını gösteren detaylı bir kayıt tutulmalıdır.
- **Eşzamanlılık ve Performans Kontrolü:** Aidat ödeme son günü gibi yoğun dönemlerde (örneğin 200 kişinin aynı anda işlem yapması) sistemin çakışma yaşamadan ve hızlı yanıt vererek çalışması sağlanmalıdır.
- **Çevrimdışı Mod ve Veri Bütünlüğü:** İnternet bağlantısı kesildiğinde, arıza bildirimi gibi temel işlevlerin yerel olarak kaydedilmesi ve bağlantı geldiğinde senkronize edilmesi gerekmektedir.
- **Veri Versiyonlama ve Geçmiş Takibi:** Aidat borcu, kiracı bilgisi veya ortak alan kuralları gibi kritik veriler güncellendiğinde, eski durumun (versiyonun) kaybolmaması ve denetlenebilmesi için geçmiş kayıtları tutulmalıdır.

