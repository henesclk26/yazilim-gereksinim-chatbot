# M01 — gemma4_e4b_think_json (warm=48.5s, think_chars=4449)

## User Story Listesi

### US-1
Bir Danışman olarak, araca giriş yaptığında iş emri oluşturmak için araç bilgilerini (plaka, şasi no, km, müşteri bilgileri) sisteme kaydetmek istiyorum.
Kabul Kriterleri:
- İş emri açılırken plaka ve şasi no zorunlu alanlardır.
- Müşteri adı ve telefon numarası kaydedilmelidir.

### US-2
Bir Usta olarak, arızayı tespit edip tamir sürecini başlatmak için iş emri üzerinden arıza tespitini yapmak ve parça talebi oluşturmak istiyorum.
Kabul Kriterleri:
- Usta, sadece kendisine atanmış iş emrini görebilmelidir.
- Parça talebi oluşturulduğunda, ilgili araç bilgileri otomatik iletilmelidir.

### US-3
Bir Müşteri olarak, onarım ve parça maliyetini onaylamak için iş emri üzerinden fiyat teklifini inceleyip onay vermek istiyorum.
Kabul Kriterleri:
- Müşteri, fiyat onayını SMS veya sistem üzerinden verebilmelidir.
- Onaylanan parça maliyetinin üst sınırı 5.000 TL olarak belirlenmelidir.

### US-4
Bir Sistem olarak, finansal sınırları korumak için parça onayı için belirlenen üst limit kontrolü yapmak istiyorum.
Kabul Kriterleri:
- Müşteri onayı olmadan 5.000 TL üzeri parça takılmamalıdır.
- Onay limitleri yönetici tarafından güncellenebilmelidir.

### US-5
Bir Usta olarak, parça tedarik sürecini yönetmek için parça talebini oluşturup, depoda yoksa dış sipariş sürecini takip etmek istiyorum.
Kabul Kriterleri:
- Sipariş edilen parçanın hangi araca takılacağı sistemde kayıt altına alınmalıdır.
- Usta, parça siparişi ve takılı parça bilgilerini sisteme girebilmelidir.

### US-6
Bir Muhasebeci olarak, finansal işlemleri gerçekleştirmek için tamamlanan iş emri üzerinden fatura kesmek istiyorum.
Kabul Kriterleri:
- Kesilen faturalar Mikro muhasebe programına aktarılabilmelidir.
- Fatura kesme işlemi, iş emri tamamlandıktan sonra yapılabilmelidir.

### US-7
Bir Müşteri olarak, aracının durumunu uzaktan takip etmek için araç durumunu (lifte alındı, parça bekleniyor, hazır) bildirim ile görmek istiyorum.
Kabul Kriterleri:
- Müşteri, sisteme giriş yapmadan durum bildirimini alabilmelidir.
- Durum güncellendiğinde otomatik SMS gönderilmelidir.

### US-8
Bir Patron olarak, iş akışını denetlemek ve yönetmek için tüm iş emri süreçlerini ve indirimleri yönetmek istiyorum.
Kabul Kriterleri:
- Patron, tüm iş emri ve raporlara erişebilmelidir.
- İndirim yetkisi sadece Patron rolünde olmalıdır.

### US-9
Bir Sistem olarak, işçilik kalitesini garanti altına almak için yapılan işçiliğe 6 aylık garanti takibi yapmak istiyorum.
Kabul Kriterleri:
- Sistem, aynı arıza ile geri gelen araçları 6 ay içinde uyarmalıdır.
- İşçilik garanti süresi iş emri tarihi baz alınarak hesaplanmalıdır.

### US-10
Bir Danışman olarak, aracın giriş anındaki durumunu belgelemek için araç servise girerken 4-5 adet fotoğraf çekmek istiyorum.
Kabul Kriterleri:
- Fotoğraflar, iş emri kaydına eklenmeli ve tarih/saat bilgisi içermelidir.
- Fotoğraflar, olası anlaşmazlıklarda kanıt olarak saklanmalıdır.

## Gizli Gereksinimler
- **KVKK ve Kişisel Veri Güvenliği:** Müşteri adı, telefon ve şasi no gibi kişisel veriler KVKK mevzuatına uygun olarak şifrelenmeli ve yetkisiz erişime kapatılmalıdır.
- **Rol Bazlı Yetkilendirme (RBAC):** Usta, sadece kendi iş emrini görebilmeli; fiyat ve fatura tutarları gibi diğer rollerin verilerine erişimi kesinlikle engellenmelidir.
- **Denetim Kaydı (Audit Log):** Fiyat onayı, indirim yapılması veya iş emri durumu gibi kritik değişiklikler kim tarafından, ne zaman yapıldığına dair kayıt altına alınmalıdır.
- **Çevrimdışı Çalışma ve Veri Bütünlüğü:** Atölyede internet kesintisi yaşansa bile iş emri girişi ve temel işlemler durmamalı, bağlantı geldiğinde veriler senkronize edilmelidir.
- **Veri Koruma ve Versiyonlama:** Geçmiş müşterilerin ve tamamlanmış iş emri kayıtlarının silinmemesi, sistemin geçmiş verileri kalıcı olarak saklaması gerekmektedir.
- **Eşzamanlılık ve Çakışma Kontrolü:** Birden fazla danışman veya usta aynı anda aynı araç kaydına eriştiğinde veri çakışması yaşanmamalı ve en güncel bilgi korunmalıdır.

