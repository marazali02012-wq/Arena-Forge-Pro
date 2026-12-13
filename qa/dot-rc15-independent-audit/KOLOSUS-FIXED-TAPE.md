# RC1.5 Kolosus 2v2: sabit hamleyle mekanik eşdeğerlik RED

2026-12-13, exact 327 referee SHA-256 `35ebb6a9a465aabe3f062fb00fbceb32c11d3098cb1a628bd27c5ec83798403b`. Chrome Headless Shell ve Duet d29cb9f5 VM, dört hakem koltuğu, bir aynı tohum (4321), eşit simülasyon saati. Chrome'un kabul ettiği **40 geçerli hamle** aynı sıra, saat ve koltukla VM'e sunuldu. Sabit tape SHA-256 `594ff4cc88cd5788a8c4494fa72dcc9eaba6defa5fa89bd670e68aa72a0514ff`. Oyun dosyası değişmedi. Dört insan, WebSocket ağ maçı veya gerçek ödül testi değil.

| İlk ölçülen fark | Adım | Chromium / VM |
|---|---:|---|
| RNG çağrısı | 55 | 15 / 11 |
| Birim X ve hedef UID | 95 | .561025 / .557025; hedef 7 / 13 |
| Boss HP | 101 | 35,2 / 42,4 |
| Portal HP | 357 | 39819 / 39171 |
| İlk aynı hamle reddi | 360 | Chrome kabul / VM ret, koltuk 4 |

Chrome 40/40, VM 30/40 kabul; koltuk dağılımı 10/11/10/9 ve 8/8/7/7. İkisi de 487. adımda A kararı verdi; birinci koltuk görünümünde son portal HP 29896 / 35561. İlk mekanik ayrışma bir hamle reddinden **önce**, dolayısıyla fark yalnız farklı kart seçimiyle açıklanamaz. RNG farkı en erken gözlenen sinyal, tek başına kesin kök neden değil. Aynı motorlu kurtarmayı ayrı koru; farklı motorlar arasında maç devri veya canlı geçiş onaylanmadı. Yerel test çıkış 0 (harness tamamlandı; eşdeğerlik RED). Test girdisi özel tutuldu, kanıt üretim değildir.
