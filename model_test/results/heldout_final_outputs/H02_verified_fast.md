# H02 — VERIFIED_FAST (halı yıkama ve kuru temizleme fabrikası) | 68.51s

- Git: `ae36e95` | SHA-256: `83e39cc23eb6` | Story: 13 | Gizli: 7 | Bir Sistem Olarak: 0 | Kalan Totoloji: 0 | Eski Kural Temiz: True
- Doğrulanan Kanıt: 13/13 | Teyit Gerekli: 0 | Aktör Düzeltme (B5): 0 | Anlamsal Uyarı (B7): 0
- Kapsama: 5 → 0 (+3 story) | Tetikleyiciler: kvkk_hassas_veri, rbac_yetkilendirme, denetim_kaydi_audit, eszamanlilik_cakisma, cevrimdisi_senkronizasyon, yasal_saklama_arsiv, yedekleme_kurtarma

## User Story Listesi

### US-1
Bir çağrı merkezi personeli olarak, müşteri siparişini sisteme kaydetmek için müşteri adı, telefon, açık adres bilgilerini alıp sipariş kaydı oluşturmak istiyorum.
Kabul Kriterleri:
- Sipariş kaydı müşteri adı, telefon ve açık adres bilgilerini içermelidir.
- Sipariş, bölgeye göre ilgili servis şoförüne atanmalıdır.
> **Kanıt (Doğrulandı — Tur 6):** "Telefoncu siparişi açıp bölgeye göre şoföre atıyo."

### US-2
Bir servis şoförü olarak, teslim alım sırasında siparişi doğrulamak için teslim aldığı halıya suya dayanıklı barkod etiketi yapıştırıp telefonla okutmak istiyorum.
Kabul Kriterleri:
- Şoför, teslim aldığı halıya barkod etiketi yapıştırmalıdır.
- Barkod okutma işlemi, halının sisteme kaydedilmesini sağlamalıdır.
> **Kanıt (Doğrulandı — Tur 6):** "Şoför kapıya gidip halıları alırken suya dayanıklı barkod etiketi yapıştırıyo, telefonla okutup kaydediyo."

### US-3
Bir yıkama ekibi olarak, halının işlenmesini gerçekleştirmek için teslim alınan halının metrekare ölçüsünü alıp yıkama sürecini tamamlamak istiyorum.
Kabul Kriterleri:
- Yıkama ekibi, halının metrekare ölçümünü gerçekleştirmelidir.
- Yıkama süreci, halının cinsine göre yönetilmelidir.
> **Kanıt (Doğrulandı — Tur 6):** "Fabrikada metrekare ölçülüp yıkanıyo"

### US-4
Bir kalite kontrol ekibi olarak, halının kalitesini onaylamak için yıkama sonrası halıyı inceleyip kalite kontrol onayını vermek istiyorum.
Kabul Kriterleri:
- Kalite kontrol ekibi, halının yıkama sonrası onayını vermelidir.
- Onay, halının teslimata hazır olduğunu belirtmelidir.
> **Kanıt (Doğrulandı — Tur 6, Tur 10):** "Kuruyunca kaliteci onaylıyo"

### US-5
Bir servis şoförü olarak, müşteriye teslimat yapmak ve ödeme almak için teslimat sırasında tahsilatı gerçekleştirmek ve Bluetooth yazıcıdan fiş basmak istiyorum.
Kabul Kriterleri:
- Şoför, teslimat sırasında tahsilat işlemini gerçekleştirmelidir.
- Teslimat sonrası, Bluetooth taşınabilir fiş yazıcısından fiş basılmalıdır.
> **Kanıt (Doğrulandı — Tur 6, Tur 16):** "Sonra tekrar şoför teslim edip parasını alıyo"

### US-6
Bir servis şoförü olarak, müşteriyi bilgilendirmek için halı teslimata hazır olduğunda müşteriye otomatik SMS göndermek istiyorum.
Kabul Kriterleri:
- Halı teslimata çıkmadan önce müşteriye otomatik SMS gönderilmelidir.
> **Kanıt (Doğrulandı — Tur 12):** "Halılar hazır olunca ve teslimata çıkınca müşteriye otomatik SMS gitsin."

### US-7
Bir patron olarak, fiyatlandırma ve iskontoyu yönetmek için fiyat listesini ve iskontoları sisteme tanımlamak ve değiştirmek istiyorum.
Kabul Kriterleri:
- Fiyat listesi ve iskontolar yalnızca patron tarafından değiştirilebilir.
- Halı cinsine göre metrekare fiyat listesi kullanılmalıdır.
> **Kanıt (Doğrulandı — Tur 16):** "Fiyat listesini ve iskontoyu sadece patron değiştirebilsin."

### US-8
Bir servis şoförü olarak, görev kapsamındaki müşteri listesini yönetmek için atanmış rota verilerini görüntülemek istiyorum.
Kabul Kriterleri:
- Servis şoförü, yalnızca kendisine atanan rotadaki müşterileri görebilmelidir.
> **Kanıt (Doğrulandı — Tur 16):** "Şoförler sadece kendi rotalarındaki müşterileri görsün"

