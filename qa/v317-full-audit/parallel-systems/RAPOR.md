# V320 · Karanlık Geçit PvP ikinci koltuk kart döngüsü

**Doğrulanan regresyon:** V320'nin temel aldığı ilk toplu V317'de zaten görülmüş olan ikinci koltuk kart çekmeme hatası tam V320'de hâlâ mevcut. V317'nin [bulk-peer-hand onarımı](../bulk-peer-hand/RAPOR.md) daha sonraki ayrı zincirdeydi; V320 görsel zincirine taşınmamıştı. Yeni bir hata kodu açmak yerine aynı kusuru V320 exact kapsamına bağladım.

- Baş: `8434410ec2164a8317757ee9ebc11161623616b2`. V319 ve V320 [depodaki exact üreticiler](../v319-visual-candidate/RAPOR.md) ile yeniden yapıldı; V320 `585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777`.
- İki ayrı Chromium, 740×360 ve 800×360. Gerçek yerel WebSocket kuyruğu ve iki ayrı koltuk; bot veya pes etme yok. Yapay hesap/ödül adaptörü ve yalnız loopback; canlı Supabase veya fiziksel cihaz değil. Sunucu derlemesi v3.60.106, candidate.js SHA256 `6bcada581d0643832da9baee62bd5eabd19d635daf9576f8753b4cb1b47ba23a`.
- İlk doğal maçta [36,3 saniye kaydı](V320-KARANLIK-36S.json): host gerçek 8 kart harcadı/7 çekti, peer 5 harcadı/0 çekti. 800×360 oyun ekranını gözle inceledim: aktif savaş ve üç kalan kart görülüyor. Sonuç ekranı ile iki yeniden açılış ölçülmeden ekran görüntüsü çağrısı zaman aşımına uğradı. Yerel sahte RPC sayacı 1 görünse de bu başarılı sonuç veya tek ödül/kalıcılık kanıtı değildir.
- Dar test: iki koltuk bir kartı oyun arayüzünden gerçekten sürükledi. Sabit 9 saniye varsayımı ilk koşuda host'un gerçek 10,766 s çekim zamanından önce ölçtü; fixture reddedildi, oyun değişmedi. Son ölçüm her iki işlenmiş kartın gerçek son tarihinden sonra.
- **RED exact stock:** host 5→4→5, bir çekim; peer 5→4→4, sıfır çekim, zamanı geçmiş bir öğe kuyrukta. **GREEN aday:** her iki koltuk 5→4→5, tam bir çekim ve bir ıskarta, çekme destesinden tam bir kart eksildi, bekleyen öğe yok; sıfır sayfa istisnası. [RED ham kanıt](V320-EL-RED.json), [GREEN ham kanıt](V320-EL-GREEN.json).
- Yalnız mevcut yerel çekim fonksiyonu ayrıştırıldı ve geçerli host snapshot saati işlenince peer için çağrıldı. Oyun dengesi, hasar, enerji, cooldown, rakip bot el işlemleri, kimlik, sonuç ve ödül değişmedi. İki ankraj birebir tekil; ters diff exact. İzole çıktı `205362b2842ffef77a902a3356b0f8d413528ff30bb37c373d4b4268ed7e1ddc`; ana çalışma dalına birleştirme yok. Geri dönüş: yamayı uygulama.

Tekrar: `python apply-v320-peer-hand.py v320.html v320-peer-hand.html`. Ardından `bash run-hands.sh red 585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777 v320.html` ve `bash run-hands.sh green 205362b2842ffef77a902a3356b0f8d413528ff30bb37c373d4b4268ed7e1ddc v320-peer-hand.html`. Yerel sunucu klasörü AFP_SYSTEMS_SERVER ile seçilebilir. Kısa runner ekran yakalamaz, oyun Canvas ve kart tıklaması gerçek. Tam kabul için yeni adayda doğal maç + iki sonuç/makbuz + yeniden açılış ve henüz açık 2v2/canlı/fiziksel testler gerekli.

## İzole adayda tam yerel maç ve iki sayfa yenilemesi

