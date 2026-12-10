# A11 Donuk Mızrakçı — stok hareket ve hasar referansı

Kesin V320 `585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777`; `afn_donuk_mizrakci`. 1024×512 sol yönlü, 4×2 / 256 px hücre; motor iki takım için çevirir. Gerçek Canvas2D çizimi, 16 ms kontrollü adım, 740×360/800×360 × iki taraf × üç koridor × dört durum = 48 koşu, toplam 4.224 tik. WebGL/fiziksel Android veya doğal tam maç değil.

- Yürüme: 8 gerçek kare görüldü; alfa-64 bileşik taban motor koridoruna göre -0,144…+0,577 CSS px, tekil taban sabitleme testi değildir. Turkuaz mızrak ucu iki yönde okunuyor, el-kabza temasını native oyun boyutunda kesin ayırmak zor.
- Normal: 12/12 t016 attack F3 gerçek -24. Kaynak F3 ileri mızrak uzatması; foto levhası üç tik örneklemesinden en yakın t015, isabet karesi motor izinden doğrulandı.
- Delen Buz Mızrağı: 12/12 t055 attack F5 ön hedef -23, t062 attack F6 arka hedef -11. Runtime özel, ayrı atlas yerine aynı attack sırasını kullanıyor; t054/t063 gerçek karelerde buz efektinin merkezdeki hedef gövdesini kısa süre örttüğü görülüyor. Dosyaya yeni efekt uygulanmadı.
- Hasar: 12/12 t012 gerçek -22, yalnız hurt F0 çiziliyor; mevcut F1–F5 belirgin çekilme olmasına rağmen gerçek darbe tepkisinde görülmüyor. Aynı konumda idle F0 ile hurt F0 karşılaştırmasında premultiplied RGBA (kanal farkı >0,15; birleşik alfa≥0,25) yalnız 516/7.894 piksel farklıdır; görünür güçlü çekilme yok. Yeni görsel kaynakta **F0’a silüeti bozmayan belirgin, kısa tepki** koy; F1–F5’e bırakmak yetmiyor. Hasar/saldırı alanını değiştirme.

[Özel Drive](https://drive.google.com/file/d/1KZyhiEsVBctVwYkDV7POfzIW7NNKg7j6/view), 372.112 bayt ve SHA256 `6fb347e6436bab8531d05ad0cbaeedb15edbf2b84e00acd22642df702f14c52b` geri okundu. Atlas/oyun kaynaklarına, recovery veya yayına dokunulmadı. Stok referansı, yeni görsel kabulü değildir.
