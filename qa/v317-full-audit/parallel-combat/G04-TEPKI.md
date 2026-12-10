# G04 — Hasar tepkisi ve normal saldırı devamlılığı

**Sonuç:** Bu M01 normal saldırı vakasında V320'de aşırı geri tepme ya da saldırının kesilmesi görülmedi; oyun yaması eklenmedi.

- Önceki V316/V317 B01 Taş Devi–Ağır Zırhlı kanıtı: iki boyutta 113'er eş adım; görsel tepki 0,1588 → 0,0814. V320, yumuşatılmış rig değerlerini (tepe .10 ve sönüm .043) ve normal atlas saldırı önceliğini zaten taşıyor.
- Resmî olmayan QA pozitifi: **yalnız** V320 rig değerleri .10/.043 → .18/.068 geri çevrildi. Bu HTML bir yayın adayı veya eski sürümün aynısı değildir. Geri çevirme yalnız görsel ölçümü doğrular.
- Çevrimdışı gerçek Arena Chromium Canvas; 740×360/800×360 × iki başlangıç takımı, orta koridor, karşılıklı iki gerçek M01; 92×4=368 sabit 40 ms eş adım. Oyun döngüsü yürüme, hedefleme ve hasarı hesapladı; botlar yalıtıldı, tam doğal maç değil. Hiçbir gerçek hasar, HP, pozisyon, sersemleme, durum, CD, isabet zamanı, savaş RNG'si veya portal farkı yok. Her çift üç gerçek karşılıklı vuruşta 3000→2931 HP. Özel yetenek kabulü kapsamında değil.
- Oyun tepkisi tepe: **0,0814**, eski değerli pozitif kontrol: **0,1588** (yaklaşık %49 az). Eşzamanlı karşı isabeti takip eden normal toparlanmada ilerleme **0 → 0,1176 → 0,2353**; gözle iki çözünürlük incelendi. Etki miktarı görsel rig katsayısıdır; vuruş hasarı yüzdesi veya fiziksel mesafe değildir.
- Ayrı 740×360 zamana yayılan vuruş senaryosu: 32., 57. ve 82. adımda M01 saldırı toparlanırken rakipten 23 hasar aldı; yeni kendi isabeti yok, stun/yetenek fazı 0, toparlanma 0,7059→0,8235 devam etti. Yeniden üretim için V320 komutuna `QUICK=1 STAGGER=1` ekle ve çıkışı `g04-stagger` seç.
- Tüm 59, boss, stun, WebGL, kalabalık doğal maç ve fiziksel Android açık. A01, G18 ve birleştirme dalı değişmedi.

Yeniden üretim: `python g04-control.py v320.html g04-legacy-control.html`; `CHROMIUM=/path/to/chromium python g04-verify.py v320.html g04-v320`; aynı komutu QA kontrol HTML'si ile `g04-legacy` için sırayla çalıştır; `python g04-compare.py g04-v320 g04-legacy`.

[Özel Drive görseli](https://drive.google.com/file/d/15_MvRzlWZc8c3uJ9nXMDausLRyvERh67/view?usp=drivesdk) SHA256 `f737d0a92e9f246a826fa1f98e621a627f49df86bbeed4015b94169d6303f0c0`.
