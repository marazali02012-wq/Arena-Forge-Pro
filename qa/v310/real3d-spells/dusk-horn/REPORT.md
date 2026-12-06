# Arena Forge Pro V310 / Alay’na: Karanlık Boynuz (al_drain)

Yalnız büyü efekti, `experiment/v310-real3d-effects`. Önceki 23 büyü `bd3c897c98c353dc2226edfa8be20a029b118f27`; ürün dalı `e19bc23033c7a80d22f2b4ec084283a6674b4b91`. Karakter, FBX, HUD, ana/ürün/canlı/Play kapsam dışı.

## Kök neden ve seçim
- .4 sn hazırlık; native koridor çözümüyle 1.3 sn taban sersemletme. Sv4 22 taban delici hasar ekler; Sv7 .12 itme ekler, .035–.965 sınırına takılır; ölü veya bariyer itilmez. Native hasar bağışıklığı ve stun davranışı ayrı; birbirine çevrilmedi.
- ALT3: düz çizgiyi kalınlaştırmak, darbe noktalarını varsayılan süslemek veya hacimli gergedanın ardından yalnız gerçek native etkiyi göstermek. Son seçenek: sersemletme uzarsa veya HP/emici kalkan azalırsa kıvılcım. İtiş izi sadece uygulanan hareket aralığına çizilir. Native kuyruk kullanılırsa gerçek uygulama noktasındaki kuyruk nesnesi aynı WeakMap ile eşleşir; birimin konumuna render kodu yazmaz.
- [Riot VFX](https://www.riotgames.com/en/artedu/visual-effects) durum/tema okunabilirliği; hiçbir dış varlık alınmadı. 284/236 gerçek üçgen gergedan; 40/24 darbe, 14/8 itiş izi. 4/2 eşli olay, her olayda en fazla 5/3 görünür nokta; eski 2B korunur. Fiziksel Android/FPS ve kullanıcı görsel kabulü ayrı.

## Tekrar üretim
- Önceki exact HTML `c926aee8821eb36f83854604bac221db91039668ee5ae062b5c843c31855fb5f`, aday `737b5a9ff8e3c6cebe8a35cf9cbc15366e1ff7dd295e54dd8522fde7af7f37fe`. `python patch.py old.html new.html`; `--reverse` tam geri dönüş.
- Chromium/Playwright: `MOVIE=1 bash run.sh`; normal/düşük `python compare.py old-0/result.json new-0/result.json` ve 1; `python boundaries.py new-0/result.json new-1/result.json`, `bash fallback.sh`, `bash red.sh`, `python syntax.py new.html`. Eşli eski büyülerin fixture dosyaları için `FIXTURES` ve `PROOFS` ile `prior-paired.sh`.

## Sonuç
- 68 eşli karşılaştırma (34 senaryo × normal/düşük; iki taraf, üç koridor, 740/800), 3894 motor, 1292 çizim adımı, 356 eski atlas birebir, 3746 yeni 3B çizim ve 1030 tek kompozit. Motor izleri aynı.
- Boş ve engellenen koridorda sahte çarpma yok; daha uzun stun süresi olan rakipler sahte darbe almıyor. Bariyer ve harita kenarındaki hareketsiz hedef için itiş izi yok. Testte ayrıca açılan native ertelenmiş kuyruk yolunda iki ayarda da 5 gerçek itiş ve 5 makbuz kontrol edildi.
- 3×54 WebGL geri dönüş adımı (GPU yok/gerçek kayıp ve geri geliş/aynı karede kopya hatası). RED: eksik hücum, kaydırılmış darbe, hareket yokken itiş izi reddedildi. 111 gömülü JS sözdizimi. [Karşılaştırmalar](COMPARE.jsonl), [sınırlar](BOUNDARIES.log), [geri dönüş](FALLBACK.log), [RED](RED.log).
- [Normal](NORMAL.webp) ve [düşük](LOW.webp), iki takım. MP4 720×764, 136 kare, 6,8 sn, 674298 bayt SHA256 `150a003e9bf1d55139ce77160de860c6d905097557e064ef40ae5726ac1b7a7d`; tam çözümleme ve özel uzak kopya checksum doğrulandı.
- Önceki 23 eşli test geçti: 14 ham kayıt birebir, 9 sahne motorun ölçülen koridor bağlantı noktasına göre doğrulandı. [Regresyon](REGRESSION.log).
- Sırada **Karanlık Yankı**. Fiziksel Android ve kullanıcı görsel kabulü ayrı. Yayın yapılmadı.
