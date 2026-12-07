# Heroic referanslı savaş okunuşu, aşama 1

Kaynak: [Nordeus teknik açıklama ve resmî maç örneği](https://engineering.nordeus.com/heroic-magic-duel-deep-rl/). Resmî maç GIF'inden altı kare örneklendi: öndeki ve arkadaki birliklerin, temasın ve koridorların okunabilirliği referans. Ticari motor/animasyon/varlık aktarılmadı; bizim sayısal boşluğumuz Heroic'e ait bir ölçüm değildir.

| Sistem | Arena Forge kararı |
|---|---|
| Yürüme/durma | İlk üç 2B iskelet: Kılıçlı Asker, Cüce Savaşçı, Orman Okçusu. Mevcut bacak çözücüsü iki bacağı ayrı sürer; gövde ve çizimler korunur. Geri kalan minyonlar bu aşamada değiştirilmedi. |
| Yakın temas | Arena/Düello normal birlikleri ve bot yakın dövüşçüleri için mevcut iki menzil içinde kalacak yaklaşma sınırı; gereksiz gövde hamlesi kısaltıldı, çizimde bedenler ayrıldı. Can, hasar, menzil ve vuruş kuralları korunuyor. |
| Koridor/kalabalık | Üç koridor ve özel geçişler korunuyor. Çoklu temas, ön sıra, yan sıra ve ikili eşleşmeler ayrı kontrollü test bekliyor. |
| Menzilli ve alan etkisi | Mevcut menzil, atış ve hedefleme kodu değiştirilmedi. Sonraki iş gerçek kuyruk ve hedef değiştirme testleri. |
| Portal, enerji, kartlar, büyüler | Mevcut düzeni koru. Yakın/uzak ve kalabalık doğrulanmadan yeni denge/arayüz/motor yok. |

Önce/sonra aynı 18 eş: üç birlik × iki takım × üç koridor; her eşte normal motor 54 adım, aynı rakip. Her sürüm 60 isabet. Menziller birebir eşit, betik ve döngü hatası 0; okçu minimum temas mesafesi değişmedi. En kısa kılıçlı teması .06336 → .06501; cüce .063043 → .064025 (normalize saha mesafesi). [Gerçek kare](comparison.jpg) ve [ölçüm](results.json). Video 20 sanal kare/s, gerçek telefon FPS testi değil. V311 AAB, canlı oyun, ana dal korunur. Fiziksel Android, 2v2, kalabalık gruplar ve boss tam regresyonu henüz yok. Deneme oyunu SHA-256: `4bfdb27aaf2c4daf420a9ccfdca078368d1282ceea5f438ca4cbb463b3b588cd`.