### US-9
Bir çağrı merkezi personeli olarak, doğru fiyatlandırma sunmak için halı türü ve metrekareye dayalı sipariş maliyetini belirlemek istiyorum.
Kabul Kriterleri:
- Sipariş tutarı, halı cinsine göre belirlenen metrekare fiyat listesi üzerinden hesaplanmalıdır.
- 10 metrekare altındaki siparişler, en az 10 metrekare üzerinden ücretlendirilir.
> **Kanıt (Doğrulandı — Tur 8):** "Müşteri adı, telefonu, açık adresi, halının cinsi (makine mi yün mü ipek mi), metrekaresi, adet sayısı, toplam tutar bi de halıda yırtık ya da çıkmayan leke varsa alırken çekilen fotoğrafı."

### US-10
Bir çağrı merkezi personeli olarak, hassas halı türlerini kontrol etmek için ipek ve el dokuma halıları müşteri onayı almadan yıkama sürecine sokmamak istiyorum.
Kabul Kriterleri:
- İpek ve el dokuma halılar için müşteri onayı zorunludur.
- Onay alınmadan yıkama ekibine sevk edilemezler.
> **Kanıt (Doğrulandı — Tur 10):** "Bi de ipek ve el dokuma halılarda müşteri onayı olmadan yıkamaya sokulmaz."

### US-11
Bir servis şoförü olarak, internet bağlantısı olmasa bile sipariş ve teslimat kayıtlarını girebilmek için çevrimdışı çalışıp bağlantı geldiğinde verileri senkronize etmek istiyorum.
Kabul Kriterleri:
- Şoför mobil uygulaması, internet çekmeyen yerlerde çalışabilmeli.
- Veriler, bağlantı geldiğinde otomatik olarak senkronize olabilmeli.
> **Kanıt (Doğrulandı — Tur 14):** "Şoförler bodrum katta apartman girişinde internet çekmeyince kayıt giremiyo, internet yokken de çalışsın sonra atsın merkeze."

### US-12
Bir servis şoförü olarak, sipariş ve teslimat süreçlerini kesintisiz yönetmek için bayram öncesi günde 300 sipariş yoğunluğunda sistemin çökmemesini sağlamak istiyorum.
Kabul Kriterleri:
- Sistem, bayram öncesi günde 300 sipariş yoğunluğunda kesintisiz çalışabilmeli.
> **Kanıt (Doğrulandı — Tur 16):** "Bayram öncesi günde 300 sipariş geliyo, sistem çökmesin."

### US-13
Bir servis şoförü olarak, muhasebe kayıtlarının güncel tutulmasını sağlamak için oluşturulan faturaları Mikro muhasebe yazılımına aktarmak istiyorum.
Kabul Kriterleri:
- Sistem, oluşturulan faturaları Mikro muhasebe yazılımına aktarabilmeli.
> **Kanıt (Doğrulandı — Tur 12):** "Aylık faturalar da Mikro muhasebe programına aktarılsın."

## Gizli Gereksinimler
- **Çevrimdışı Çalışma ve Veri Senkronizasyonu:** Servis şoförlerinin internet çekmeyen bodrum kat gibi yerlerde kayıt girebilmesi ve bağlantı geldiğinde veri kaybı olmadan senkronize etmesi gerekmektedir. *(Kural: `cevrimdisi_senkronizasyon`)*
- **Rol Bazlı Yetkilendirme (RBAC):** Sistem, servis şoförlerinin yalnızca kendi rotalarındaki müşterileri görmesini sağlamalıdır. *(Kural: `rbac_yetkilendirme`)*
- **KVKK ve Kişisel Veri Güvenliği:** Müşteri adı, telefon ve açık adres gibi kişisel verilerin KVKK uyumlu şekilde şifrelenerek saklanması gerekmektedir. *(Kural: `kvkk_hassas_veri`)*
- **Denetim Kaydı (Audit Log):** Fiyat listesi ve iskontolar gibi kritik veriler üzerinde yapılan değişikliklerin kim tarafından ve ne zaman yapıldığının loglanması gerekmektedir. *(Kural: `denetim_kaydi_audit`)*
- **Eşzamanlılık ve Çakışma Kontrolü:** Bayram öncesi günde 300 sipariş gibi yoğunluklarda veri tabanında çakışma yaşanmaması için işlemlerin güvenli bir şekilde yönetilmesi gerekmektedir. *(Kural: `eszamanlilik_cakisma`)*
- **Yasal Belge Saklama ve Arşivleme:** Teslimat sırasında Bluetooth yazıcıdan basılan fişler ve faturaların yasal mevzuata uygun şekilde saklanması gerekmektedir. *(Kural: `yasal_saklama_arsiv`)*
- **Kritik İş Verilerinin Yedeklenmesi:** Müşteri, fatura, fotoğraf ve kayıt gibi kritik verilerin donanım arızası veya veri kaybına karşı düzenli ve otomatik olarak yedeklenmesini talep etmektedir. *(Kural: `yedekleme_kurtarma`)*
