# A01 32 kare — ilk gerçek oyun kanıtı

Kesin yeni aday `c4e5166092458115ceda139239786023d073c0fefc1f26b1076b1a938a2d238e`. 20 Canvas2D kontrollü koşu: 740/800 × iki yön × orta koridor × 5 durum. Tam ekran arena canvas yakalandı; GUI/HUD veya doğal tam maç montajı değildir. 16 ms oyun adımı, videoda oynatma 30 fps; telefon FPS ölçümü değil.

800 dost ve 740 rakip gerçek aynı koşuda yürüyüş→saldırı t170→172, ilk normal hasar t179 −26. 800 dost ve 740 dost mor yele örneklerinde 32 ms içinde 7 device px (~4,7 CSS) üst kenar ve 8 device px (~5,3 CSS) üst %5 fark: yürüyüşten saldırıya baş/gövde atlaması ve daha canlı renk geçişi hâlâ okunuyor. Özel koşuda gerçek ilk şifa değil −16 hasar t129; sonraki yapay yüksek HP hedefe çekilme temasları ayrı. Eski mezar gerçek ölümden sonra çiziliyor. Bu ilk not eş build A/B değildir; exact prior `06fb3421…` ayrı turda hazırlanacaktır. 8 mantıksal kare logging alanı, 32 kaynak hücresi sayısı değildir.

[Özel gerçek oyun MP4](https://drive.google.com/file/d/1UU935mOtEo5_0PitX2St5JXmIdHilG2D/view), 599.294 bayt, SHA256 `ec86c93d52345ae541da286b84dcae5b43a72e947911300e0b75298b968482cd`, H264 11,1 sn, 800×360 arena + başlık, tam decode ve yalnız sahip geri okundu. Kaynak, efekt veya release değişmedi.
