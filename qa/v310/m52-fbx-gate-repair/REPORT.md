# Arena Forge Pro V310 · M52 Kapı Ustası / Kapı Tamiri

Yalnız `experiment/v310-simple-fx-cleanup`. Önceki M51 `9cfd9074c9a034f39e1568f8bd71b14c0fc62f73` / HTML `3fa89d331fed83d00866bdca7dd4c9bfdb6579be89e2359f45ffe124c8dd3cc2`. M52 HTML `b722a3c69598c946ff968b7395be6ff702ca33a77caa5aff58ee8f0ce947f679`. Ürün tabanı `restart/v310-original-baseline` `e19bc23033c7a80d22f2b4ec084283a6674b4b91` değişmedi. Önceki koridor/portal ölçeği düzeltmesi yeniden yapılmadı.

## Görsel
Eski güçlü mavi kalkan ışığı korunur. Kazanılan can gerçekten pozitifse portal yanında kısa bronz tamir parçaları; ayrı senaryoda yeni kalkan kazanıldığında yalnız uygun dosta yeşil metal destek. Portal zaten tam dolmuşsa sahte tamir yok, eski daha güçlü kalkan geçersiz biçimde yenilenmiş gibi gösterilmez. Yeni destek gerçek emici kalkan tükenince veya süresi bitince durur. Yeni ağ olayı ve durum alanı yok; mevcut hasar, denge, amblem, sahne ve 2D gövde değişmedi. Başlık Usta'nın silüetinden yana alındı. [Yakın kıyas](DETAIL.jpg): portal ve kalkan yerleri farklıdır.

## FBX ve geometri
[KayKit Character Animations, CC0](https://kaylousberg.com/game-assets/character-animations), `Rig_Medium_Tools.fbx → Lockpick`, f1–91, 30 FPS, Blender 4.3.2, SHA256 `83fe62f77d03caa1b221d3ce1e7b9377f486cff978204061784f9944caa00a32`. Hazırlıkta iki elden örneklenen atölye kıvılcımı. 2D karakterin gövdesine yeni kemik eklenmedi. Her metal parça altı üçgen, yana vuran ışığı gösteren hacimli kıvrım, tam gerçek zamanlı 3D motor iddiası yok. [Riot VFX](https://www.riotgames.com/en/artedu/visual-effects) okunurluk referansı.

## Doğrulama
**48 eşli vaka / 3.720 eş motor adımı**: [36 mekanik](MECHANICS.txt), [2 oyun videosu](VISUAL_TEST.txt), [6 çizimli uç durum](EDGE.txt), [4 gerçek emiş/tükenme ve süre](ABSORB.txt). 740×360 / 800×360, iki takım, üç koridor. Portal 37.619→38.730 (+1.111); açık 49 ise yalnız +49. Mevcut ölçek `round(12×39819/430)`; 12 güncel HP değil. 1.500 max HP örneği 256 emiş / 3 sn; gerçek 60 hasar canı düşürmeden emildi, ikinci büyük darbe kalan kalkanı tüketince yeni görüntü durdu. Eski daha güçlü 480 değişmedi. [Önce/sonra kareler](IMPACT.jpg), video 100 kare/5 sn, H264 tam decode, SHA256 `128823a589b8ac2ac72229913883bb818711cc033cc8cc73a185b3c82f77e3e3`. Fiziksel Android/FPS, tam maç ve canlı yok. Ana dal/Play değişmedi. Geri dönüş M51 zinciri. Sırada M53 Kırağı Dokuyucusu.
