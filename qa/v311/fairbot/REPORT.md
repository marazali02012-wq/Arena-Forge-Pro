# Arena Forge: 1v1 bot ve dokuz mod başlık denetimi

[Nordeus'un Heroic: Magic Duel teknik açıklaması ve maç örneği](https://engineering.nordeus.com/heroic-magic-duel-deep-rl/) yalnız davranış referansı: üç koridor, eldeki kartlar, yasal yerleştirme, sınırlı kaynak ve görünür tehdide göre karar. Nordeus kodu veya varlığı taşınmadı; bu bir gerçek insan taklidi/ML motoru iddiası değil.

## Değişenler

- **Yerel Arena ve Bayrak:** Bot artık kullanıcının gizli deste listesinden kart seçmiyor. Kupa diliminden bağımsız 12 kart, 5 açılış kartı ve maç seviyesinden belirlenen kart seviyesi. Oyuncu destesi değiştirildiğinde aynı tohumla bot destesi aynı kaldı. Botun gözlemi rakip elini, kesin rakip enerjisini ve kapalı birimleri içermiyor. Kendi enerjisi, saha sınırı, kart beklemesi ve büyü hedefi normal oyun motoru tarafından doğrulanır; oyuncu gibi büyüler enerji değil bekleme süresi kullanır. Hatalı kart ve yetersiz enerji reddedildi.
- **Arena:** Yerel yedek rakip gerçek 1v1 kart motoru yolunda. Yakın tehdide savunma ve duruma göre bekleme; gerçek testte savunma, saldırı ve büyü komutları kaydedildi. Rakip açıkça BOT etiketi alıyor. Gerçek çevrim içi oyuncuya bot takılmıyor. Desteden değil güç diliminden eşleşir; herhangi bir kişinin stili/hesabı kopyalanmıyor.
- **Bayrak:** İlk adayın portal odaklı davranışı iki denemede botu 0 puanda bıraktı. Yeniden tasarlanan karar, sancak sahipliğini, ilerlemesini, çevresindeki birlikleri ve eksik hattı kullanıyor. İlk yasal hamle ölçülen örneklerde 0.69–0.82 oyun saniyesinde. Son aday iki Bayrak maçında 90 ve 38 puan aldı. Sonuçlar zorla yazılmadı.
- **Bosslar:** Kontrollü tetiklerde altı beklenen boss birer kez doğdu ve gerçek hedef canını düşürdü: Solo Taş Kolosus, Yankı dalga 4 Ayna Celladı, Kule kat 5, Hikâye bölüm 10, Gökyüzü ada 5 ve Karanlık Geçit. Arena, Bayrak ve Gizli Bölge'de boss olmaması tasarıma uygun. İkinci çağrı reddedildi; test edilen boss kodunda kusur görülmediği için değiştirilmedi. Bu, her boss kademesi veya canlı 2v2 raid testi değildir.

## Yerel tam maçlar

| Mod | Oyun saati | Sonuç | Bayrak oyuncu–bot |
| --- | ---: | --- | --- |
| Doruk Kulesi | 25.54 sn | Oyuncu kazandı | — |
| Hikâye | 25.31 sn | Oyuncu kazandı | — |
| Gökyüzü | 27.80 sn | Oyuncu kazandı | — |
| Solo Kolosus | 10.71 sn | Oyuncu kazandı | — |
| Yankı İstilası | 112.68 sn | Oyuncu kazandı | — |
| Karanlık Geçit | 40.10 sn | Oyuncu kazandı | — |
| Gizli Bölge | 29.32 sn | Oyuncu kazandı | — |
| Arena | 24.73 sn | Oyuncu kazandı | — |
| Bayrak | 62.78 sn | Rakip kazandı | 69–90 |
| Arena (düşük) | 22.14 sn | Rakip kazandı | — |
| Bayrak (düşük) | 48.45 sn | Oyuncu kazandı | 90–38 |

Yedi PvE yolunun yerel tam maçları önceki aday (SHA `26fe438d970daae14113b0c414ab20df5e1430c3c6a9295995e1679037d63158`) ile, son Arena/Bayrak tekrarları aday `5f11ee98d4519d43a46b8df90bee6265b993506f764ac3de39b0986e0d9ada23` ile. Son fark sadece ilgili botun açılış tepkisi ve Bayrak hedef skoru; son SHA ile dokuz boss/tetik kontrolü de tekrar koşuldu. 111 inline JS ayrıştırıldı. Her örnekte tek terminal, sayfa ve motor hatası yok. Test 800×360, ek Arena/Bayrak 740×360; gerçek Android, WSS, tam 2v2, cihaz FPS ve insana karşı güç doğrulaması değil. [Gerçek maç ve boss kareleri](proof.jpg). Play, canlı servis, AAB ve ana dal korunmuştur.
