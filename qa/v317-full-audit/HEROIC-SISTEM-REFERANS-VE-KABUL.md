# Arena Forge Pro V317 — Heroic sistem denetimi ve sürekli kabul kuralı (10.12.2026)

Kullanıcı talimatı: Her gerçek sistem onarımından önce Heroic: Magic Duel referansını sistem bazında araştır; geçmiş ve yeni kaynakları, kayıt uyumluluğunu ve mevcut çalışan kuralları denetle. Eksik kuralları Arena Forge için açıkça tanımla. Kullanıcının kesin şartnamesi, 10 saniye eşleşme, mevcut rakip bulundu/bot geçişi, 59 minyon, 12 kart, 3 koridor, portal 39819, 2.5D ve mevcut ekonomi öncelikli. Reklam/mağaza kapalı. Başka oyunun sanat dosyası veya özel kodunu kopyalama; işlevsel referans ve özgün varlıklar.

## Kaynaklar ve sistem denetim sırası

Resmi Nordeus 24.02.2020 duyurusu: https://nordeus.com/press-releases/major-update-for-heroic-magic-duel/
Topluluk arşivi (tarihsel kaynak, resmi güncel şartname değil): https://heroic-magic-duel.fandom.com/wiki/Heroic_-_Magic_Duel_Wiki
Etkinlik: https://heroic-magic-duel.fandom.com/wiki/EVENTS
Kule: https://heroic-magic-duel.fandom.com/wiki/TOWER_OF_ASCENSION
Hikâye: https://heroic-magic-duel.fandom.com/wiki/CAMPAIGN
Boss: https://heroic-magic-duel.fandom.com/wiki/BOSS_RAID_EVENT
Ekipman: https://heroic-magic-duel.fandom.com/wiki/ARTIFACTS_AND_EQUIPMENT
Arena: https://heroic-magic-duel.fandom.com/wiki/BATTLE_ARENAS
Görevler: https://heroic-magic-duel.fandom.com/wiki/CHALLENGES
Başlangıç: https://heroic-magic-duel.fandom.com/wiki/STARTING_THE_GAME

| Sistem | Referans ilkesi | Arena Forge denetimi (tam kabul değil) |
|---|---|---|
| Savaş / deste | 12 minyon, iki kahraman büyüsü, otomatik enerji/kart, ayrı cooldown | Kart maliyeti, slot, enerji, sıra, hedef, isabet, yürüyüş; mevcut değerler korunur |
| Kolosus | Orijinal iki oyunculu, hasarla kontrol, taraf değiştirme, portal hedefi | Bizim 2+2 uyarlaması; aşağıdaki ayrı kararlar |
| Sancak | Bayrakları ele geçirip eve taşıma, süre sonunda sonuç | Mevcut puan hedefi 90; taşımayı, puanı ve tek sonucu doğrula; Heroic sayısını kopyalama |
| Son Kahraman | Eleme turları ve hasar bonusu | Gerçek tur/eleme, bonus, sıralama, yeniden giriş ve ödül; Arena Forge sayıları esas |
| Hikâye | PvE bölüm ilerlemesi, ekipman, haklar | Açılma, başarı/mağlubiyet, hak, tekrar, ödül ve kayıt |
| Doruk / sezon | Kademe, ilerleme, sezon ödülü | Kat ve sezon sistemini karıştırma; mevcut kurallar, sandık süreleri ve sıfırlama |
| Lonca Boss | Solo ve ekip katkısı ayrımı, ortak ilerleme | Yetkili katkı, tekrar koruması, kişisel/ortak ödül, lonca yetkisi |
| Ekipman/yadigâr | PvE/PvP etkilerinin ayrımı | Kaynakta mevcut bonus kapsamını ve iki kez uygulanmamasını test et |
| Kupa/sandık/görev | İlerleme ve ödül zinciri | 1v1 otorite, aynı maç tek ödül, doğru minyon parçası, kalıcılık |
| Sosyal/hesap | Arkadaş, lonca, sohbet, sonuç ayrıntısı | Yetki, engelleme, özel mesaj, Google giriş, misafir ve yükseltme |
| Minyon/boss/arena | Okunabilir silüet ve savaş animasyonu | Her varlık ayrı, gerçek oyun görüntüsü, hasar anı/zemin/silah/mezar; 59/59 ve 14 boss/10 arena mevcut kapsam |

Heroic'te Colossus Awakening iki oyunculudur ve portal hedefi esas; dört oyunculu sürüm kaynakta doğrulanmadı. Bu nedenle Heroic adına 2v2 veya Arena Forge'un sayıları ileri sürülmez. Gökyüzü ve Gizli/Karanlık modları için birebir Heroic karşılığı ayrıca araştırılmalı, bu tablo benzerlik uydurmaz.