- Aynı SHA `205362b2842ffef77a902a3356b0f8d413528ff30bb37c373d4b4268ed7e1ddc` ile, Karanlık Geçit, iki bağımsız tarayıcı profili ve yine gerçek yerel WebSocket. Sonuç yolunu bloke etmemesi için ekran görüntüleri bu koşuda devre dışı. Bu test görsel kabul değildir.
- 71,86 sn, **portal** düşüşü: iki istemci koltuk 1'i aynı kazanan olarak kaydetti. Başlangıç 100/100 kupa ve 250/250 kredi; sonuç 125/80 kupa, 650/375 kredi. Zafer bir kez, mağlubiyet bir kez; her oturumda aynı maç için **bir** makbuz. Soket sunucusunun yerel taklit-ödül adaptörü tek RPC çağrısı kaydetti; bu PostgreSQL/gerçek Supabase testi değildir.
- İki koltuk 14/16 gerçek kart harcaması (13/15 yeni çekim), en çok 13 birim, sıfır sayfa istisnası. Her profil iki kez yeniden yüklendi; aynı açık tarayıcı bağlamlarında dört sayfa yenilemesinde makbuz/kupa/kredi/geçmiş ve zafer-mağlubiyet sayacı birebir korunuyor. Tarayıcı süreci kapatılmadı; soğuk başlatma veya fiziksel disk kalıcılığı ölçülmedi.
- [Sonuç ve yeniden açılış](V320-KARANLIK-SOGLUK.json), [çekim ölçümleri](V320-KARANLIK-METRIK.json), [yerel sunucu](V320-KARANLIK-SUNUCU.txt). Önceki RED kayıtları korunuyor. Yayın, ana dal ve diğer ajanların çalışması değişmedi. Diğer 8 modun bu tam adayda doğal regresyonu, gerçek 2v2, canlı ödül/sohbet ve fiziksel cihaz açık.
- Tekrar: önceki bölümdeki exact aday üretiminden sonra `bash run-full-fixed.sh /tam/yol/v320-peer-hand.html`.

## Sancak Hâkimiyeti aynı V320 adayında

