# M01 — plan_b_gemma4_0swap (28.89s, load=0.03s)

## User Story Listesi

### US-1
Bir Danışman olarak, araç servise girdiğinde iş akışını başlatmak için araç girişi için iş emri oluşturmak istiyorum.
Kabul Kriterleri:
- İş emri oluşturulurken aracın plaka, şasi no, kilometre bilgileri girilmelidir.
- İş emri, aracın şikayet detaylarını içermelidir.

### US-2
Bir Usta olarak, arızayı tespit edip müşteriden fiyat onayı almak için tespit edilen arıza için müşteriyi arayıp fiyat onayı almak istiyorum.
Kabul Kriterleri:
- Usta, arıza tespiti sonrası fiyat teklifi oluşturmalıdır.
- Müşteri onayı olmadan 5000 TL üzeri parça takılmamalıdır.

### US-3
Bir Müşteri olarak, tamir süreci hakkında bilgi sahibi olmak için araç durumunu (lifte alındı, parça bekleniyor, hazır) SMS ile takip etmek istiyorum.
Kabul Kriterleri:
- Araç durumu güncellendiğinde müşteriye otomatik SMS gönderilmelidir.
- Müşteri, aracın servise giriş anındaki 4-5 fotoğrafını görememelidir.

### US-4
Bir Usta olarak, parça talebindeyken iş akışını sürdürmek için atölye tabletinden parça talebi oluşturmak istiyorum.
Kabul Kriterleri:
- Usta, bilgisayar kullanmadan büyük ekranlı tabletten iş akışını güncelleyebilmelidir.
- Parça talebi, depoda yoksa dış sipariş sürecini tetiklemelidir.

### US-5
Bir Muhasebeci olarak, finansal işlemleri yönetmek için oluşan iş emri üzerinden fatura kesmek istiyorum.
Kabul Kriterleri:
- Sistem, kesilen faturaları Mikro muhasebe programına aktarabilmelidir.
- Sadece yetkili kullanıcılar fatura tutarlarını görebilmelidir.

### US-6
Bir Patron olarak, iş süreçlerini denetlemek ve raporlamak için tüm servis operasyonları hakkında raporlara bakmak istiyorum.
Kabul Kriterleri:
- Patron, tüm iş emri ve operasyon verilerini görebilmelidir.
- Patron, indirim uygulama yetkisine sahip olmalıdır.

### US-7
Bir Usta olarak, işini yaparken yetki sınırlarını korumak için sadece kendisine atanmış iş emrini görüntülemek istiyorum.
Kabul Kriterleri:
- Usta, diğer ustaların iş emri detaylarını göremez.
- Usta, fatura tutarlarını görmemelidir.

### US-8
Bir Sistem olarak, garanti takibini sağlamak için aynı arıza için yapılan işçiliğe 6 ay garanti takibi yapmak istiyorum.
Kabul Kriterleri:
- Sistem, yapılan işçiliğe 6 ay garanti süresi vermelidir.
- Aynı arıza ile tekrar geldiğinde sistem uyarı vermelidir.

## Gizli Gereksinimler
- **Rol Bazlı Yetkilendirme (RBAC):** Danışman, Usta, Muhasebeci ve Patron rollerinin erişim yetkileri (örneğin, Usta'nın fatura/indirim görmemesi) kesinlikle ayrıştırılmalıdır.
- **Veri Bütünlüğü ve Zorunluluk Kontrolü:** Plaka değişebilse bile, aracın benzersiz kimliği olan Şasi No zorunlu olarak kaydedilmeli ve veri bütünlüğü sağlanmalıdır.
- **Çevrimdışı Çalışabilirlik (Offline Mode):** Atölyede internet bağlantısı kesildiğinde (arada gidip gelme), ustaların iş akışını (iş emri güncelleme, parça talebi) kaydetmeye devam edebilmesi ve bağlantı geldiğinde senkronize edebilmesi gerekmektedir.
- **Denetim Kaydı (Audit Log):** Fiyat onayı, indirim uygulaması ve iş emri değişiklikleri gibi kritik işlemlerin kim tarafından, ne zaman yapıldığı kayıt altına alınmalıdır.
- **Veri Koruma ve Gizlilik (KVKK):** Müşteri adı, telefon ve araç bilgileri gibi kişisel veriler, yetkisiz erişime karşı şifrelenerek saklanmalıdır.
- **Sistem Versiyonlama ve Geçmiş Kayıt Yönetimi:** Geçmiş yıllara ait müşteri ve araç kayıtlarının silinmemesi ve sistem güncellemelerinden etkilenmeden korunması sağlanmalıdır.

