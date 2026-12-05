# Arena Forge Pro V310 · M05 Rüzgâr Kesiği teması

**Test dalı:** `experiment/v310-simple-fx-cleanup`. Taban commit `08a07afd90ef22446ed8efaf2bf2073387719add`. Aktif HTML/ana dal/Play/canlı yok.

Kök neden: Kullanıcının onayladığı V2 turkuaz hazırlık, atlama izi ve kapanış hareketi, ayrı bir stock `fx_ice_slash` görüntüsüyle örtüşüyordu. Buz dikenleri sanki Alize donduruyor veya köklüyor gibi görünüyordu; bu yetenekte ikisi de yok. Orijinal V2'yi yeniden çizme veya buz dokusunu renklendirme reddedildi. Yalnız bu karta ait buz katmanı, ilk hedefte kısa teal rüzgâr parçalarıyla değiştirildi. V2'nin 12 özgün karesi, hazırlığı, iki hedefin HP sırası, arkaya geçiş, ikinci hedef seçimi, zamanlama ve kayıt olduğu gibi. Ayaz Kalkanlısı ve diğer kartların gerçek buzu değişmez. Bozuk/yüklenemeyen yeni atlas stock geri dönüşüne gider.

48 üçgenli bileşen ağ, Blender GLB, 0 Khronos hata/uyarı; 608×76 alfa WebP, 8 kare, 10.352 bayt. Yük düşük kalsın diye oyun gerçek 3D kaynaktan oluşturulan WebP'yi çizer; gerçek zamanlı 3D veya değişmiş minyon modeli değil. Ekranlarda ilk hedef, Alize ve ikinci hasar ayrı okunuyor. Montaj ve video gerçek Chromium savaş motoru, yavaş oynatma; kontrollü yerel koşu, tam maç ya da fiziksel Android değil. Canlı ağ ve cihaz performansı açık.

9 çift × 61 tick (549). İki takım, üç koridor; normal iki hedef 18/11, ilk hedefin kalkanı 0/11, ölüm 1/11, iptal, kaçan hedef ve Toprak Yarıcı ayrı. Normal durumlarda 12/12 onaylı V2 karesi. Aday temas, yalnız mevcut etkinlikte ve doğru tarafa. Bozuk atlas 61 birebir fallback adımı. Ayrıntı `verified.json`.

Referans: [Riot resmî VFX okunurluğu](https://www.riotgames.com/en/artedu/visual-effects), [Riot Katarina konum değişimi](https://www.leagueoflegends.com/en-gb/classic/champions/katarina/), [Supercell Bandit sıçraması](https://supercell.com/en/games/clashroyale/blog/release-notes/the-miner-update-info-2/). Varlık veya mekanik kopyalanmadı; kaynakları yalnız hazırlık/yol/temas ayrımı için kullandım. 

- Önce `be3f1e53e7eea9e54fb932c31b926516a499adcab7887edd614dfc5a56c85c3a`
- Sonra `2925d75291f4ea0707b13c3e0e779151666dbb3d3cce3c1cb06f983da906efec`
- Video `ff3e0c923af1970b40021411640acc7d01f9e272e4fc84c7545585503e3eefdc`
- Taban zincirine `python patch.py base.html candidate.html`. `test.cjs` için Playwright `B` ve `NODE_PATH`. Eski/yeni HTML ile ayrı çıktı; bozuk atlas QA kopyasında yalnız `afM05ContactArt.src` gövdesi `AAAA` ve `ONE=1`. `compare.py baseline-dir candidate-dir corrupt-dir`. Geri dönüş: bu patch adımını uygulama.
- Sonraki: M05 normal hançer teması ve ortak giriş; V2 korunur. Ondan sonra M06 Bulut Dalgıcı.
