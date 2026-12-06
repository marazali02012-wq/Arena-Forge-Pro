# M39 Büyücü · Büyü Mührü
Arena Forge Pro V310 deney dalı `experiment/v310-simple-fx-cleanup`. Taban M38 `608fda6a8617a5021fa3191b8c38b1fd61bccf13`, HTML `4a0bea9bc629b41015d2479c98770365f33c04fcd12c1bcda14eec4b4eec289a`. Aday HTML `6b7d6433cbadb643e7fe5060338fad0921a85c0641a6bb244aed104a60df6a87`.

## Neden ve çözüm
Orijinal güçlü mor mühür diski (#29) durur. Eski ortak V297 temizliği ayrı hasar temasını kapatmış. Yeni pembe-mor kırıntı yalnız gecikmeli gerçek hasar veya kalkan emilimine bağlanır; hedef kaçarsa veya son anda bağışıklık alırsa ikinci parlama çıkmaz. Sonraki küçük ayak mührü yalnız gerçekten uygulanan zayıflığı izler. Baştan daha güçlü zayıflık varsa bizim işaretimiz çıkmaz; değiştirildiğinde de söner. İlk disk, normal saldırı, karakter çizimi, hedefleme/ağ kayıtları aynı; canlı ağ eşi test edilmedi.

## FBX
[KayKit Character Animations v1.1 CC0](https://kaylousberg.com/game-assets/character-animations), `Rig_Medium_CombatRanged.fbx` SHA256 `b70e1d5ef64fafaad5c50ca2225c238f33ec9622876014f38478deeb10ee2ba4`, Blender 4.3.2 30 FPS. Gerçek kısa `Ranged_Magic_Spellcasting` f1–21. M31'in Raise ve M28'in Summon kliplerinden farklı. Mevcut 2D üst gövdede sol asa ve sağ el için sınırlı IK; normal saldırı/ayaklar korunur. [Riot VFX](https://www.riotgames.com/en/artedu/visual-effects) gerçek eylem ve durumun farklı okunması için referans; varlık kopyalanmadı.

## Test
- Stok örneği 23 HP; mühür 2,25 saniye normal %18, boss %6,5. Motor .13 gecikme, gözlenen .16 sn (40 ms adımlar). İki takım, üç koridor ve 740×360/800×360 Chromium. Kaçış, menzil, stün, bağışıklık, bariyer, ölüm, güçlü önceki/sonraki zayıflık ve kalkan. [Mekanik](MECHANICS.txt), [tam video](VISUAL_TEST.txt), [kenar durumları](EDGE.txt) ve [gerçek kareler](IMPACT.jpg).
- Aktif dal, ana dal, Play, canlı ve fiziksel Android/FPS yok. Geri dönüş için zinciri M38 sonrasında bitir. Sırada M40 Mavi Büyücü.
- **52 eşli vaka ve 3.204 birebir motor adımı.** 40 mekanik, 2 tam video, 10 tam çizimli kenar vaka. Kaçışta ikinci darbe ve hasar yok; geç bağışıklıkta varsa eski durum mührü sürüyor ama vuruş hasarı/parlaması yok. Daha güçlü zayıflık varsa yalnız gerçek darbe görülebiliyor, yanlış zayıflık işareti yok. 174 kare/8,70 sn gerçek Canvas videosu baştan sona açıldı, iki takım ve yakın kareler incelendi. SHA256 `0fef935653007234aeafa7dd8c473401ec9422e48a0dc7f66073c999a755cd7b`.
