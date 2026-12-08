# V317 C01 | Google Play Console üretim erişimi ve sürüm geçmişi

- Dal: recovery/v317-full-audit. Önceki baş 02e5921c4fe5f7e2b14de02765203c5b1528fc87. 08.12.2026, Play Console salt okunur.
- Uygulama: Arena Forge Pro, com.arenaforgepro.game. Kontrol panelinde Üretim **Etkin değil**. Kapalı sürüm, en az 12 testçi ve en az 14 gün koşullarının üçü de tamam işaretli. **Üretime başvur** düğmesi görünür; başvuru gönderilmedi, erişim onaylı veya oyun halka açık olarak raporlanmaz.
- Sürüm genel bakışı: 315 (3.60.315) kapalı Alpha testçilerine dağıtılıyor. Dahili testte de 315 etkin ve ayrıca numarasız bir dahili taslak var. Alpha son güncelleme konsol ekranında 8 Aralık 2026 01:34.
- Tüm uygulama paketleri listesinde görünen kodlar: 315, 310, 309, 308, 306, 301, 254, 253. En yüksek görünen 315. 316 ve 317 bu listede görünmedi; V316 eski yerel aday kaydı Play yüklemesi değildir. Bir sonraki paket oluşturulmadan önce canlı liste yeniden teyit edilmelidir.
- Konsolda hiçbir form doldurulmadı, başvuru yapılmadı, dosya yüklenmedi, taslak düzenlenmedi, yayın işlemi yapılmadı. Oturum kapatılmadı.
- Önceki kaynak ön denetiminde API 36 uygun, root sürüm kodu 309 ve paket girdisi eski kalıyor. Yeni AAB üretilmedi ve teslim edilmedi. C03 hazırlığı ve C04 uyarı okuma bağımsız yapılabilir; C02 gerçek paket ve C05 dışa açık yayın ayrı kapılardır. Gerçek cihaz ve canlı oyun kabulü hâlâ açık.
