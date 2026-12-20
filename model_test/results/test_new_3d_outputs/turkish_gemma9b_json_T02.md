## User Story Listesi

### US-1
Bir müşteri olarak, sevkiyatını takip edebilmek için mobil uygulamada gerçek zamanlı araç konumu ve durum bilgisi görmek istiyorum.
Kabul Kriterleri:
- Müşteri, kayıtlı telefonuna özel linkle araç konumunu haritada görebilsin
- Araç durumu (yola çıktı/teslim edildi) anlık güncellensin

### US-2
Bir operasyon uzmanı olarak, sevkiyat kaydı açarken zaman kaybetmemek için müşteri bilgilerini otomatik dolduran arama özelliği istiyorum.
Kabul Kriterleri:
- Müşteri adı, telefon veya sipariş numarasıyla kayıt açılabilsin
- Kayıt açıldığında depo ve araç durumu otomatik güncellensin

### US-3
Bir dispeçer olarak, uygun aracı hızlıca atayabilmek için araç kapasitesi ve şoför durumuna göre otomatik öneri istiyorum.
Kabul Kriterleri:
- Sistem, soğuk zincir gerektiren yükleri sadece frigorifik araca önersin
- Şoförün o gün çalışıp çalışmadığı otomatik kontrol edilsin

### US-4
Bir depocu olarak, yükleme sırasında hasarı önlemek için barkod okutunca yük bilgilerinin otomatik kaydedilmesi istiyorum.
Kabul Kriterleri:
- Barkod okutulduğunda eksik/hasarlı koli uyarısı versin
- Fotoğraf çekilmeden yükleme onaylanmasın

### US-5
Bir şoför olarak, teslimatta kâğıt irsaliye kullanmamak için mobil uygulamadan dijital imza atabilmek istiyorum.
Kabul Kriterleri:
- Alıcı telefonla imza attığında sistem otomatik bildirim göndersin
- İmza atılmazsa şoförün tekrar deneme sayısı 2 ile sınırlansın

### US-6
Bir satış müdürü olarak, anlaşmalı müşterilere özel fiyat uygulayabilmek için müşteri kartına özel fiyat listesi atayabilmek istiyorum.
Kabul Kriterleri:
- Fiyat listesi sadece satış müdürü tarafından düzenlenebilsin
- Anlaşmalı müşteri seçilince otomatik özel fiyatlar gözüksün

### US-7
Bir yönetici olarak, depoya dönen yükleri takip edebilmek için iade edilen yüklerin otomatik depoya kaydedilmesi istiyorum.
Kabul Kriterleri:
- Teslim edilemeyen yük anında depo stoklarına yansısın
- Depoya dönen yükler için otomatik bildirim gitsin

### US-8
Bir muhasebeci olarak, faturaları zamanında kesmek için ay sonunda tüm sevkiyatların otomatik faturalandırılması istiyorum.
Kabul Kriterleri:
- Tamamlanan sevkiyatlar için fatura otomatik oluşturulsun
- Fatura bilgileri Mikro muhasebe programına anlık aktarılsın

### US-9
Bir şoför olarak, internetsiz bölgelerde çalışabilmek için mobil uygulamada çevrimdışı mod istiyorum.
Kabul Kriterleri:
- Şoför, internet yokken durum güncellemesi yapabilsin
- Veriler internet çekince otomatik senkronize edilsin

### US-10
Bir yönetici olarak, performans raporlarını anlık görmek için gerçek zamanlı araç kullanım verileri istiyorum.
Kabul Kriterleri:
- Araç başına günlük çalışma süresi ve boşta kalma süresi raporlansın
- Gecikmeli teslimat oranı anlık hesaplansın

## Gizli Gereksinimler
- **KVKK Uyumu:** Kişisel veriler (müşteri iletişim, şoför bilgileri) şifrelenerek saklansın ve yalnızca yetkili personel görebilsin
- **Rol Bazlı Erişim Kontrolü:** Fiyat listesi düzenleme yetkisi sadece satış müdürüne, depo stok görüntüleme yetkisi sadece depo sorumlusuna verilsin
- **Çevrimdışı Veri Yönetimi:** Şoförlerin çevrimdışı girdiği veriler (durum güncellemeleri) çakışma olmadan senkronize edilsin
- **Yedekleme ve Kurtarma:** Sistem verileri her gece otomatik yedeklenip farklı lokasyonda saklansın, felaket kurtarma planı hazır olsun
- **Denetim Kaydı:** Tüm sevkiyat işlemleri (kayıt, güncelleme, silme) kim, ne zaman yaptı loglansın
- **Güvenlik ve Hesap Yönetimi:** Kullanıcı hesapları iki faktörlü kimlik doğrulama ile korunsun, şifreler düzenli sıfırlatılsın