- Aynı SHA `205362b2842ffef77a902a3356b0f8d413528ff30bb37c373d4b4268ed7e1ddc`, 740×360 ve 800×360, ayrı tarayıcı bağlamları ve yalnız yerel WebSocket. Sancak, Karanlık Geçit'in tekrarı değildir; normal bitişi **bayraklar** oldu (58,34 sn), portal sonucun sebebi değil.
- İki istemcide aynı kazanan (koltuk 2), 100→125 / 100→80 kupa, 250→685 / 250→365 kredi. Bir sonuç ve bir kayıt makbuzu/istemci; yerel taklit adaptörü maksimum bir RPC. 11/13 gerçek kart harcaması, 10/12 çekim, üç koridorda gerçek birim, sıfır sayfa hatası. Dört sayfa yenilemesinde aynı makbuz, kupa, kredi ve geçmiş. Soğuk süreç yeniden başlatma/gerçek veritabanı değil.
- [Sonuç](V320-SANCAK-SONUC.json), [çekim/koridor ölçümleri](V320-SANCAK-METRIK.json), [yerel sunucu](V320-SANCAK-SUNUCU.txt). Tekrar: `bash run-flag-fixed.sh /tam/yol/v320-peer-hand.html`. Görsel kabul, 7 diğer modun aynı adayda regresyonu, canlı/2v2 ve fiziksel testler açık.
- Karanlık Geçit [özel Drive QA yedeği](https://drive.google.com/file/d/1PzZwQbWmjxMSG-Yhp0Fk3hihdjVYcHKQ/view), 15.876 bayt, SHA256 `3a71c0e8c29b3e1d95faf43bef2be3eb5114f6b4a748eef53c8ac60b328b08be`, Drive ve yerel eşit, CRC temiz, yalnız hesap sahibi.

## Gizli Bölge aynı V320 adayında

- Aynı exact SHA `205362b2842ffef77a902a3356b0f8d413528ff30bb37c373d4b4268ed7e1ddc`, 740×360 ve 800×360. İki ayrı Chromium, yerel PvP Gizli Bölge kuyruğu, doğal portal bitişi **115,30 sn**; iki bağımsız istemci de koltuk 1'i kazanan gördü.
- 100→125 / 100→80 kupa ve 250→625 / 250→365 kredi; oyuncu başına tek makbuz. Yerel sahte ödül adaptöründe tek RPC. 27/28 gerçek oynama, 26/27 çekim, en çok 16 birim, 0 sayfa hatası. Her oyuncuda iki sayfa yenilemesi; dört yenilemede aynı makbuz, kupa, kredi, geçmiş ve kazanma/kaybetme kayıtları.
- [Sonuç](V320-GIZLI-SONUC.json), [çekim ölçümü](V320-GIZLI-METRIK.json), [yerel sunucu](V320-GIZLI-SUNUCU.txt). Tekrar: `bash run-secret-fixed.sh /tam/yol/v320-peer-hand.html`. Bu Gizli Bölge'nin üç aşamalı PvE zinciri değildir. Üç ayrı PvP modu bu hash üzerinde doğrulandı; tam 9-mod offline matrisi, fiziksel cihaz, görsel kabul ve gerçek 2v2/canlı ayrı.
- Sancak [özel Drive QA yedeği](https://drive.google.com/file/d/1xuMzpFcqS0w1bf8SiHA5DAM07dKjrKx7/view), 8.587 bayt, SHA256 `5ee81d2cc874d9b852090a233e363c5e7162231ab4fc1e4056262417439acd29`, Drive ile eşit, CRC temiz, yalnız hesap sahibi.
- Gizli Bölge [özel Drive QA yedeği](https://drive.google.com/file/d/1Xtyj_tbJY2irlybVbT6VpXDLLBPM_fhP/view?usp=drivesdk), 8.610 bayt, SHA256 `67653bdcbe7b73272a931bb8d0696575ee2bea9c67732008db303b4b2e06569c`, yerel/Drive SHA ve MD5 eşit; CRC ve içerik hashleri temiz, yalnız hesap sahibi.

## Çevrimdışı solo Kolosus (2v2 değil)

- Aynı aday SHA `205362b2842ffef77a902a3356b0f8d413528ff30bb37c373d4b4268ed7e1ddc`, 740×360 ve 800×360 ayrı çevrimdışı Chromium. Misafir ve mevcut solo başlatıcı; normal kart sürüklemeleri, gerçek boss ve saldırı atlası, 20/30 oyun saniyesinde doğal zafer, 6/7 sürükleme. Sonuca, cana, hasara ve ödüle müdahale edilmedi. Girişte QA sabit tohum kullanır.
- İki boyutta birer zafer, kayıt seviyesi 1→2, 250→450 kredi, +1 Kolosus modu jetonu, kupa 0. Her tarayıcı bağlamında iki yeni sayfada profil, seviye, kupa ve mod kaydı değişmedi. Sayfa hatası yok. Fiziksel cihaz, gerçek dört oyuncu ve canlı kabul kapsamında değil.
- [740 ham veri](V320-KOLOSUS-740.json), [800 ham veri](V320-KOLOSUS-800.json), [saldırı ve sonuç ekranları](Kolosus_KANIT.webp). 800 sonuç karesinde mevcut sandık kılavuzu zafer yazısına yakın; 740'ta da kılavuz var, farklı yerde. Bu belirli karelerde görsel kabul verilmiyor; kılavuz metni/mekanizması değiştirilmedi.
- Çalıştırma: `CHROME=/yol/chrome-headless-shell python verify-solo-kolosus.py v320-peer-hand.html w740 win 740`; 800 için ayrı çıktı klasörü ve `800`. Oyun kaynağı değişmedi. Tam çevrimdışı 9-mod matrisinde bu SHA için 1 doğrulanmış senaryo; önceki üç PvP denetimine eklenip 4/9 denmez.
- Solo Kolosus [özel Drive QA yedeği](https://drive.google.com/file/d/1Ok823IUei5Dy49msFsz20P17wjLIncAj/view?usp=drivesdk), 1.772.481 bayt, SHA256 `72a4711465930ef3c28984597df8bcd3a8ff4f4a9beb2fe6f3f6124fcc3dc85a`, yerel/Drive SHA ve MD5 eşit; CRC ve içerik hashleri temiz, yalnız hesap sahibi.
