# Kolosus 2v2 — ödül araştırması ve ertelenen geliştirmeler (13.12.2026)

Durum: ARAŞTIRMA / TASLAK. Kullanıcı benzer oyunlardaki beğenilen ödülleri araştırmayı, listelemeyi ve mevcut yayın engelleri bitmeden kapsamlı ödül geliştirmesine geçilmemesini istedi. Bu belge yeni ekonomi miktarı veya canlı dağıtım yetkisi değildir.

## Kanıtlar ve çıkarımlar
- Clash Royale, 8 Mayıs 2023: Casual Events modlarından sandık ve taç kaldırılmasının ilerlemeyi olumsuz etkilediği geri bildirimi üzerine geri getirme kararı. 18 Haziran 2023 duyurusu uygulamayı doğruluyor. https://supercell.com/en/games/clashroyale/blog/news/crowns-chests-2/ ve https://supercell.com/en/games/clashroyale/blog/release-notes/card-evolution-2/
- Clash Royale, 12 Kasım 2024 tarihli süreli 2v2 League: 30 galibiyet adımında altın/etkinlik jetonları, casual kayıplarda geri düşmeme, sonunda ifade; rekabetçi sıralamada rozetler. Tarihsel örnek, bugün aynı ekonomik sistemin devam ettiği iddia edilmez. https://supercell.com/en/games/clashroyale/blog/release-notes/2v2-league-is-here/
- Clash Royale, 31 Mart 2025: sezon mağazası ve sezon jetonları kaldırıldı; geliştirici ödülleri oyun geneline dağıtarak oyuncuların tercih ettikleri modlarda ilerlemesini istedi. Yeni ayrı para birimi/mağaza eklemek yerine mevcut ekonomiyi kullan. https://supercell.com/en/games/clashroyale/blog/release-notes/april-update/
- Brawl Stars Ranked 2025: ücretsiz ilerleme hattı, aşamalı ödüller, kozmetik ve efsanevi ödül örneği. https://supercell.com/brawlstars/en/blog/release-notes/release-notes-ranked-rework-lumi-finx-2/
- Heroic Magic Duel eski (2020–2021) topluluk Boss Raid rehberi: ekip katkısı şartı, aşama ödülleri, sıralama sandıkları; güncel resmi veri değil. https://heroic-magic-duel.fandom.com/wiki/BOSS_RAID_EVENT
- Reddit nitel geri bildirim örnekleri (temsili anket değildir): 2v2'de kupa kaybetme baskısı olmadan eğlenme ve ilerleme; sandık/taç kaldırılmasına itiraz; belirsiz/çok uzun rastgele ödül yoluna eleştiri. https://www.reddit.com/r/ClashRoyale/comments/123m189/the_death_of_2v2/ ; https://www.reddit.com/r/ClashRoyale/comments/1kka3f2/ ; https://www.reddit.com/r/ClashRoyale/comments/12414go/ ; https://www.reddit.com/r/Brawlstars/comments/1dqkyu9 ; https://www.reddit.com/r/Brawlstars/comments/1ndalre
- Çıkarım: garantili anlamlı ilerleme + kazanma avantajı + isteğe bağlı kozmetik hedef, sadece rastgele ödülden ve ödülsüz moddan daha uygun bir başlangıç tasarımıdır. Arena Forge oyuncu verisi henüz yoktur; kesin popülerlik oranı iddia edilmez.

## P0 sonrası, yayın öncesi önerilen minimum kapsam (onay ve test bekliyor)
Mevcut 2v2 sunucu makbuzu unranked ve ödülsüz; solo Kolosus ile karıştırılmamalı. Ödülsüz kalıcı tasarım önerilmiyor. Önce açık mevcut kritik hatalar; sonra minimum ödül güvenliği. Önerilen kalemler:
1. Kazanan uygun iki oyuncuya eşit kredi + TP + mevcut Titan ödülü.
2. Gerçek katkı sunan mağlup oyuncuya daha küçük kredi + TP; Titan yok.
3. Tamamlanmış geçerli beraberlikte düşük katılım ödülü; iptal/başlamamış/AFK/istismar maçlarında ödül yok. Meşru bağlantı kopması ve dönüşü haksız cezalandırma.
4. Ana kupa yolu değiştirilmez; ilk sürümde 2v2 ana kupa ödülü/kaybı yok.
5. Örnek denge başlangıcı (kesin değil): zafer 100 kredi +100 TP +1 Titan; mağlubiyet 40 kredi +35 TP; beraberlik 25 kredi +20 TP. Solo Kolosus testindeki 200 toplam kredinin 100'ü hesap seviye bonusuydu; onu her maçın temel ödülü olarak kullanma. Mevcut genel mod kuralları ve ekonomi simülasyonuyla karşılaştır; gerçek maç süresi ve saatlik kazanım üzerinden dengele. Yeni para birimi/mağaza/ödül sandığı altyapısı açma.
6. Sunucu yetkili sonuç ve gerçek katkı; (match_id,user_id) tekil ödül makbuzu; para/TP/Titan atomik; tekrar, kopma, işlem hatası, iki cihaz ve server restart testleri; istemci yalnız doğrulanmış ödülü gösterir. Gerçek staging ve dört oyunculu kabul. Önceden tamamlanmış maçlara geriye dönük ödeme yok, mevcut kayıtlar korunur.
7. Minimum paket güvenli biçimde yetişmezse ayrı kullanıcı kararıyla 2v2 modunu açıkça ödülsüz test olarak tutma veya yayın dışı bırakma değerlendirilir; ödülü varmış gibi göstermeme. Bu araştırma yayın yetkisi vermez.

## Daha sonra — P1/P2 (ertelendi)
- P1: 3/5/10 galibiyet kilometre taşları, mevcut minyon parçaları ve sandıklar (ekonomi doğrulanınca); kayıplarda hedef sıfırlanmasın.
- P1: Haftalık takım hedefi ve garanti ödül; tekrar eden ödüller için makul sınır, günlük temel ilerleme hakkı.
- P1: Takım katkısı: kontrol, hasar, savunma/destek; sadece en yüksek hasar yapanı ödüllendirme. İlk sürümde MVP ilave ekonomik avantajı yok.
- P2: Sezonluk rozet, ünvan, profil çerçevesi, ifade ve minyon kozmetiği; güç veren özel ücretli ayrıcalık yok.
- P2: Talep ve oyuncu sayısı yeterliyse ayrı 2v2 lig/sıralama; ana kupa sistemine dokunma.
- P2: İsteğe bağlı küçük sürpriz sandığı, garantili gelişim ödülünün yerine geçmez. Sezon dükkanı/yeni jeton şimdilik yok.

Sıra: mevcut P0 hesap/kayıt, ödül, online, tam maç ve fiziksel kabul işlerini sürdür; mevcut 2v2 ödül politikası kararı ve minimum uygulama/test yayın kapısında ayrı takip edilir. Geniş ödül yolu/görseller yayın sonrasına ertelenir. Bu turda oyun kodu, ekonomi, sunucu, AAB veya Play değişikliği yapılmadı.
