## User Story Listesi

### US-1
Bir hasta olarak, kendi randevumuzu almak ve yönetmek için web sitesinden erişim istiyorum.
Kabul Kriterleri:
- Web sitesi üzerinden yeni randevu oluşturulabilmeli.
- Hasta, kendi oluşturduğu randevuları listesinde görüntüleyebilmeli.
- Randevu iptali en geç 24 saat önce yapılabilmeli ve sistem bunu onaylayabilmeli.

### US-2
Bir sekreter olarak, telefon ve WhatsApp'tan gelen randevu taleplerini sisteme kaydetmek istiyorum.
Kabul Kriterleri:
- Telefon numarası veya isim ile hasta bilgisi aranabilmeli.
- Manuel giriş formu üzerinden yeni randevu oluşturulabilirmeli.

### US-3
Bir sekreter olarak, doktorların şube ve gün bazlı çalışma takvimlerini yönetmek istiyorum.
Kabul Kriterleri:
- Doktorun hangi şubede çalıştığı tanımlanabilmeli.
- Randevu sadece doktorun müsait olduğu saatlerde oluşturulabilmeli.

### US-4
Bir sekreter olarak, tedavi türüne göre randevu sürelerini belirleyip doktorların süreyi uzatmasına izin vermek istiyorum.
Kabul Kriterleri:
- Muayene 15 dakika, dolgu 30 dakika ve kanal tedavisi 60 dakika varsayılan süreler tanımlı olmalı.
- Doktorlar randevu kaydından süreyi sistem üzerinden artırabilmeli.

### US-5
Bir sekreter olarak, hasta randevuya gelmezse otomatik SMS hatırlatması ve 3 kez gelmeyen hastalar için depozito uyarısı almak istiyorum.
Kabul Kriterleri:
- Randevu tarihinden 1 gün önce SMS gönderilmeli.
- Hasta 3 kez iptal veya gelmezse sekretere depozito talebi bildirilmeli.

### US-6
Bir doktor olarak, sadece kendi hastalarının dosyalarını görüntülemek istiyorum.
Kabul Kriterleri:
- Doktorun yetkisi sadece kendi kayıtlarını göstermeli.
- Hasta bilgileri (alerji, kronik hastalık vb.) görülebilir olmalı.

### US-7
Bir doktor olarak, Dentsoft programındaki röntgen görüntülerini hasta dosyasından açmak istiyorum.
Kabul Kriterleri:
- Röntgen görüntüleri Dentsoft'tan entegre edilmeli ve hasta dosyasında görüntülenebilir olmalı.

### US-8
Bir muhasebeci olarak, sigorta faturalarını e-Arşiv'e kaydedip Paraşüt sistemine aktarmak istiyorum.
Kabul Kriterleri:
- Ödeme işlemleri nakit/kart ile sisteme kaydedilmeli.
- Sigorta faturaları e-Arşiv formatında oluşturulmalı ve Paraşüt'e aktarılabilir olmalı.

## Gizli Gereksinimler
- **KVKK ve Veri Güvenliği:** Hasta dosyalarında bulunan TC kimlik numarası, sağlık durumu ve röntgen gibi hassas veriler şifrelenmeli ve yalnızca yetkili personel erişebilmelidir.
- **Rol Bazlı Erişim Kontrolü (RBAC):** Doktorlar sadece kendi kayıtlarını görebilmeli, sekreterler tüm şubeleri yönetebilmeli ancak finansal veriler muhasebeci tarafından kontrol edilmelidir.
- **Denetim Kaydı (Audit Log):** Randevu iptalleri, hasta bilgileri değişiklikleri ve ödeme işlemleri kim tarafından ne zaman yapıldığı sistemde kaydedilmelidir.
- **Eşzamanlı Kullanım ve Çakışma Kontrolü:** Aynı anda 3 şubede 10-15 kişi kullanırken, randevu saatlerinde iki farklı sekreterin aynı slotu kaydetmesini engelleyen kilitleme mekanizması bulunmalıdır.
- **Yedekleme ve Felaket Kurtarma:** Tıbbi kayıtların kaybını önlemek için veriler düzenli olarak yedeklenmeli ve acil durum senaryolarında geri yükleme yapılabilir olmalıdır.
- **Entegrasyon Güvenliği:** Dentsoft gibi dış sistemlerle veri alışverişi yapılırken API bağlantıları güvenli (HTTPS, kimlik doğrulama) olmalı ve veri bütünlüğü korunmalıdır.