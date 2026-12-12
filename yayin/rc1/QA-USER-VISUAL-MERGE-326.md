# 3.60.326 — kullanıcıya gönderilen birleşik yeni görsel test adayı

Taban 4ec104aea13cd1e57f8cf4c000ba8c603ec1ba2229614176c1503f07f3cea7cf (RC1.4b + restore guard). A01 32 karelik yürüyüş atlası, pawFrame + bridge işaretleri tabanda birebir mevcut; önceki eksik olduğu değerlendirmesi düzeltilmiştir. A02 ve A13–A15 çizicileri mevcut. A04–A12 önceki pakette yeni çizicileri yoktu.

Özel kaynak klasörü https://drive.google.com/drive/folders/1m-vvBvkZPFSxZH4XFWZpAL0pZMWwlqKi . A04 GitHub Actions artifact 16578903437. Her ZIP CRC doğrulandı; A05 V7 renderer SHA'sı ve A06–A12 atlas SHA'ları kendi orijinal tarif/manifestlerine göre doğrulandı. Orijinal tariflerdeki kaynak kapısı, yalnız bu yeniden bağlama için aşağıdaki kesin yeni girdi piniyle açıkça değiştirildi. Benzersiz çapalar ve birebir ters dönüş kapıları korunmuştur; A04 7 çapa, A05–A12 orijinal tariflerinin bütün çapaları tekil.

| Aşama | Girdi (önceki satır çıktısı) ve çıktı SHA256 | Arşiv SHA256 |
|---|---|---|
| A04 | d7f6b56f1c97f9aa904a7af7327f743d2d54c1ca8bfd26f6d4d48695de234a78 | 175c97cc6a9459224c6f134d47ead62f14b4e9cdbe30c8f1b026774eed0bbed0 |
| A05 V7 | 84bbc3689a5d165b47d8bf344c0d2689de0624a7ab3b5f394fdd80f26ce3bc14 | e6c0024539fd2a170685fde583d6a84abd8a7983ade7baac44dac1a8ffdf8989 |
| A06 | 4dec61ea195558a07a242f65bad6282b72b9e2ba3734587962af21ba79ce233b | 605dcf78a5d56917f98ff8c11a0e7c326c39e7643eae512220bd58a7219aef77 |
| A07 | dcf6ab4a8b918c0e7cf6358ad48bf2a02d63470459352d007a85be2a343dc9ca | cd613e277d6d124ab2323dd776dc507cc4f3e94d691680f15ffe62151b3143db |
| A08 | f7ff8fda344e3635ef0dcb9cf6453a1016356ec813993173a3b074f02b59f620 | d4887879d2afaac75f2e57d529b9ccccc34e88b4b79cc9eda2da4e739a1c54ac |
| A09 | 6e85bc1cd635a087564fa60e82b2298254927dcbe355150faa63d03cc9f00cdc | 04390a4abd7db244784f85a6e8cbcfe910538cce69842ed0acc80d7016ec051a |
| A10 | 00304b32dcc8f6d2a53e20ad23e7e1d5298b44a32e53bbb5dbb221631b46917e | 86c2a594520a72763ab1bd84d1ad66406f340481b96033c4ddcf54631d79cad7 |
| A11 | a3ebde47b56c3e26fd97cabf0a0d2529a0be43565725911e93a5cb963446e9f7 | b949e4af6d5ebb88fddae62874cceddbc315726618823673daf3dad523e95cb3 |
| A12 | bb1862d0c1f67004a91156e0db1a3042960188eb3552a102ae5b70c7293a8a5d | e93b38e6e508e886a88357ec4db6b5349ecc952ab1a6ff9f71dc689bfb6a8ad1 |

HTML 121074740 B. Kullanıcıya tek ZIP Arena_Forge_Pro_326_YENI_MINYON_TEST.zip, 88704058 B, SHA256 008ea691c43a41be20cd798e0bca5682a8d4ec238c25384c6f77ef84d11bfefe; CRC ve iç index.html SHA doğrulandı. 113 executable inline script Node vm.Script PASS. Chromium offline about:blank document.write akışı; test-only fixture storage, 740x360, misafir, gerçek Arena motoru başlatıldı, dokuz yeni birim kontrollü yerleştirildi, 17 atlas kaynağının uzunluk + son 64 karakter eşleşmesi ile gerçek Canvas drawImage hook: A04,A05,A06,A07,A08,A09,A10,A11,A12 her biri 1; _vis 9/9; oyun sahnesi frame-ready true; JS ve tick hatası 0. Hikâye açılış overlay'i ekran görüntüsünü kapattığından tam görsel kabul ve doğal maç değil. Dosya ve localhost Chromium ERR_BLOCKED_BY_ADMINISTRATOR. Kullanıcı telefonundaki karanlık ekran ve FPS sorunları çözülmüş sayılmaz. Artan atlas boyutu düşük cihaz için RAM riski; eski fallback, ölüm, P2 ve hesap korumaları silinmedi; kayıpsız atlas küçültme ayrı denetim gerektirir.

Sadece yerel test HTML. Canonical release builder ve sunucu pinleri bu yeni aday için güncellenmedi, gerçek AAB yok, tüm dalların kabulü yok. Claude 00dc4c6c raporu kod değiştirmedi; Astra 1005176 zaten tabanda. RED yayın kararı korunur.