## Kolosus: gerçek kaynak ve yeni 2+2 kabul kuralları

Güncel doğrulanmış HTML SHA256 7923f4fc81b403ca9c4ff3919cd4cce167cc4bad717ccbca5a1e766469909556. Exact kaynakta newColossusState, colossusStep, timeoutWithColossus ve endWithColossus incelendi. Mevcut yerel kontrol modu: HP 1000, merkez ağırlığı, +/-55 sahiplik ve merkeze dönüş, puan hedefi 100, düşüşte mevcut puan bonusu, süre sonunda puanla karar, uzatma yok, portal bitişi bastırılıyor. Solo PvE Kolosus ayrı. Bunlar önceki kullanıcı kurallarıyla uyumlu olduğu sürece korunur; Heroic'teki portal/no-time-limit kuralıyla değiştirilmez.

Eksik 2v2 kuralları (Arena Forge uyarlaması, tam motor henüz yok):
- 4 farklı doğrulanmış hesap, A=1/3 ve B=2/4; her hesap kendi 12 kartlık destesi, el, enerji ve büyü cooldown'ını kullanır. 12 kartı aşan veya yanlış biçimli deste gizlice kesilmez; reddedilir. Takım arkadaşı aynı hesap sayılmaz.
- Takım A ve B ayrı ortak kontrol puanı, tek ortak kristal/boss ve takım başına ortak portal; her minyon kendi oyuncu sahibini korur. Takım arkadaşına hasar yok; takım arkadaşına uygulanabilen destek yalnız mevcut yetenek kurallarına göre. Dört ayrı skor veya dört ayrı boss oluşturulmaz.
- Aynı mevcut Kolosus kontrol motoru bütün takım katkılarını tek simülasyonda toplamalı. Sonuç bir kez ve takım bazında kaydedilmeli; mevcut kupa/etkinlik ödül miktarı uydurulmaz. Beraberlik, bağlantı kopması ve pes etme için tamamlanmış motor/ürün kuralları yoksa ödül veya hükmen sonuç verilmez; ayrı test ve karar gerektirir.
- Hazırlık aşaması ile gerçek savaş ayrılır. Üretim varsayılanı kapalı; gerçek sunucu dört WebSocket hazırlık testi [48422446686](https://github.com/marazali02012-wq/arena-forge-online-server/actions/runs/48422446686) geçti. Son kesin deste doğrulaması ayrı CI bekliyor. Bu dört oyunculu gerçek maç değildir.
- Motor denetimi (exact HTML): eski startOnlineBattle Kolosus adaptörü `oldStart('arena',...)` çağırıyor; ancak alt fonksiyon Arena için `window.startGame('duel')` çağırdığı için tek başına arena/duel isim farkı bir hata değil. Gerçek engel, `onlineSeat=Number(seat)===2?2:1` ve tek rakip komutanı kullanan iki koltuklu adaptörün 3/4. koltukları ayrı sahipler olarak temsil edememesi. Dört koltuklu savaşı bu adaptöre doğrudan bağlama yok; gerçek 2+2 motor ve istemci kabulü açık. Yeni mod açık değil.

## Her görevde zorunlu kabul

1. Kaynak geçmişi, kesin kural, Heroic arşivindeki doğrulanabilir davranış ve farkı yaz. Eksik kuralı mevcut ekonomi/ilerlemeyi değiştirmeden tanımla.
2. Gerçek kök neden ve tersine çevrilebilir yama; RED / GREEN ve önceki tüm ilgili regresyonlar. Gerçek maç/cihaz yoksa o kapsam açık.
3. Görsel denetim: gerçek 740×360 ve 800×360 görüntü, savaş öncesi/temas/isabet/sonuç; minyonun yüz/el/ayak/silah oranı, zemin teması, kayma, katman, HP okunurluğu, taşma; gölge/efekt ve cihaz bütçesi. Kalabalık ve iki yön. Gerçek görüntü yoksa kabul verilmez; yapay maket kanıt değil.
4. Geçmiş profil, yeni hesap, tekrar istek ve yeniden açılış. Tek SHA ile adayları bağla; farklı SHA'ların kabulünü birleştirme.
5. Her gerçek değişikliği yalnız ilgili kurtarma dalına işle; ana dal/canlı/Play yayın yok. Sonuç, test, engel ve geri alma yolu açık.

Bugünkü gözle denetim: önceki birleşik maçın gerçek 740/800 sonuç görüntülerinde zafer/mağlubiyet başlıkları, kupa, ödül ve düğmeler okunur; bu yalnız sonuç arayüzü kabulüdür, minyon/boss anatomisi veya en yeni adayın bütün görselleri değil.
