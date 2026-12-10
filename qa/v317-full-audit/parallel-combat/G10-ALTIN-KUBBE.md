# G10 — Altın Nöbet kalkan kubbesi yığılması

Exact V320 → izole görsel aday SHA256 `efb4b21056228f9ce808a2c05bdaa05d79d5b91d3c9ceabdb01bcb6bd46dc77e`. Önceki Çelik Siper `gold_burst` onarımından ayrı: burada mevcut Altın Nöbet kubbe görseli üst üste dört kere çizilip gövdeyi örttü.

- RED: 740/800 ve iki takım, gerçek Altın Nöbet +150 HP, ana kalkan 360 ve yan dostlar 180; özel olaydan gelen dört kubbe. Bir birimin 10×16 CSS px gövde örneğinin tamamında bileşik kalkan alfası %55 üstü, tepe 206/255, en yüksek bölge ortalaması ~205/255. Eşli kalkan-çizimsiz kontrol yalnız resim çizimini atlar, gerçek kalkan/HP değişmez.
- Yama: Altın Nöbet'e ait altın kubbeler çizimde gerçekten kesişiyorsa, var olan tek kubbe opaklık bütçesini aralarında böl. Başka renk, tek kubbe, atlas/doku, geometrik konum, mevcut efekt ve kalkan kuralları değişmedi. Dört örneğin gözle kıyasında asker gövdesi tekrar belirgin; kubbenin mevcut kenarı ve diğer efektler görülüyor.
- Aday tepe 108–109/255, gövde ortalaması en çok ~108/255, %55 üstü alan 160→0. 4×145=580 eşli yoğun adım; HP, iyileştirme, emilim, zaman, RNG, portal, kaç kubbe/atlas karesi/konum aynı. Oluşma, bekleme, kırılma 12–15 görüldü; çatlak 8–11 bu yükte görülmedi, kabul sayılmaz. 740 canlı kontrollü tek altın (57 çizim adımı) ve tek Ayaz mavi (92 çizim adımı), toplam 290 eş adım ve aynı alfa/çizim. İlk Ayaz test bekleyişi yanlış rig kontrolünden ötürü başlamadı, atlas hazırlık ölçümü düzeltilip yeniden çalıştı. Tam doğal savaş, Android, WebGL ve FPS kabulü açık.
- Yalnız çizim adımı. Bütünleşik veya yayın adayı değildir. Geri dönüş için bu patch adımını çıkar.

`python g10-domecluster-patch.py v320.html candidate.html`. `g10-domecluster-verify.py` (stock için `stock,muted`, aday için `G10_MODES=stock`), kontroller için `QUICK=1 G10_MODES=single,blue` iki kaynağa `g10-domecluster-controls.py`. Sonra `g10-domecluster-compare.py stock candidate controls-stock controls-after`.
[Özel Drive önce/sonra ve çizimsiz kontrol](https://drive.google.com/file/d/1Hb-iDQ3yLJEStLLoqF5PkN6bCCf-10yP/view) SHA256 `487d7f227d98ab71b0f020705c00988c769704b45473085c15bb406bca066b47`.
