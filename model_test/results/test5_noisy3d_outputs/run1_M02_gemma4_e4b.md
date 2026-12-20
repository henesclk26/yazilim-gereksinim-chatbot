# M02 — plan_b_gemma4_0swap (24.6s, load=0.0s)

## User Story Listesi

### US-1
Bir Sakin olarak, Aidat borcunu zamanında ödemek için Online kredi kartı ile ödeme yapmak istiyorum.
Kabul Kriterleri:
- Ödeme, iyzico veya Param entegrasyonları üzerinden yapılabilmeli.
- Ödeme yapıldığında sistemde borç durumu güncellenmelidir.

### US-2
Bir Sakin olarak, Aidat ödeme son gününü kaçırmamak için Aidat ödeme son gününü takip etmek istiyorum.
Kabul Kriterleri:
- Aidat ödeme son günü her ayın 15'i olarak belirlenmelidir.
- Gecikme durumunda aylık yüzde 5 gecikme tazminatı otomatik uygulanmalıdır.

### US-3
Bir Sakin olarak, Misafir girişini onaylamak için Kapıdaki güvenlikten gelen misafir bildirimini onaylamak istiyorum.
Kabul Kriterleri:
- Güvenlik, misafirin plakasını ve geldiği daire numarasını sisteme girmelidir.
- Sakin, gelen misafiri onaylayarak sisteme girişini kaydetmelidir.

### US-4
Bir Güvenlik olarak, Misafir araçlarının uzun süreli kalmasını önlemek için Belirli bir süreden fazla kalmış misafir aracına uyarı düşürmek istiyorum.
Kabul Kriterleri:
- Misafir aracı 24 saatten fazla siteden çıkmazsa güvenlik ekibine uyarı düşmelidir.
- Uyarı, ilgili daire sakinine bildirim olarak iletilmelidir.

### US-5
Bir Sakin olarak, Arıza bildiriminde gerekli bilgileri sağlamak için Arıza bildirimi yaparken konum ve detayları belirtmek istiyorum.
Kabul Kriterleri:
- Arıza bildirimi sırasında Blok, Daire No, Metrekare bilgileri girilmelidir.
- Arıza kaydında arızanın tam yeri belirtilmelidir.

### US-6
Bir Teknik Bakım Ekibi olarak, Arıza taleplerini yönetmek için Arıza kaydını alıp gidip kapatmak istiyorum.
Kabul Kriterleri:
- Teknik ekip, bildirilen arızayı gidip durumunu sisteme güncellemelidir.
- Arıza kapatıldığında ilgili kayda bu bilgi işlenmelidir.

### US-7
Bir Yönetim Kurulu olarak, Site gelir ve giderlerini şeffafça raporlamak için Yıl sonunda tüm gelir-gider bilançosunu raporlamak istiyorum.
Kabul Kriterleri:
- Rapor, tüm site gelir ve giderlerini kalem kalem göstermelidir.
- Rapor, genel kurul toplantıları için hazır olmalıdır.

### US-8
Bir Sakin olarak, Ortak alanları kullanmak için Ortak alan rezervasyonu yapmak istiyorum.
Kabul Kriterleri:
- Sakin, tenis kortu veya toplantı odası gibi ortak alanları rezerve edebilmelidir.
- Bir daire, haftada en fazla 2 saat ortak alan kullanma hakkına sahip olmalıdır.

## Gizli Gereksinimler
- **Rol Bazlı Yetkilendirme ve Veri Gizliliği:** Muhasebe görevlisi, yönetim kurulu ve sakinler arasında veri erişim yetkileri katı bir şekilde ayrılmalıdır. Güvenlik personeli mali verileri kesinlikle görmemelidir.
- **Eşzamanlılık ve Performans:** Aidat ödeme son günü gibi yoğun anlarda (örneğin 200 kişinin aynı anda işlem yapması) sistemin kilitlenmeden yüksek performansla çalışması sağlanmalıdır.
- **Denetim Kaydı (Audit Log):** Tüm kritik işlemler (aidat ödeme, arıza kapatma, misafir onayı) kim tarafından, ne zaman yapıldığına dair izlenebilir kayıt tutulmalıdır.
- **Kullanıcı Arayüzü Erişilebilirliği:** Yaşlı sakinlerin rahat kullanabilmesi için arayüz, karmaşık olmayan, büyük yazılı ve sade bir mobil/web deneyimi sunmalıdır.
- **Veri Bütünlüğü ve Geçiş Yönetimi:** Kiracı çıkışı durumunda borç devri gibi kritik veri geçişleri, eski kayıtların doğru bir şekilde yeni sahiplere aktarılmasını sağlamalıdır.
- **Çevrimdışı İşlevsellik:** Sistem, internet bağlantısı kesildiğinde temel işlevlerini (örneğin arıza kaydı girişi) geçici olarak sürdürebilme yeteneğine sahip olmalıdır.

