# H03 — BASELINE_THINK (özel sürücü kursu) | 46.9s

- Git: `pre-git` | SHA-256: `ff7cee75fdff` | Story: 10 | Gizli: 6 | Bir Sistem Olarak: 3 | Kalan Totoloji: 0 | Eski Kural Temiz: True

## User Story Listesi

### US-1
Bir Sekreter olarak, yeni kursiyer kaydını tamamlamak için kursiyer bilgilerini sisteme girmek ve taksit planını oluşturmak istiyorum.
Kabul Kriterleri:
- Ad, soyad, TC kimlik no, telefon ve ehliyet sınıfı (B, A2, C) gibi tüm zorunlu bilgileri kayda ekler.
- Ödeme taksit planı iyzico entegrasyonu ile kaydedilir.

### US-2
Bir Sekreter olarak, direksiyon derslerini planlamak için uygun eğitmen ve eğitim aracını seçerek ders randevusu oluşturmak istiyorum.
Kabul Kriterleri:
- Aynı saatte aynı araca ve aynı eğitmene ikinci ders atanamaz.
- B sınıfı kursiyer için zorunlu 16 saatlik ders planlanır.

### US-3
Bir Sistem olarak, ders planlama ön koşulunu sağlamak için direksiyon dersi randevusu oluşturulmadan teorik sınav sonucunu kontrol etmek istiyorum.
Kabul Kriterleri:
- Kursiyer teorik sınavını geçmeden direksiyon dersi planlanamaz.
- Kursiyer dosyasında yazılı ve direksiyon sınav hakları takip edilir.

### US-4
Bir Direksiyon Eğitmeni olarak, dersin gerçekleştiğini kaydetmek için ders girişinde öğrencinin geldiğini ve çalıştığı konuyu işaretlemek istiyorum.
Kabul Kriterleri:
- Eğitmen sadece kendi öğrencilerine ait ders programını görebilir.
- Ders sonrası öğrencinin geldiği ve konunun işlendiği işaretlenir.

### US-5
Bir Kursiyer olarak, kendi durumunu takip etmek için web arayüzü üzerinden kalan ders sayısını ve ödeme taksitlerini görüntülemek istiyorum.
Kabul Kriterleri:
- Kursiyer, mobil cihazından web arayüzüne erişebilir.
- Kalan ders sayısı ve ödeme taksitleri net olarak gösterilir.

### US-6
Bir Sistem olarak, hatırlatma sağlamak için ders ve sınav öncesinde kursiyere otomatik SMS göndermek istiyorum.
Kabul Kriterleri:
- Ders ve sınavdan 1 gün önce kursiyere SMS gönderilir.
- Ders iptali 24 saat öncesinden yapılmazsa ders hakkı yanar.

### US-7
Bir Sekreter olarak, kursiyer dosyasını eksiksiz tutmak için tüm yasal ve idari belgeleri kursiyer dosyasına kaydetmek istiyorum.
Kabul Kriterleri:
- Adli sicil kaydı, sağlık raporu ve öğrenim belgesi gibi belgeler sisteme yüklenir.
- Biyometrik fotoğraf ve TC kimlik no gibi kişisel veriler güvenli saklanır.

### US-8
Bir Sistem olarak, resmi kurumlara veri sağlamak için kursiyer ve ders listesini MEBBİS sistemine aktarmak istiyorum.
Kabul Kriterleri:
- MEBBİS uyumlu dışa aktarım veya entegrasyon sağlanır.
- Aktarılan veriler kursiyer ve ders listesini içerir.

### US-9
Bir Muhasebeci olarak, finansal takibi yapmak için kursiyerlerin ödeme taksitlerini ve borç durumlarını yönetmek istiyorum.
Kabul Kriterleri:
- iyzico üzerinden yapılan taksit tahsilatları sisteme yansıtılır.
- Kursiyer ödeme borcu takibi yapılır.

### US-10
Bir Direksiyon Eğitmeni olarak, yetki sınırını korumak için sadece kendi öğrencilerine ait ders programını görüntülemek istiyorum.
Kabul Kriterleri:
- Eğitmen, öğrencilerin ödeme borç bilgilerini göremez.
- Eğitmen, sadece kendisine atanan dersleri listeler.

## Gizli Gereksinimler
- **KVKK ve Veri Güvenliği:** TC kimlik no, adli sicil kaydı ve sağlık raporu gibi hassas kişisel veriler KVKK standartlarına uygun şifrelenerek saklanmalıdır. *(Kural: `baseline_think_serbest`)*
- **Araç ve Eğitmen Kapasite Yönetimi:** Sistem, sadece ders çakışmasını değil, aynı zamanda kursiyer başına düşen maksimum ders saati ve araç/eğitmen müsaitlik limitlerini de yönetebilmelidir. *(Kural: `baseline_think_serbest`)*
- **Performans ve Ölçeklenebilirlik:** Aylık 120 kursiyer gibi mevcut hacmin yanı sıra, kursun büyümesi durumunda (örneğin 500 kursiyere çıkması) sistemin performans kaybı yaşamadan ölçeklenebilir olması gerekir. *(Kural: `baseline_think_serbest`)*
- **Denetim ve Raporlama:** Kurs Müdürü, eğitmenlerin ders tamamlama oranları, kursiyerlerin sınav geçme oranları ve ders iptal nedenleri gibi operasyonel metrikleri raporlayabilmelidir. *(Kural: `baseline_think_serbest`)*
- **Entegrasyon Güvenilirliği:** MEBBİS ile veri aktarımı sırasında oluşabilecek kesintiler veya format hataları için otomatik hata yakalama ve yeniden deneme (retry) mekanizmaları bulunmalıdır. *(Kural: `baseline_think_serbest`)*
- **Kullanıcı Deneyimi (UX) ve Hata Önleme:** Sekreterlerin ders planlarken yapabileceği mantık hatalarını (örneğin, teorik sınavı geçmemiş birine direksiyon atama) kullanıcı arayüzü düzeyinde engellemesi gerekir. *(Kural: `baseline_think_serbest`)*
