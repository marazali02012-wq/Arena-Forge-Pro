# M19 Buz Muhafızı · Buz Siperi (Arena Forge Pro V310, izole test)
M18 taban SHA256 8a414af89bfd50d5858c6eabb8811acaa808a3683a79cab71ed2a2d1528846e4,
M19 kabul adayı 52c6a9af54fe575878a0781c71f0b09989e7ed936a87a8c156fb53bc169ff2f5.
SHA-korumalı dönüşümlerin tersine çevrilebildiği, bağımsız yeniden üretimin adayla bayt eşit olduğu doğrulandı.
Tam HTML, üretim paketi veya APK bu kayıt değildir.

- Özgün 2D sanat ve kılıç. 2847 kaynak RGBA kılıç pikseli birebir; 1999 önce örtülü gövde pikseli tamamlandı; maske dışı 0 değişiklik.
- [KayKit Character Animations](https://kaylousberg.com/game-assets/character-animations), CombatMelee.fbx SHA256 018ba1c4f2ad30e9d4b051f12c46eb3fa3da01c1d4cba3603f673dca3bf899ca. Blender'da 30 fps, Melee_1H_Attack_Slice_Diagonal f16 normal, Melee_2H_Attack_Stab f17 özel. Gerçek iki el/kalça/göğüs izleri sabit kameraya aktarılır; yalnız görsel, root-motion/tempo ve saldırı sürücüsü değiştirilmez.
- Üç kısa buz kristali, yalnız gerçek başarılı kök ve o hedefe bağlıdır. Hedefin ayağına göre derinlik sıralı yüzler, eski kök rengi/atlası, asıl mavi kubbe ve çatlama/kırılma kalır. M18'in koridor dalgasını tekrar etmez.
- Kök neden: Buz Siperi asıl hasar emen mavi kubbenin üstüne sheetfx 22 ile 1,5 saniyelik iç beyaz kubbe daha çiziyordu. Sadece yerel olayın aynı sahibinin asıl atlası çizilebilirken bu tekrar çizilmez. Atlas yoksa veya uzak olayda eski yedek yol korunur. Bir karede iki kubbe çizilmediği, yedek beyaz katmanın ancak yerel mavi atlas bulunmadığında devreye girebildiği denetlendi.
- Ön gövdeyi kapatan başlık yana taşındı; EMİLDİ ile -13 üst üste görünüyordu, birbirinden ayrıldı. İlk FBX adayında bıçak yukarı kalkarken yüzden geçiyordu; V2 bilek yönü kaldırmayı kaskın yanından geçirir. [Görsel karşılaştırma](gorsel.jpg).
- Örnek gerçek değerler: en hızlı önümdeki hedef UID3, 23×.55=12.65 (13 HP), .90 sn kök; yakına 1.20 sn yavaş, komşu koridora yok. Max HP 216 → 30 kalkan; zırh .16 sebebiyle 10 nominal darbede 8.4 tüketim, can 216. Kalkan ömrü 4 sn; sert hasar ve doğal çatlama ayrı. M18 tekrar testi: üç hedef, 12'şer, 12 prizma üstü yok.
- Alternatifler: asıl kubbeyi silmek çatlama geri bildirimini kaybettirirdi; ikinci kubbeyi soluklaştırmak çift görseli sürdürürdü; seçilen yöntem tek okunur mavi kubbe + atlas eksik olduğunda aynı eski yedek. [Riot VFX](https://www.riotgames.com/en/artedu/visual-effects) okunurluk referansı, dış oyundan varlık alınmadı.

Yerel deterministik Chromium savaşları ve iki normal yerleştirme/ölüm senaryosu; gerçek Android, canlı ağ, tam maç ve performans iddiası yok. Ana/aktif dal, Play, canlı ve APK/AAB değişmedi.

Kanvas atlas sayacı: tam kalite 8 eşli koşuda asıl mavi kubbe 784→784.
Beyaz katman çizimi 304→38, kalan 38 çizimin tümü yalnız mavi atlas
henüz hazır değilken kullanılan yedek; aynı karede iki kubbe yok. İki
takımın kaydedilen gerçek video koşusunda mavi 223→223, beyaz 76→1.
13.44 sn / 336 kare M19 önce/sonra MP4: normal tek-el ve Buz Siperi iki takım
(V2 çekimi), doğal çatlama ve [V3 erken kırılma](erken-kirilma.jpg).
Bağımsız bayt denetimi V2→V3 çizim farkının yalnız bitmiş/kırılmış
kalkanın yedek çizim koşulu olduğunu gösterdi. Tam decode ve göz denetimi yapıldı.
1285555 bayt, SHA256 bbef8264c30d13f6c4850f39e11b26cf9263c3eb59f75b2fd400725e77a0f173.
İki yerleştirme/ölüm koşusunda (138 eşli kare) 32 giriş ve 46 mezar atlas
çağrısı, oyun damgası ve koordinat aynı.

RED erken kırılma: V2'de 70 nominal hasar kalkanı kırınca ilk mavi atlas
biter bitmez bir kare değil, beyaz s22 birkaç kare yeniden geliyordu.
V3'te gerçek emilim bittiği/kırıldığı anda artık bu eski yedek çizilmez,
mavi kırılma animasyonu ise bitişe gider. Altı koşuda gerçek kalkan 30→0,
can 216→187, tek hasar ve kök aynı. Başlangıçta mavi atlas yüklenmeden,
henüz kalkan ayaktayken yalnız bir yedek kare görüldü; aktif kalkanı yanlış
gizlemek veya olmayan kalkanı tekrar göstermek yok.

[V3 savaş kapsamı](results-proof.json): 34 senaryo, 2444 eşli kare.
8 tam kalite/doğal son, 6 düşük kalite, 8 normal (16 isabet),
6 hazırlıkta sersemletme (0 özel isabet), 6 erken kırılma. Giriş/mezar
dahil 36 senaryo ve 2582 eşli kare. Test: Chromium, iki takım,
üç koridor, 740/800 × 360, deterministik izole maç. Sonraki M20 Alev Bekçisi.
