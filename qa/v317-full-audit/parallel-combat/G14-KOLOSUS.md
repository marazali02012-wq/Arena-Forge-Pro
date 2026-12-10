# G14 — Solo Kolosus atlas gölgesi; yakın vuruş ayrı açık

Exact shared G14 Kadim Dev sonrası `fdba4d5f0c1fe1bcce6b73977f3d9c0df3a53b1dade51bbe05825df57c713fa6`; bu yalıtılmış aday `bbeae555cb0cf6017e4efe2e92f7fc01100f91269f9ded70d5053139d774ceed`. 740×360 ve 800×360 yerel Chromium Canvas, gerçek Kolosus 1. seviye solo açılışı. Canlı veya 2v2 online değil.

- Somut hata: boss gövdesinin altında ortak arena gölgesi (0,46) ve karakter atlasının ayrı koyu elipsi (0,68), Y merkez farkı ~0,58 CSS px. Bu boss düşüşündeki gölge veya Kadim Dev'in rig elipsi değil.
- Yama yalnız çevrimdışı solo Kolosus'ta tüm dört canlı atlas resmi hazırsa ortak gölgeyi atlar; atlasın kendi ayağa hizalı gölgesi kalır. 2→1 boss, sahne 4→3; iki sıradan birimin gölgeleri aynı. Ortak geçit kapanınca tek özel gölge, atlas bulunmayınca üç normal gölge (boss dahil) iki sürümde de aynı. Boss art/atlas fazı, hedef/gövde/ayak konumu, çizim sırası, normal 18 ve özel 21, son gerçek 336 HP vuruşu ve sonuç eş. 164 eşli gerçek motor örneği. Mevcut Kadim Dev yaması ve ölüm/online yolları kapsama alınmadı.
- **Ayrı açık G03 benzeri yakınlık:** Normal Kolosus vuruş mesafesinde (yaklaşık .153) 34 gerçek örnek/genişlik, 5 baş-piksel örneği örtüşmüyor. Kontrollü .0561 yakın normal vuruşta iki ön-isabet karesi/genişlik, M01 önce çiziliyor ve başın 5/5 alfa örneği boss altında kalıyor. Gölgelerle ilgisi yok; gölge yaması bunu değiştirmedi. Nokta örnekleri tüm vücudu kanıtlamaz. Menzil, hitbox veya hasarı değiştirme.
- Sekiz gerçek yakın kırpım gözle denetlendi. Bu adayın bir üst sürüme/pin'e aktarılması ayrı iş. WebGL, fiziksel Android ve diğer bosslar açık.

`python g14-colossus-patch.py canonical.html candidate.html`; `node g14-colossus-final.cjs [HTML] [OUT]` iki kaynakta; `python g14-colossus-compare.py [RED] [GREEN]`. Geri dönüş: bu ek adımı çıkar.
[Özel Drive savaş kareleri](https://drive.google.com/file/d/17rza-AH0oCh2U1BlWO-EgQCIO2N8-SE9/view) SHA256 `fe90cd29e61bd08bfdb12d5defd01845506ffcbf8daa9f9626cfbb543d9a44c2`.
