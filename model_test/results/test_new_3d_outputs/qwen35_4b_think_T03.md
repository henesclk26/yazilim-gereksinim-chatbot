## User Story Listesi

### US-1
Bir öğretmen olarak, öğrenci devamsızlığını takip etmek için 10 gün geçtikten sonra veliye otomatik bildirim göndermek istiyorum.
Kabul Kriterleri:
- Devamsızlık günü sayımı sistem tarafından otomatik tutulur ve 10. günde SMS gönderilir.
- Bildirim, sadece devamsızlık süresi dolduğunda (10 gün) gönderilir.

### US-2
Bir müdür yardımcısı olarak, dönem kapanınca notları değiştirememek için not girişini kilitlemek istiyorum.
Kabul Kriterleri:
- Dönem kapanış tarihinden sonra not girişi sistem tarafından otomatik olarak kilitleme işlemine tabi tutulur.
- Sadece müdür yardımcısı yetkili kullanıcılar, kilitlenmiş notları değiştirebilir.

### US-3
Bir öğrenci olarak, kardeşimle tek hesapla giriş yaparak sadece kendi çocuğumun verilerini görebilmek istiyorum.
Kabul Kriterleri:
- Öğrenci girişi yaparken sadece kendi sınıf ve okul bilgisi ile yetkili olur.
- Kardeşler için ayrı bir hesap açılmaz, aynı kullanıcı adı ile giriş yapıldığında kardeşin verileri görünmez.

### US-4
Bir veli olarak, mesai saatleri dışında öğretmenle yazışma bildirimlerini almamayı tercih ediyorum.
Kabul Kriterleri:
- Öğretmen ve veli arası mesajlaşma sistemi 24/7 çalışsa bile bildirimler sadece iş saatlerinde (örneğin 09:00-18:00) gönderilir.
- Bildirim, mesai saatleri dışında sistemde saklanır ve saat başına kontrol edilir.

### US-5
Bir muhasebe görevlisi olarak, veli tahsilatını takip etmek için 10 taksitli ödeme yapısını yönetmek istiyorum.
Kabul Kriterleri:
- Yıllık ücret otomatik olarak ayın 5'inde 10'a bölünmüş şekilde hesaplanır.
- Kardeş indirimi (yüzde 10) hesaplama formülüne dahil edilir ve toplam tutar doğru yansıtılır.

### US-6
Bir sistem yöneticisi olarak, karne gününde 450 velinin aynı anda giriş yapmasını desteklemek için sistemi çökmeden çalıştırmak istiyorum.
Kabul Kriterleri:
- Aynı anda 450 kullanıcıdan gelen talep sistemin performansını etkilemez ve yanıt süresi kabul edilebilir seviyede kalır.
- Karne günü yoğunluğunda sistem, veritabanı bağlantıları kesilmeden çalışmaya devam eder.

## Gizli Gereksinimler

- **KVKK ve Veri Güvenliği:** Öğrenci, veli ve öğretmen kişisel bilgileri (kimlik numarası, telefon) şifrelenerek saklanmalı ve sadece yetkili kullanıcılar erişebilir; veri sızıntısı durumunda yasal soruml