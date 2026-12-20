# M02 — hibrit_nemotron_real_swap (29.32s, load=11.99s)

## User Story Listesi

### US-1
Bir ev sahibi olarak, aidat ödeme tarihini takip etmek için aidat ödemesini 15'ine kadar yapmak istiyorum.
Kabul Kriterleri:
- Aidat ödeme son günü her ayın 15'idir.
- Gecikme durumunda aylık yüzde 5 gecikme tazminatı uygulanır.

### US-2
Bir ev sahibi olarak, kiracı çıkışında borcu devralmak için kiracı çıkınca eski borcun ev sahibine geçmesini sağlamak istiyorum.
Kabul Kriterleri:
- Borç devir işlemi kiracı çıkışında otomatik tetiklenir.

### US-3
Bir teknik bakım ekibi olarak, arıza talebini tamamlamak için arıza bildirimini gidip kapatmak istiyorum.
Kabul Kriterleri:
- Arıza kaydında blok, daire no, metrekare bilgileri tutulur.
- Arıza kaydı, bildirildiği zaman ve tam yeri içermelidir.

### US-4
Bir yönetim kurulu olarak, gelir gider şeffaflığı sağlamak için yıl sonu tüm gelir gider bilançosunu kalem kalem görmek istiyorum.
Kabul Kriterleri:
- Raporlama yıl sonu dönemini kapsar.
- Sadece genel site gelir-gideri görülebilir, komşu borcu görünmez.

### US-5
Bir ev sahibi olarak, misafir girişini onaylamak için kapıdaki güvenlikten gelen misafir bildirimini onaylamak istiyorum.
Kabul Kriterleri:
- Güvenlik, plaka ve daire bilgisini kaydeder.
- Misafir aracı 24 saatten fazla kalırsa güvenliğe uyarı düşer.

### US-6
Bir kapıdaki güvenlik olarak, misafir girişini kaydetmek için misafirin plakasını ve hangi daireye geldiğini kaydetmek istiyorum.
Kabul Kriterleri:
- Giriş bilgileri (isim, giriş saati) sistemde tutulur.
- Güvenlik mali verilerine erişemez.

### US-7
Bir ev sahibi olarak, ortak alan rezervasyonu yapmak için tenis kortu veya toplantı odası rezervasyonu yapmak istiyorum.
Kabul Kriterleri:
- Bir daire haftada en fazla 2 saat rezervasyon yapabilir.
- Rezervasyon talebi onay mekanizmasına tabidir.

### US-8
Bir ev sahibi olarak, duyuru almak için duyuruları uygulama içi veya e-posta ile almak istiyorum.
Kabul Kriterleri:
- Duyurular e-posta veya uygulama içi bildirim ile iletilmelidir.
- WhatsApp grupları yerine sistem kullanılmalıdır.

## Gizli Gereksinimler
- **KVKK ve Kişisel Veri Güvenliği:** Tüm kişisel veriler (isim, plaka, telefon) KVKK'ya uygun şifreleme ile saklanmalı ve yetkilendirme ile kısıtlanmalıdır.
- **Rol Bazlı Yetkilendirme:** Yönetim kurulu, muhasebe görevlisi, teknik ekip, güvenlik ve sakinler için kesin yetki kısıtlamaları (örneğin güvenlik mali verisi görmez) uygulanmalıdır.
- **Denetim Kaydı (Audit Log):** Tüm kritik işlemler (aidat ödeme, arıza kapatma, misafir onayı) kim tarafından, ne zaman yapıldığına dair kayıt altına alınmalıdır.
- **Eşzamanlılık ve Yüksek Erişilebilirlik:** Aidat son gününde 200 kişinin aynı anda ödeme yapması durumunda sistem kilitlenmemeli ve kesintisiz çalışmalıdır.
- **Çevrimdışı Mod ve Veri Bütünlüğü:** İnternet bağlantısı kesildiğinde temel işlevlerin (örneğin arıza bildirimi) veri kaybı olmadan sürdürülebilirliği sağlanmalıdır.
- **Versiyonlama ve Geri Alma:** Özellikle borç devirleri ve ortak alan rezervasyonları gibi kritik veriler için geçmiş versiyonlara dönme (rollback) yeteneği olmalıdır.

