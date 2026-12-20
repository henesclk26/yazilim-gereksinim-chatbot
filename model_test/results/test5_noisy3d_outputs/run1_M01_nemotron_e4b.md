# M01 — hibrit_nemotron_real_swap (30.17s, load=12.93s)

## User Story Listesi

### US-1
Bir danışman olarak, araç servise girdiğinde iş emri açmak için araç bilgilerini (plaka, şasi no, kilometre, marka, model) sisteme kaydetmek istiyorum.
Kabul Kriterleri:
- Şasi no zorunlu alan olmalıdır.
- Müşteri adı ve telefonu kaydedilmelidir.

### US-2
Bir usta olarak, arızayı tespit edip müşteriye fiyat onayı almak için müşteriyi arayarak onarım fiyatı onayı almak istiyorum.
Kabul Kriterleri:
- Fiyat onayı, 5000 TL üst limitinde olmalıdır.
- Onay alındıktan sonra tamire geçiş yapılabilmelidir.

### US-3
Bir müşteri olarak, onarım fiyatı onayını vermek için fiyat onayı vermek istiyorum.
Kabul Kriterleri:
- Onay, 5000 TL üst limitini aşmamalıdır.
- Onay sonrası tamir süreci başlatılmalıdır.

### US-4
Bir usta olarak, yapılan işçiliğe garanti vermek için 6 ay garanti kaydı oluşturmak istiyorum.
Kabul Kriterleri:
- Garanti süresi 6 ay olarak sisteme işlenmelidir.
- Aynı arıza ile gelindiğinde sistem uyarı vermelidir.

### US-5
Bir usta olarak, parça talebi oluşturmak için parçacıya ihtiyaç duyulan parçayı bildirmek istiyorum.
Kabul Kriterleri:
- Parça talebi, sipariş sürecini tetiklemelidir.
- Parçanın hangi araca takılacağı kayıt altına alınmalıdır.

### US-6
Bir parçacı olarak, siparişleri sisteme girmek için siparişleri sisteme kaydetmek istiyorum.
Kabul Kriterleri:
- Sipariş girişi, usta tarafından değil, parçacı tarafından yapılmalıdır.
- Depoda olmayan parçalar dışarıdan sipariş edilmelidir.

### US-7
Bir danışman olarak, araç hazır olduğunda müşteriyi bilgilendirmek için müşteriye otomatik SMS göndermek istiyorum.
Kabul Kriterleri:
- Hazır olma durumunda otomatik SMS tetiklenmelidir.
- Müşteri durumu (lifte alındı/parça bekleniyor/hazır) link ile görebilmelidir.

### US-8
Bir patron olarak, iş süreçlerini takip etmek için raporları görüntülemek istiyorum.
Kabul Kriterleri:
- Patron, tüm raporlara erişebilmelidir.
- İndirim yetkisi sadece patrona ait olmalıdır.

## Gizli Gereksinimler
- **KVKK ve Kişisel Veri Güvenliği:** Müşteri adı, telefon ve şasi no gibi kişisel veriler KVKK uyumlu şifreleme ile saklanmalı ve yetkisiz erişime kapatılmalıdır.
- **Rol Bazlı Yetkilendirme:** Usta, sadece kendi iş emrini görmeli; danışman ve parçacı sadece kendi yetki alanındaki işlemleri görebilmelidir (Örn: Usta fiyat/fatura tutarını görmemeli).
- **Denetim Kaydı (Audit Log):** Fiyat onayı, indirim yapılması ve durum değişiklikleri gibi kritik işlemlerin kim tarafından, ne zaman yapıldığı kayıt altına alınmalıdır.
- **Çevrimdışı Çalışma ve Veri Bütünlüğü:** Atölyede internet kesintisi olduğunda (internet arada gidip geliyor), iş akışları (iş emri açma, durum güncelleme) durmamalı ve veri senkronizasyonu kesinti sonrası sağlanmalıdır.
- **Veri Koruma ve Arşivleme:** Geçen seneki müşteri ve iş emri kayıtları silinmemeli, yasal zorunluluklar dahilinde arşivlenmelidir.
- **Eşzamanlılık ve Güvenlik:** Birden fazla kullanıcının (8 usta, 2 danışman) aynı anda sisteme erişimi sırasında veri çakışması (örneğin aynı araç bilgisi üzerinde eş zamanlı düzenleme) önlenmelidir.

