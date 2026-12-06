# M37 El Arabalı Topçu · Ağır Top Atışı
Arena Forge Pro V310 deney dalı `experiment/v310-simple-fx-cleanup`. M36 tabanı `3dd0bb142fe036019281426b5f98658bdf4a0896` / HTML `58e2df4272270bcf278774e6d9c880dfa2ad295dddd5643f220c9e2e1317bd4c`. V3 HTML `7474d7a14db80c9194f91f65aa641f8357c30103d88cb5c38dc3fe74cabb7d10`.

## Neden ve çözüm
V297'de özel iniş olayının ayrı çizimi devre dışı; stok #10 güçlü namlu parlaması ve tek gerçek top mermisini taşıyor. V1'de ağır iniş fazla sönüktü; V2'deki ikinci uçuş parçası uzun menzilde ikinci mermi gibi göründüğü için reddedildi. V3'te orijinal güçlü #10 ve orijinal tek mermi aynen korunur; yalnız gerçek inişte koyu taş/kum hacmi eklenir. Birim ve araba değiştirilmedi. Boş bölgeye düşerse gerçek olay çizilir fakat fazladan kimseye hasar yok. Diğer kartların çizimleri ve ağ olayları değişmedi; canlı eş istemcisi test edilmedi.

## FBX ve 2D sınırı
M37, omuz/kol rig'i bulunan bir 3D model değil, 8 karelik düz WebP atlası. Diz/kol kanalları doğrudan oyuna yüklenmedi. [KayKit Character Animations 1.1 CC0](https://kaylousberg.com/game-assets/character-animations) `Rig_Large_General.fbx`, SHA256 `3bb5980c055107e01d3ab5f6bbd30f988a39ccf9d9f338e0949fd5c563802c14` içinde `Hit_A` f1–22, Blender 4.3.2, 30 FPS. Göğüs ve kalça farkından yerel geri tepme eğrisi çıkarıldı; üst şerit kaynağa göre bükülürken tekerlek/ayak bandı aynı atlas koordinatlarında kalır. Kök koordinatı atanmadı. M35'in Aiming/Reload paylaşılmadı. [Riot VFX](https://www.riotgames.com/en/artedu/visual-effects) okunabilir zamanlama referansı, harici görsel varlık kopyası yok.

## Test
- 740×360 ve 800×360 Chromium, iki takım, üç koridor. Yakın örnekte 39/28 HP, iniş .093 ve en çok 5 hedef; yan koridora hasar yok, hedef kaçarsa iniş aynı ve hasar sıfır. Bariyer/kalkan, bağışıklık, ölüm, stün, düşük grafik ve normal atış. Son iki çekimde daha uzun mesafe ve aynı seed. [Mekanik](MECHANICS.txt), [tam çizim](VISUAL_TEST.txt), [yakın kare](IMPACT.jpg).
- Aktif ana oyun, Play, canlı ve fiziksel Android/FPS değişmedi veya doğrulanmadı. Geri dönüş için zinciri M36 sonunda durdur. Sırada M38 Donuk Mızrakçı.
- **38 eşli vaka, 2.364 birebir motor adımı.** Normal/özel durum, hasar, seçilen gerçek hedef, süre ve ağ efekt olayları eşit. Tam video 130 kare, 6,50 sn H.264, SHA256 `eb774cac22289af6eb4ac596722b4fbc7576e7dc05c6c7757cc3cd9b2a5c98e5`; baştan sona decode ve iki takım yakın görsel sırası incelendi. Orijinal tek uçuş efekti kaynakta değişmez; yeni çizim yalnız doğrulanmış gerçek iniş olayına bağlı.
