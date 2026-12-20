# H03 — BASELINE_NOTHINK (özel sürücü kursu) | 26.29s

- Git: `pre-git` | SHA-256: `eb74c7db74d4` | Story: 8 | Gizli: 6 | Bir Sistem Olarak: 0 | Kalan Totoloji: 1 | Eski Kural Temiz: True

## User Story Listesi

### US-1
Bir Sekreter olarak, kursiyer kaydını sisteme girmek için kursiyer bilgilerini sisteme kaydetmek istiyorum.
Kabul Kriterleri:
- Ad, soyad, TC kimlik no, telefon, ehliyet sınıfı, sağlık raporu, adli sicil kaydı, öğrenim belgesi, biyometrik fotoğraf ve yazılı/direksiyon sınav hakları kaydedilebilmeli.
- Kursiyer ödeme taksitleri sisteme işlenmeli.

### US-2
Bir Sekreter olarak, direksiyon ders randevusu oluşturmak için uygun eğitmen ve eğitim aracını seçerek ders randevusu oluşturmak istiyorum.
Kabul Kriterleri:
- Öğrenci teorik sınavını geçmeden direksiyon dersi planlanamamalı.
- Aynı araca ve aynı eğitmene aynı saatte ikinci ders atanamaz.

### US-3
Bir Direksiyon Eğitmeni olarak, dersin gerçekleştiğini kaydetmek için ders sırasında öğrencinin geldiğini ve çalıştığı konuyu işaretlemek istiyorum.
Kabul Kriterleri:
- Eğitmen, dersin başlangıcını ve bitişini sisteme girebilmeli.
- Eğitmen, ders sırasında işlenen konuyu işaretleyebilmeli.

### US-4
Bir Kursiyer olarak, kendi ders ve sınav programını takip etmek için web arayüzü üzerinden kalan ders sayısını ve ödeme taksitlerini görüntülemek istiyorum.
Kabul Kriterleri:
- Kursiyer, kalan direksiyon ders sayısını görebilmeli.
- Kursiyer, ödeme taksitlerini görüntüleyebilmeli.

### US-5
Bir Kurs Müdürü olarak, kursiyer ve ders listesini dış sisteme aktarmak için MEBBİS sistemine uyumlu veri aktarımı gerçekleştirmek istiyorum.
Kabul Kriterleri:
- Kursiyer ve ders listesi MEBBİS formatında dışa aktarılabilmeli.
- Sistem, MEBBİS entegrasyonuna uygun veri yapısına sahip olmalı.

### US-6
Bir Kursiyer olarak, ders ve sınav hatırlatması almak için ders ve sınavdan 1 gün önce otomatik SMS almak istiyorum.
Kabul Kriterleri:
- Sistem, ders ve sınav tarihinden 1 gün önce kursiyere SMS göndermeli.
- SMS gönderimi iyzico entegrasyonu ile tetiklenmeli.

### US-7
Bir Kursiyer olarak, ders iptali durumunu yönetmek için dersini en geç 24 saat önce iptal etme kuralına uymak istiyorum.
Kabul Kriterleri:
- Öğrenci, dersini 24 saat öncesinden iptal etmelidir.
- 24 saat içinde iptal edilmeyen ders hakkı yanmış sayılmalıdır.

### US-8
Bir Kursiyer olarak, direksiyon ders zorunluluğunu tamamlamak için b sınıfı için gerekli direksiyon ders saatini tamamlamak istiyorum.
Kabul Kriterleri:
- B sınıfı kursiyerleri için zorunlu direksiyon ders saati 16 saattir.
- Sistem, ders tamamlanma durumunu takip etmelidir.

## Gizli Gereksinimler
- **Veri Bütünlüğü ve Çakışma Önleme:** Sistem, aynı anda birden fazla kullanıcı tarafından yapılan ders planlama işlemlerinde veri tutarlılığını sağlamalıdır (Concurrency Control). *(Kural: `baseline_serbest`)*
- **Yetkilendirme ve Erişim Kontrolü (RBAC):** Eğitmenlerin sadece kendi atandığı dersleri görmesi, muhasebecilerin ise sadece finansal verileri görmesi için katmanlı yetkilendirme mekanizması kurulmalıdır. *(Kural: `baseline_serbest`)*
- **Performans ve Ölçeklenebilirlik:** Ayda 120 kursiyer gibi mevcut hacmin ötesinde, gelecekteki büyüme potansiyeline uygun bir altyapı mimarisi tasarlanmalıdır. *(Kural: `baseline_serbest`)*
- **Hata Yönetimi ve Loglama:** Tüm kritik işlemler (kayıt, ders atama, iptal) için detaylı log tutulmalı; sistem hataları anında yöneticiye bildirilmelidir. *(Kural: `baseline_serbest`)*
- **Güvenlik (API ve İletişim):** MEBBİS gibi harici sistemlerle veri alışverişi yapılırken, tüm API çağrıları güvenli (HTTPS/SSL) olmalı ve kimlik doğrulaması yapılmalıdır. *(Kural: `baseline_serbest`)*
- **Kullanıcı Deneyimi (UX) ve Mobil Uyumluluk:** Kursiyerlerin mobil cihazlarından kolayca erişebileceği, sezgisel ve mobil uyumlu bir web arayüzü tasarlanmalıdır. *(Kural: `baseline_serbest`)*
