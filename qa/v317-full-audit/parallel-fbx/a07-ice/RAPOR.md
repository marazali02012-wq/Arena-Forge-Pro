# A07 Buz Elementali · kristal yalnız gerçek hedefte

Exact V320 `585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777`, yerel aday `1f31e9cba5e52aef72bb6f1a1f5aab12ec558c0807e0e63a5f13775732ded9fc`. 48/48 kontrollü Chromium senaryosu (740×360 ve 800×360, iki takım, üç koridor); 4.032 mekanik/FBX adımı eş. Arşiv `qa/v310/m31-fbx-ice` commit 228d032538938460a4bc9d321f2f8081afe55c32; 64 M31 KayKit anahtarı exact kaynakla birebir. Yeni çizim, rig veya poz değişmedi.

- Normal hedef 10 HP, önce yavaşlatılmış hedef 15 HP. Boşa giden 12 şerit kaçışında 0 HP/0 kırılganlık ve sahte kristal atlası 480 çizim çağrısından 0'a indi. İlk hedef kaçsa bile gerçek ikinci hedef 10 HP alıyorsa atlas onu 12/12 vakada izliyor. Mevcut geçerli hedefin konumu ve isabet zamanındaki çizim korunuyor.
- İki genişlikte eşli gerçek oyun görselleri (aynı j47 adımı, yaklaşık .375 sn temas sonrası): `KANIT.webp`. Mod ve cihaz kapsamı değişmedi.
- Tekrar: `python apply-a07.py exact-v320.html candidate.html`; `CHROMIUM=/path/to/chromium python verify.py exact-v320.html before`; aday için `STRICT_ICE=1` ekle ve `candidate.html after`; `python compare.py before after`. Ana/kurtarma dalı, canlı, Play ve AAB değişmedi. Fiziksel Android ve online test yok.
