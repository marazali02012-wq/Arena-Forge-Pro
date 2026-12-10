# A14 İskelet Kalkanlı — güncel gerçek görsel kabul bölümü

Exact `3e2aed20a61e7880b29fc126fbcddd3564f0d23cc95be18b99d441dfc7fb749c`, [FBX’in gözlemli gerçek Canvas2D koşusu](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/239e52be5cad49750384a49619ed60dd06f4ab69); 740×360/800×360 × iki takım × üç koridor × 7 durum = 84 senaryo, 13.860 adım. Visual bu koşuyu ikinci kez çalıştırmadı; iki boyutta orta şerit, farklı takım yönündeki örnek kareler ve ham iz bağımsız incelendi. 

- Beklemede fiziki koyu kalkan elin önünde, kafatası görünür. Normal isabette düşman −45; iki çözünürlükte hasar açık, ancak sol el/kabza/kısa bıçak yakın dövüşte koyu gövde ve rakip zırhıyla karışıyor. Bu görsel okunurluk açığı; eklem kopması kanıtı değil.
- Gerçek savunma t15 cast, t19 öz koruma 220, t20 kontrollü emilim 220→219, HP 1.000 sabit. Camgöbeği dış çember ayırt ediliyor; emilimde iç altıgen ve ışık, fiziki kalkanın desenini ve miğfer kenarını kısmen örtüyor. Geniş ikinci glow ekleme; değer/çizgi ile gerçek metal yapıyı daha okunur tut.
- Erkenden WIND’de hedef ayrıldığında t15 koruma yok; WIND’de sersemleme/arkada/menzil ötesi örneklerde 0. t15 gerçek cast başladıktan sonra t16 ayrılınca t19 mevcut self ward geçerli; bu sahte görsel veya yanlış takım değil. Koruma başkasına verilmedi.
- Kaynak kemiği desen ile karıştırma: sağ ward/arm pivotu 0 px; sol el/silah pivotu farkı en çok .496 CSS px. Ayrı item quad 0; fiziksel kılıç mevcut gövde mesh atlasında, küçük sap/kaplama kenarı/avuç anatomisi otomatik geçmez. Evvelce ölçülen normal eski mezar ayrıdır; güncel matris yeni ölüm testi içermiyor.

**Stok temel normal+koşullu ward görseli çalışıyor; tam A14 çizim kabulü açık.** Artwork referansı kafatası ve koyu kalkan kimliği; sol bilek/sap değer ayrımını aç, temas anında metal kalkan desenini kısa emilim etkisi altında okunur bırak. Hasar/koruma/ekonomi/timing değişmez. Fiziksel Android, WebGL ve doğal maç bu kanıt değil.

[Özel gerçek kareler, iz ve yeniden üretim](https://drive.google.com/file/d/1N1MhnvQaPrcabmoYm8VvJZvVe4yTZijm/view), SHA256 `1f9812e18e1d61b7a8711b005cf86de4bc1e954c7e05aac9c70819a3c59ba2ae`.
