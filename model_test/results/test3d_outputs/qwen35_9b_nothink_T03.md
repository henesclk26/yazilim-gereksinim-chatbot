## User Story Listesi

### US-1
Bir öğretmen olarak, ders başı öncesi sınıf durumunu hızlıca görmek için öğrencilerin devamsızlığını ve nedenlerini (hastalık vb.) sisteme kaydetmek istiyorum.
Kabul Kriterleri:
- Öğretmen, her ders için "Yoklama" butonuna basarak mevcut durumu işaretleyebilir.
- Devamsızlık sebebi seçimi zorunludur (Hastalık, Özlüklü, İzinli vb.).
- Kayıt işlemi anında veritabanına işlenir ve tarih/saat damgası alır.

### US-2
Bir veli olarak, çocuğumun akademik başarısını takip etmek için dönem sonu notlarını (sınav ortalaması ve performans notu dahil) görüntüleyebilmek istiyorum.
Kabul Kriterleri:
- Veli arayüzünde sadece kendi çocuğunun notları görünür; kardeşler tek hesapta ayrılmıştır.
- Dönem kapanma tarihinden sonra notlar kilitlenir ve düzenleme imkanı ortadan kalkar.
- Not hesaplaması otomatik olarak (Sınav %70 + Performans %30) yapılır ve gösterilir.

### US-3
Bir veli olarak, çocuğumun 10 günlük devamsızlık sınırına yaklaştığında haberdar olmak için otomatik bildirim almak istiyorum.
Kabul Kriterleri:
- Devamsızlık 9 gün dolduğunda velinin kayıtlı iletişim kanalına (SMS/WhatsApp) uyarı gider.
- Bildirimde toplam devamsızlık günü sayısı ve kalan izin hakkı belirtilir.
- Veli, bildirim tercihini profilinden aktif/pasif olarak değiştirebilir.

### US-4
Bir veli olarak, çocuğumun 20 günlük devamsızlık sınırını aşması durumunda müdüre bilgi verilmesini sağlamak için otomatik raporlama istiyorum.
Kabul Kriterleri:
- Devamsızlık 19 gün dolduğunda sistem arka planda müdürün yetkili kişisine (e-posta/SMS) uyarı gönderir.
- Rapor, öğrencinin adı, sınıfı ve toplam devamsızlık süresini içerir.
- Bu bildirim manuel olarak iptal edilemez, sadece sistematik olarak tetiklenir.

### US-5
Bir öğretmen olarak, öğrencilere ödev vermek ve teslim tarihlerini belirlemek için görev oluşturma özelliği kullanmak istiyorum.
Kabul Kriterleri:
- Öğretmen, ders seçerek "Ödev Ver" butonuna basar, konu başlığı, açıklama ve teslim tarihini girer.
- Oluşturulan ödevler ilgili öğrencilerin veya velilerin panellerinde listelenir.
- Teslim tarihi geçtikten sonra ödev üzerine yeni yorum eklenemez (sadece puanlama yapılabilir).

### US-6
Bir öğrenci olarak, verdiğim ödevleri teslim etmek ve öğretmenimin geri bildirimini almak için dosya yükleyebilmek istiyorum.
Kabul Kriterleri:
- Öğrenci, ödev listesindeki görevin yanındaki "Teslim Et" butonuna basar.
- PDF, DOCX veya resim formatında dosya yükleme penceresi açılır ve max boyut sınırı (örn. 10MB) uygulanır.
- Dosya yüklendikten sonra öğrenciye "Beklemede" durumu gösterilir.

### US-7
Bir öğretmen olarak, öğrencilerin teslim ettiği ödevleri puanlamak ve yorum yapmak için değerlendirme ekranına erişmek istiyorum.
Kabul Kriterleri:
- Öğretmen, teslim edilmiş ödevlerin listesini görür ve her biri için 0-100 arası puan girebilir.
- Puanın yanına kısa bir yazılı geri bildirim (yorum) alanı bulunur.
- Değerlendirme yapıldığında öğrenciye anında "Puanlandı" bildirimi gider.

### US-8
Bir veli olarak, okulun duyuru ve etkinliklerini takip etmek için ana sayfada güncel duyuruları görmek istiyorum.
Kabul Kriterleri:
- Veli giriş ekranında en üstte son 5 duyurunun başlığı ve kısa özeti görünür.
- Duyurular tarih sırasına göre (en yeni en üstte) listelenir.
- Veli, belirli bir duyuruyu detaylı okuyabilir veya paylaşabilir.

### US-9
Bir öğretmen olarak, mesai saatleri dışında veliye mesaj atarken velinin rahatsız olmayacağını sağlamak için bildirim ayarlarını yönetmek istiyorum.
Kabul Kriterleri:
- Sistem, mesajlaşma işlemlerini okulun tanımlı mesai saatleri (örn. 08:00 - 17:00) arasında kısıtlar.
- Mesai dışı gönderim denemesi yapıldığında işlem reddedilir veya "Mesai saati dışında mesaj gönderilemez" uyarısı verilir.
- Acil durumlar için (örn. yangın, afet) yönetici tarafından özel bir "Acil Bildirim" modu açılabilir.

### US-10
Bir veli olarak, çocuğumun okul ücretlerini ve taksit takibini yapmak için fatura detaylarını görüntülemek istiyorum.
Kabul Kriterleri:
- Veli, kendi çocuğunun borç durumunu (ödenen, ödenmemiş, kalan tutar) görür.
- Her ayın 5'ine doğru "Taksit Hatırlatma" ekranında ödeme linki veya QR kodu görünür.
- Ödeme yapıldığında sistem otomatik olarak durumu "Ödendi"ye günceller.

