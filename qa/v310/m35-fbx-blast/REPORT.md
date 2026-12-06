# M35 Savaş Mühendisi · Patlayıcı Mermi
Arena Forge Pro V310, yalnız deney dalı `experiment/v310-simple-fx-cleanup`. M34 taban commit'i `9ab266978804263b6c1cd48fc473ebef891f20df`; HTML `b9084d2c704a52b3a1b7de7d3eae8bbabd898b9fcde1f5d379de8e8777c8b5ca`. V2 HTML `2a0f4365628607000e71b98528f78ccb4ffc7947dcef15746ab321cdd0f94a00`.

## Neden ve seçim
Stok #3 güçlü sıcak çıkış ve #33 gerçek düşüş kıvılcımı var. Önceki V297 genel kapatması yeni iki olayın çizimini saklıyor; uçuş ile gerçek alan merkezi kolay ayrışmıyor. Eski güçlü iki atlas korundu. Yalnız gerçek `ability_bolt` ile kısa kıvrımlı uçuş, gerçek `ability_burst` ile sabit iniş merkezinde sıcak zemin ışığı, hacimli kıvılcım/duman. Zayıf V1 yer izi yerine V2 iki yüzlü toz ve kor; can çubuğu çizimi değişmedi. Yer etkisi oyun alanı yarıçapından türetilir; ölü/kaçan hedefe yapışmaz. Alan hâlâ boşsa motorun gerçek düşüşü çizilir fakat sahte hasar oluşmaz. Ağ olay listesi ve orijinal animasyonlar korunur; canlı eş istemcisi test edilmedi.

## FBX
[KayKit Character Animations v1.1 CC0](https://kaylousberg.com/game-assets/character-animations), `Rig_Medium_CombatRanged.fbx` SHA256 `b70e1d5ef64fafaad5c50ca2225c238f33ec9622876014f38478deeb10ee2ba4`, Blender 4.3.2 30 FPS. Gerçek `Ranged_2H_Aiming` ve `Ranged_2H_Reload` f1–49, farklı gerçek klipler; M33 2H Shoot ve M34 1H Shoot tekrar edilmedi. İlki hazırlığa, ikincisi toparlanmaya; mevcut 2D karaktere yerinde iki eklem IK. Büyük rig paketi menzilli FBX içermediğinden kullanılmadı. [Riot VFX](https://www.riotgames.com/en/artedu/visual-effects) rolün okunabilirliği için, varlık kopyası yok.

## Test
38 eşli senaryo, **2.364 birebir durum adımı**: 36 mekanik ve 2 tam Canvas çekimli. 740×360 ve 800×360, iki takım, üç koridor. Normal, düşük grafik, hasar almayan hedef, kalkan, ölüm/stün, alan dışına kaçış, gerçek sınır ve 4 hedef tavanı. Gerçek örnekte iki hedef 31/23 HP aldı. Kaçışta aynı iniş merkezi ve sıfır hasar. Kenar testinde eski motor simülasyonu kırmızı tarafta bir hedefi .083'e itti (mavide .077), ötelenme iki adayda birebir ve yarıçap dışına hasar yok; mekanik değiştirilmedi. [Testler](MECHANICS.txt) ve [tam çizim](VISUAL_TEST.txt), [yakın iki takım karşılaştırması](IMPACT.jpg). 6,50 sn, 130 kare gerçek oyun önizlemesi tam decode edildi ve iki takımın oynatım sırası/temasları incelendi. SHA256 `bdaa3b6c631588af21f0ac0539e14b510c34e4c520fe7c1483e564c356767dcf`.
 
Aktif dal, ana dal, Play, canlı, fiziksel Android/FPS yok. Geri dönüş: M34 yamasından sonra zinciri bitir. Sırada M36 Alev Silahçısı.
