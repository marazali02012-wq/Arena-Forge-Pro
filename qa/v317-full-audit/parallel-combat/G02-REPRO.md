# G02 — Özgün fark açık, yeniden kurulan senaryo eşit

İlk rapordaki vaka: 800×360, rakip alt koridor, kare indeksi 50, 2,040 sn, X=.5338400000000011, HP 88/89. Özgün test betiği, seed, başlangıç birim listesi ve HP=1 değişikliğinin yer/zaman sırası bulunamadı. Genel hata takibi ve V319/V320 raporları bu parametreleri içermiyor; atıf yapılan iki Drive öğesi yalnız statik test betiği ve çıktısı. Bu nedenle aşağıdaki deneme özgün vakanın tekrarı kabul edilmez; farkın kök nedeni ve G02 açık. Oyun koduna dokunulmadı.

## Kontrollü yeniden kurma

Gerçek iki sürüm HTML'siyle çevrimdışı Chromium/Canvas, 800×360, rakip bakış, alt koridor, iki gerçek M01 birimi 1 HP, 4225 seed, sabit 40 ms tick, başlangıç x=.605/.395, cd=2.04. 120 eş kare boyunca sıra, hasar, giriş mitigasyonu, HP/X, portal ve savaş RNG durumu kontrol edildi. 50. indekste rakip HP=1, X=.5339300000000005: özgün 88/89 yok. 51. indekste 2,080 sn; iki sürümde de iki adet 23→23 azaltım girdisi/çıktısı ve aynı sırada iki hasar, ölüm ve öldürme. Tüm 120 kayıt karşılaştırıldı; dar örnek çıktı `G02-SONUC.json`. 740/WebGL/gerçek cihaz, doğal maç ya da tüm kartlar için genelleme yapılamaz.

Yerelde bir Chromium örneğiyle sırayla: `CHROMIUM=/path/to/chromium python g02-verify.py v319.html g02-v319`, sonra aynı komutla v320. `g02-compare.py g02-v319 g02-v320` eş kayıtları doğrular ve özet JSON basar.

## G01 izole WebGL — BLOKE

G01 WebGL ön uç testi stok V320'de `WebGL unavailable` ile durdu. Tam kaynak `glInit` fonksiyonu SwiftShader dahil yazılım WebGL algılandığında bilinçli olarak Canvas'a dönüyor (`software-webgl-canvas`). WebGL sonucunu Canvas olarak gizlememek için test durur; kodda sürücü algılama atlatılmadı. G01 Canvas kabulü ayrıdır ve fiziksel Android/WebGL kabulü değildir.

G01 görsel yedeği: [Drive](https://drive.google.com/file/d/1Grf7XfIjm6FEVYG9UM9GxErRIbPVU_PI/view), paylaşılmıyor, SHA256 `171731d763f3d513a85ced402bedc6eb96abf4324fb546cd14536691551a30bb`.