### US-11
Bir veli olarak, kardeşimle birlikte okuyan olduğumuz için toplam ücretten indirim almak için kardeş indirimi talep etmek istiyorum.
Kabul Kriterleri:
- Veli profilinde "Kardeş İndirimi" sekmesi bulunur ve aktif öğrenci sayısı otomatik sayılır.
- Aktif öğrenci sayısı 2 veya daha fazla olduğunda toplam ücretten %10 indirim otomatik düşülür.
- Fatura detayında "İndirim Tutarı: X TL" olarak açıkça gösterilir.

### US-12
Bir veli olarak, geciken ödemelerim için hatırlatma mesajları almak ve ödeme planımı görmek istiyorum.
Kabul Kriterleri:
- Muhasebe modülü, vade tarihini geçen borçlar için otomatik SMS/WhatsApp gönderir.
- Hatırlatma mesajında "Ödeme Yap" butonu ve son vade tarihi yer alır.
- Veli, geçmiş hatırlatmalarını profilindeki "Borç Geçmişi"nde görebilir.

### US-13
Bir idare personeli olarak, öğrenci notlarını MEB e-Okul sistemine aktarmak için veri dışa aktarma özelliğini kullanmak istiyorum.
Kabul Kriterleri:
- Sistem, dönem sonunda "e-Okul Dışa Aktar" butonu sunar.
- Butona basıldığında tüm öğrencilerin notları (sınav, performans, dönem) MEB standart formatında (CSV/XML) indirilir.
- İndirilen dosya, manuel olarak e-Okul'a yüklenmeye hazır formatta olur.

### US-14
Bir veli olarak, yoğun karne günlerinde sisteme girdiğimde sayfanın yavaşlamadan açılmasını sağlamak için performanslı bir arayüz kullanmak istiyorum.
Kabul Kriterleri:
- Sistem, 450+ kullanıcı aynı anda erişim durumunda bile 3 saniyenin altında yanıt verir.
- Veritabanı sorguları optimize edilmiştir; ağır raporlar arka planda işlenir.
- Tarayıcı önbelleği (cache) kullanılarak tekrarlayan veriler hızlıca sunulur.

### US-15
Bir veli olarak, sadece kendi çocuğumun bilgilerini görebilmek için kişiselleştirilmiş bir arayüz kullanmak istiyorum.
Kabul Kriterleri:
- Veli giriş yaptıktan sonra sistem kimlik doğrulaması yapar ve sadece o velinin çocuğunun verilerini gösterir.
- Başka bir öğrenciye ait not, devamsızlık veya mesaj görünmez.
- Yanlışlıkla başka öğrencinin hesabına erişim denendiğinde "Yetkiniz yok" uyarısı alınır.

### US-16
Bir idare personeli olarak, yıl boyunca sistem kesintisiz çalışması ve sınav haftalarında ekstra yüklenmeyi yönetmek için 7/24 erişim istiyorum.
Kabul Kriterleri:
- Sistem planlı bakım hariç (hafta sonu veya gece saatleri) her zaman çevrimiçi kalır.
- Sınav haftalarında sistem kaynakları önceliklendirilir ve performans düşüşü yaşanmaz.
- Acil durum senaryolarında (sunucu arızası) otomatik yedekten anlık geri yükleme yapılır.

---

## Gizli Gereksinimler

- **KVKK ve Kişisel Veri Güvenliği:** Öğrenci, veli ve öğretmenlerin isimleri, adresleri, telefon numaraları ve notlar gibi hassas veriler şifrelenerek saklanmalı; erişim sadece yetkili personeller (idare, ilgili öğretmenler) için kısıtlanmalıdır.
- **Yetkilendirme ve Rol Tabanlı Erişim Kontrolü (RBAC):** Her kullanıcı (öğretmen, veli, idare, muhasebe) sadece kendi rolüne ait verileri görebilmeli ve düzenleyebilmelidir; örneğin bir öğretmen diğer sınıfın notlarını göremez.
- **Denetim Kaydı (Audit Log):** Tüm kritik işlemler (not değişikliği, ödeme iptali, yetki değiştirme) kimin, ne zaman ve hangi IP adresinden yapıldığı sistemde saklanarak denetim izi oluşturulmalıdır.
- **Veri Arşivleme ve Yedekleme:** Öğrenciler mezun olduktan sonra verileri silinmemeli, yasal süre boyunca (en az 10 yıl) arşivlenerek saklanmalı; günlük otomatik yedeklemeler yapılmalıdır.
- **Çakışma Kontrolü (Concurrency):** Aynı anda birden fazla velinin veya öğretmenin aynı kaydı düzenleme ihtimaline karşı, son kaydedenin verisi korunmalı ve çakışan işlemler hata mesajıyla engellenmelidir.
- **Acil Durum Bildirim Modülü:** Yangın, deprem veya salgın gibi acil durumlarda sistem normal bildirim kısıtlamalarını (mesai saatleri) geçersiz kılarak tüm velilere anında SMS/WhatsApp gönderimi yapabilen özel bir "Acil Durum" modu bulunmalıdır.
- **Mobil Uyumlu Arayüz:** Velilerin ve öğretmenlerin büyük çoğunluğu mobil cihazlardan erişeceği için, web arayüzünün tamamen responsive (mobil uyumlu) olması ve temel işlemlerin telefonda sorunsuz yapılabilmesi gereklidir.