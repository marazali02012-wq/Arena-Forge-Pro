# M36 Alev Silahçısı · Köz Yelpazesi
Arena Forge Pro V310 deney dalı `experiment/v310-simple-fx-cleanup`; M35 taban `17d77f1a734ec616172ab86443a7c35ebc3c9436` / HTML `2a0f4365628607000e71b98528f78ccb4ffc7947dcef15746ab321cdd0f94a00`. Aday HTML SHA256 `58e2df4272270bcf278774e6d9c880dfa2ad295dddd5643f220c9e2e1317bd4c`.

## Neden ve çözüm
Orijinal güçlü şarj ve alev yelpazesi korunur. Motorun kısa `scorch` olayını genel açmak ölü/bağışık hedefte sahte yanmayı çizdirirdi; onun yerine yalnız motorun gerçekten eklediği/uzattığı `burn` nesnesine ayrı katman bağlandı. Közler hedefin ayağını izler, yanma bitince, hedef ölünce veya daha güçlü farklı kaynak etkisiyle değişince söner. Öndeki alev ve takip eden gerçek durum aynı anda görünür; farklı grafik modunda az parçacık, normal atış ve ağ olayları değişmedi. VFX olayı ağda yeni alan taşımaz, canlı eş istemcisi test edilmedi.

## FBX
[KayKit Character Animations v1.1, CC0](https://kaylousberg.com/game-assets/character-animations), `Rig_Medium_CombatRanged.fbx` SHA256 `b70e1d5ef64fafaad5c50ca2225c238f33ec9622876014f38478deeb10ee2ba4`, Blender 4.3.2 30 FPS. Gerçek sürekli `Ranged_2H_Shooting` f1–33; M33'ün tek `Ranged_2H_Shoot`, M34'ün 1H Shoot ve M35'in Aiming/Reload klipleri tekrar edilmedi. Hazırlık ve toparlanma ağırlığı ile 2D mevcut rig; yürüyüş/duruş kök koordinatı değiştirilmedi. [Riot VFX](https://www.riotgames.com/en/artedu/visual-effects) rol ve gerçek durumun okunabilirliği için, varlık kopyası yok.

## Test
- 740×360 / 800×360 Chromium, iki takım ve üç koridor. Aynı hedef + arkasındaki iki geçerli hedef, örnek 13/13/13; 2,5 sn boyunca hasar hesaplaması 2,8 can/s oranı, gerçek adımlar ve ağ olayları aynı. Menzil dışı/kaçış, stün, düşük grafik, kalkan, bariyer, bağışıklık, ölüm, daha güçlü önceki ve sonradan gelen yanma. [Mekanik](MECHANICS.txt), [tam çizim](VISUAL_TEST.txt), [kenar durum çizimleri](EDGE.txt) ve [görsel kanıt](IMPACT.jpg).
- Ana/aktif dal, fiziksel Android/FPS, Play ve canlı değişmedi. Geri dönüş için yama zincirini M35 sonrasında durdur. Sıradaki M37 El Arabalı Topçu.
- **48 eşli vaka, 2.964 birebir motor adımı**. 36 mekanik vaka, 2 tam çekim ve 10 çizimli kenar vaka. İki yön, bağışıklık/bariyer/ölümde ateş yok; daha güçlü yanma bağlanmadığında veya bizim yerimize geldiğinde yalnız doğru katman kaldı. Kesintisiz 174 kare/8,70 sn H.264 gerçek savaş videosu decode edildi, iki yön ve yakın kareler incelendi. SHA256 `a089214eddc9ae70934b43f9bab90ee2385af4aab10de7fc744e06706e108a83`.
