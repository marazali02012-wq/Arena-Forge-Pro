# Arena Forge · 59 minyonun aynı yöntemle görsel denetimi

**Yeni FBX + eşleşen efekt turu:** M01’den tekrar başladı. Önceki 9/59 efekt denetimi ayrı. [M01 normal FBX](../m01-fbx-normal/REPORT.md) ve [Yan Yana çift 3D temas](../m01-fbx-special/REPORT.md) yerelde doğrulandı; yürüyüş/ayak kontrolü açık. Kullanıcı yönüyle M03’e geçildi; M02’nin önceki özel FBX kaydı ayrı. [M08 normal hançer ve Gölge Kesiği](../m08-fbx-shadow/REPORT.md) yerelde doğrulandı. [M09 normal/özel FBX ve 3D temas](../m09-fbx-hammer/REPORT.md) geçti; yeni FBX turunda sırada M10.

Bu bir kapsam ve sıra kaydıdır. **59/59 çalışma zamanı kimliği/efekt yolu eşlendi; görsel kabul 59/59 değildir.** M01–M09 yerel adayları doğrulandı; sıradaki M10 Kızıl Düellocu. Mezar taşı tüm 59 için ayrı doğrulandı. Diğer minyonların yeni normal/özel efektleri bu yeni turda henüz doğrulanmadı.

**Son kontrol: [M59 Zincir Kıran](../m59-fbx-chain-hook/REPORT.md).** M59 yerel kart denetimi tamamlandı; sırada 59 kartın kalan normal/yürüyüş/darbe kapsamının ve oyun genelindeki büyü, ortak durum, boss/mod, portal/çevre ve HUD efektlerinin ayrı denetimi. [Klip tekrar kontrolü](TEKRAR_KONTROLU.md). [Kaynak FBX envanteri](FBX_ENVANTERI.md) oyun kabulünden ayrıdır.

1. Önce eski normal ve özel eylemi gerçek oyun ekranında kaydet: hazırlık, yol, temas; destek için alan/koruma bitişi. Ortak giriş efekti iyi okunuyorsa koru.
2. Tek fark oynanıştan gelsin: ağır vuruş yer hizasında, mermi yönlü ve ince, alan saldırısı gerçek sınırda, destek görünümü hasar patlamasına benzemesin. Görsel özgün olmalı; her minyonun rolü ve mevcut yeteneğine bağlanır.
3. Adayı iki takımda küçük ekranda eskiyle karşılaştır; gerçek olay aynı anda ve aynı hedefte olsun. Yeni efekt okunmayı iyileştirmiyorsa eski kalır. Gerekirse özgün 3D geometriyi hafif atlas olarak kullan; aynı hareket/efekti toplu kopyalama.
4. Önceki oynanış, 59 mezar taşı ve güvenli geri dönüş korunur. Yerel oyun, online ve fiziksel Android ayrı statülerdir.

[Heroic savaş animasyonu](https://www.behance.net/gallery/82615421/Heroic-Magic-Duel-UI) ve [Riot VFX okunurluğu](https://www.riotgames.com/en/artedu/visual-effects) referans, varlık kaynağı değil. Sıra eski proje listesiyle, kart kimliği ve gerçekten yüklenen motor rolleri `audit.cjs` çıktısıyla çapraz eşlendi.

| Sıra | Minyon | Normal hareket türü | Özel yetenek | Görsel durum |
|---|---|---|---|---|
| M01 | Kılıçlı Asker | slash | Yan Yana | Vuruş/özel/giriş yerel; mezar |
| M02 | Ağır Zırhlı | bash | Çelik Siper | Vuruş/özel/kalkan yerel; giriş ortak, mezar |
| M03 | Orman Okçusu | bow | Donduran Ok | Normal ve özel gerçek KayKit FBX yay pozu; oklar gerçek yay elinden. Yerel; eski giriş ve mezar aynı |
| M04 | Sıçrayan Koçbaşı | bash | Koçbaşı İnişi | Normal kafa ve özel sıçrama ayrı gerçek dört ayaklı Bull FBX; eski 3D kaynaklı boynuz/taş, giriş ve mezar korunur |
| M05 | Alize Bıçaklı | stab | Rüzgâr Kesiği | Gerçek çift hançer Stab/Slice FBX, 2D çizim ve V2 bağımsız efektler korunur |
| M06 | Bulut Dalgıcı | stab | Bulut Dalışı | Gerçek Glub Headbutt ve Fast Flying; mevcut 2D bakır çizim, 12 kare Cloud V2 ve normal 3D kaynaklı hava izi aynı |
| M07 | Toprak Yarıcı | smash | Toprak Çıkışı | Gerçek KayKit pençe ve yerden çıkış FBX; 2D gövde, gerçek tünel gizliliği ve mevcut efektler aynı |
| M08 | Gölge Suikastçı | stab | Gölge Kesiği | Gerçek KayKit 1H Stab ve Jump Chop ayrı; 2D görünüm, doğuş gizliliği, öne iniş, X ve mevcut 3D kaynaklı temas/yol korunur |
| M09 | Cüce Savaşçı | smash | Kısa Çekiç | Gerçek ayrı 1H Diagonal ve 2H Chop FBX, normal 3D canlı hacim, özel köz atlası ve 2D minyon/giriş/mezar aynı |
| M10 | Kızıl Düellocu | slash | Düello İmzası | [İki gerçek FBX, 3B kılıç izi ve hedef işareti; yerel test](../m10-fbx-duel/REPORT.md) |
| M11 | Dövüş Ustası | slash | Asa Karşılığı | [Gerçek FBX, 3B asa etkileri ve temiz yazı](../m11-fbx-staff/REPORT.md) |
| M12 | Mızrak Ustası | thrust | İkinci Basış | [Sabit özgün mızrak, iki FBX kaynağı ve ayrı 3B temaslar; yerel test](../m12-fbx-spear/REPORT.md) |
| M13 | Elit Kadın Savaşçı | slash | Orak Geçidi | [Normal balta, üç hedefli Orak Geçidi, 3B iz; yerel test](../m13-fbx-axe/REPORT.md) |
| M14 | Samuray | slash | Karşı Kesik | [Normal çift tutuş, tek yakın Karşı Kesik ve 3B çelik parıltısı; yerel test](../m14-fbx-samurai/REPORT.md) |
| M15 | Ork Savaşçı | smash | Omuz Darbesi | [Özgün balta, FBX omuz hücumu ve 3B taş parçaları; yerel test](../m15-fbx-orc/REPORT.md) |
| M16 | İskelet Savaşçı | slash | Son Kemik | [Sol elde özgün kılıç, FBX ve gerçek son darbeye bağlı 3B kemik; yerel test](../m16-fbx-bone/REPORT.md) |
| M17 | İskelet Kalkanlı | bash | Kemik Duvarı | [İki FBX, özgün rijit kılıç ve kalkan, 3B açılış; yerel test](../m17-fbx-ward/REPORT.md) |
| M18 | Buz Şövalyesi | slash | Kar Hattı | [İki FBX, orijinal rijit kılıç, 3B kristaller ve önce/sonra](../m18-fbx-ice/REPORT.md) |
| M19 | Buz Muhafızı | slash | Buz Siperi | [İki ayrı FBX, 3B kök ve tek mavi kubbe; yerel test](../m19-fbx-frost-guard/REPORT.md) |
| M20 | Alev Bekçisi | punch | Köz Zırhı | [Ayrı FBX, bilek közleri, 3B zemin teması; yerel test](../m20-fbx-ember/REPORT.md) |
| M21 | Altın Muhafız | slash | Altın Nöbet | [İki FBX, bilekten hedefe 3B altın, ayrı kubbeler; yerel test](../m21-fbx-gold/REPORT.md) |
| M22 | Ayaz Kalkanlısı | slash | Ayaz Kabuğu | [Yerel FBX Sword_Block, hasarla kırılan 3B buz, 28 senaryo](../m22-fbx-ayaz/REPORT.md) |
| M23 | Kehribar Şövalye | slash | Kehribar Muhafaza | [Üç farklı FBX hareketi, 3B koruma ve 13 yerel senaryo](../m23-fbx-amber/REPORT.md) |
| M24 | Kutup Kırıcısı | smash | Kutup Çatlağı | [İki ayrı FBX ve yere bağlı 3B buz; 24 yerel senaryo](../m24-fbx-polar/REPORT.md) |
| M25 | Ocak Dövücüsü | smash | Ocak Kıvılcımı | [İki yumruk FBX’i, dört dosta bakır kıvılcımlar; 30 yerel senaryo](../m25-fbx-forge/REPORT.md) |
| M26 | Taş Devi | smash | Yer Sarsıntısı | [Yeti FBX uyarlaması ve 3B granit; 28 yerel senaryo](../m26-fbx-stone/REPORT.md) |
| M27 | Kristal Golem | smash | Kristal Kabuk | [İki kalkan FBX klibi, hasarla 3B kristal dağılımı, 32 yerel senaryo](../m27-fbx-crystal/REPORT.md) |
| M28 | Lav Golemi | smash | Lav Havuzu | [Yer tabakası, ayrı çağırma FBX’i, 34 yerel senaryo](../m28-fbx-lava/REPORT.md) |
| M29 | Kök Titanı | smash | Kök Kuşatması | [Kurt FBX, 3B ayak kökleri, 30 yerel senaryo](../m29-fbx-root/REPORT.md) |
| M30 | Ateş Elementali | punch | Alev Dalgası | [Güçlü Alev Dalgası V5, iki takımın üçlü videosu ve 34 yerel senaryo](../m30-fire-strength/REPORT.md) |
| M31 | Buz Elementali | punch | Kırılgan Buz | [FBX Raise, yavaşlama/köklenme ayrı, iki takımın önce/sonra kanıtı](../m31-fbx-ice/REPORT.md) |
| M32 | Keşifçi | bow | İz Oku | [FBX Bow Draw/Release, yalnız gerçek isabette işaret, iki takımın kanıtı](../m32-fbx-scout/REPORT.md) |
| M33 | Arbaletçi | bow | Çifte Nişan | [FBX 2H Shoot, iki ayrı temas ve gerçek itme, 42 eşli test](../m33-fbx-arbalet/REPORT.md) |
| M34 | Mühendis Nişancı | bullet | Zırh Delen Mermi | [FBX 1H Shoot, zırh/bağışıklık görsel ayrımı, 40 eşli test](../m34-fbx-pierce/REPORT.md) |
| M35 | Savaş Mühendisi | shell | Patlayıcı Mermi | [Aiming ve Reload FBX, gerçek iniş alanı, 38 eşli test](../m35-fbx-blast/REPORT.md) |
| M36 | Alev Silahçısı | cast | Köz Yelpazesi | [Sürekli atış FBX, gerçek yanma ile köz, 48 eşli test](../m36-fbx-ember/REPORT.md) |
| M37 | El Arabalı Topçu | shell | Ağır Top Atışı | [2D atlas üst gövdeye Hit_A FBX eğrisi, tek mermi, 38 eşli test](../m37-fbx-cart/REPORT.md) |
| M38 | Donuk Mızrakçı | thrust | Delen Buz Mızrağı | [2D atlas + Throw FBX eğrisi, ikinci isabet, 56 eşli test](../m38-fbx-frost-spear/REPORT.md) |
| M39 | Büyücü | cast | Büyü Mührü | [Spellcasting FBX, gerçek mühür ve gecikmeli darbe, 52 eşli test](../m39-fbx-magic-seal/REPORT.md) |
| M40 | Mavi Büyücü | cast | İkiz Kıvılcım | [Spellcasting Long FBX, iki ayrı kıvılcım ve 60 eşli test](../m40-fbx-twin-sparks/REPORT.md) |
| M41 | Ateş Büyücüsü | cast | Kor Çemberi | [UAL1 Enter/Shoot/Exit, gerçek sınır uyarısı, kuvvetli mevcut #4, yerel iki takım videosu](../m41-fbx-kor-cemberi/REPORT.md) |
| M42 | Gece Büyücüsü | cast | Kesilen Soluk | [Transform FBX, ayrı yavaşlama/kırılganlık; 52 eşli kontrol](../m42-fbx-night/REPORT.md) |
| M43 | Işık Şifacısı | cast | İlk Işık | [Cheering FBX, gerçek iyileştirme ve arındırma; 50 eşli kontrol](../m43-fbx-first-light/REPORT.md) |
| M44 | Nekromancı | cast | Ruh Payı | [Awaken Standing FBX, gerçek ruh çekimi/şifa/çağırma; 46 eşli kontrol](../m44-fbx-soul-share/REPORT.md) |
| M45 | Ruh Çağırıcı | cast | Ruh Askerleri | [Taunt FBX, gerçek 0/1/2 doğuş, 40 eşli kontrol](../m45-fbx-spirit-host/REPORT.md) |
| M46 | Zehirci | cast | Zehir Şişesi | [Use_Item FBX, tek şişe ve gerçek zehir; 50 eşli kontrol](../m46-fbx-poison-flask/REPORT.md) |
| M47 | Orman Ruhu | punch | Taze Filiz | [Farm_PlantSeed FBX, gerçek şifa ve yavaşlatma; 56 eşli kontrol](../m47-fbx-taze-filiz/REPORT.md) |
| M48 | Gölge Avcı | stab | Yaranın Peşinde | [Sword_Regular_C FBX, gerçek kesik ve can çalma; 48 eşli kontrol](../m48-fbx-shadow-hunt/REPORT.md) |
| M49 | Fırtına Bağlayıcı | cast | Zincir Yıldırım | [Spellcasting_Long FBX çekirdeği, gerçek zincir ve kök; 50 eşli kontrol](../m49-fbx-chain-confirmation/REPORT.md) |
| M50 | Buz Zurnacısı | cast | Ayaz Ezgisi | [FBX ayaz dalgası; gerçek tempo ve yavaşlatma, 44 eşli kontrol](../m50-fbx-ayaz-ezgisi/REPORT.md) |
| M51 | Kar Fenercisi | cast | Kar Feneri | [FBX fener ışığı, gerçek ana/yan şifa; 42 eşli kontrol](../m51-fbx-kar-feneri/REPORT.md) |
| M52 | Kapı Ustası | slash | Kapı Tamiri | [Lockpick FBX, gerçek portal onarımı ve kalkan; 48 eşli kontrol](../m52-fbx-gate-repair/REPORT.md) |
| M53 | Kırağı Dokuyucusu | cast | Kırağı Düğümü | [Fishing_Cast FBX, gerçek buz ipi ve kök; 46 eşli kontrol](../m53-fbx-frost-knot/REPORT.md) |
| M54 | Kırık Kuklacı | cast | Kırık İp | [Fishing_Tug FBX, gerçek gerilen ip; 52 eşli kontrol](../m54-fbx-broken-cord/REPORT.md) |
| M55 | Kırık Saat Efendisi | cast | Kırık Saat Alanı | [FBX saat çekirdeği, 3B kadran ve gerçek durum işaretleri; yerel denetim](../m55-fbx-clock-field/REPORT.md) |
| M56 | Mantar Davulcusu | punch | Spor Ritmi | [FBX tokmak, özgün 3B spor işareti, gerçek saldırı temposu; yerel](../m56-fbx-spore-drum/REPORT.md) |
| M57 | Sedef Pervane | slash | Sedef Saptırması | [FBX pervane açılışı ve yalnız gerçek saptırmada 3B sedef; yerel](../m57-fbx-pearl-fan/REPORT.md) |
| M58 | Gece Yırtıcısı | claw | Gölge Çenesi | [FBX çene, 3B gerçek çekiş/ısırık/tutma; yerel](../m58-fbx-shadow-jaw/REPORT.md) |
| M59 | Zincir Kıran | thrust | Zincir Kancası | [FBX gerçek kanca ve 3B metal zincir; yerel](../m59-fbx-chain-hook/REPORT.md) |


[**M03 gerçek yay FBX adayı**](../m03-fbx-bow/REPORT.md): normal ve özel salış yerel; eski efektler ve mekanik korunur. Sonraki M04.

[**M04 dört ayaklı FBX adayı**](../m04-fbx-ram/REPORT.md): normal kafa ve özel iniş ayrı; mekanik ve eski 3D kaynaklı efektler korunur. Sonraki M05.

[**M05 çift hançer FBX adayı**](../m05-fbx-daggers/REPORT.md): normal Stab ve özel Slice, aynı isabet/arkaya geçiş; 18 eşli yerel test. Sonraki M06.

[**M06 yüzgeçli FBX adayı**](../m06-fbx-dive/REPORT.md): normal basınç darbesi, özel uçuş ve iniş ayrı; havada gizlilik ve 28 hasar aynı. Sonraki M07.

[**M07 pençe/yerden çıkış FBX adayı**](../m07-fbx-earth/REPORT.md): normal ve özel ayrı; tünel gizliliği ve mevcut efektler aynı. Sonraki M08.

Video denetimi: [M01–M10 izleme ve hata durumu](../video-audit-m01-m10/TAKIP.md). M01 Yan Yana ve hasar yazısı gerçek çakışması izole testte 28→0.

[**M10 kılıç video düzeltmesi**](../m10-rigid-audit/REPORT.md): eski metal esnemesi özgün 2D kılıcı tek el kemiğine alarak kaldırıldı; savaş değerleri aynı. M11 denetlendi, M12 tabanı ayrıca ölçüldü.


M59 sonrası: [oyun geneli yeniden denetim ve gerçek büyü/ayak testleri](../shared-fx-pass/REPORT.md). Kart raporu kaydı, 59 kartın bütün hareketlerine otomatik kabul değildir.

### Oyun geneli: Zehir Hidrası asidi
- [Kule 35 ve Gökyüzü Adası 20: Zehir Hidrası](../boss-hydra-acid/REPORT.md). Gerçek isabetle kalan dozun ayak hizasındaki kendine ait hareketli 3B damlaları; M46 sisi, Lav Ejderhası ve lonca yolları kapsam dışı ve değiştirilmedi.
- [59 kart/25 büyü etki envanteri](../boss-hydra-acid/INVENTORY.json): sonraki açık aday Kül Çemberi gibi gerçek kalıcı alanın sınır ve bitiş okunurluğu; tüm alanların kabulü değil. M03–M59 normal yürüyüş/darbe tepkileri ayrı açık.

### Kül Çemberi: etkin gerçek zemin
- [Yerel aday ve görsel kanıt](../spell-ash-ring/REPORT.md): özgün 3B köz yatağı; ilk patlama, hasar ve süre aynı. Gece Kanadı Sv7 ayrı kaldı. Minyon hareket/FBX ve fiziksel Android ayrı açık.

### Alev Geri Tepmesi: darbe sonrası yanma
- [Yerel aday ve görsel kanıt](../spell-portal-rebound/REPORT.md): onaylı portal darbesi değişmedi. Yalnız gerçek büyü yanmasına bağlı özgün 3B kor; ortak yanma işareti diğer kaynaklarda korunur. Can Külleşmesi ayrı denetlendi.

### Can Külleşmesi: minyon silüetini koruyan sürme efekti
- [Yerel aday ve görsel kanıt](../spell-soul-ash/REPORT.md): ilk mor mühür aynı; süreli aşamada minyonun yanına yerleşen özgün 3B kül parçaları. Özgün can eşiği ve süre korundu. Kızıl Kuyruk meteorunun kalıcı durum okuması ayrı denetlendi.

### Kızıl Kuyruk: gerçek meteor yanması
- [Yerel aday ve görsel kanıt](../spell-meteor-cinders/REPORT.md): eski meteor inişi ve çarpması aynı; Sv4+ yerleşik gerçek yanma, etkilenen minyonun yanında özgün 3B meteor kırıntıları. Sabit alan veya yeni hasar yok. Sırada Kor Yemini'nin gerçek güçlendirme görseli.

### Kor Yemini: etkilenen dost birimi okumak
- [Yerel aday ve görsel kanıt](../spell-kor-yemini/REPORT.md): ilk ateş/çarpma aynı; gerçek güçlendirmede dost birimin ayak yanında özgün, hareketli 3B kor arması. Sv1/4/7 değerleri, diğer destekler ve orijinal karakterler korunur. Sırada Fırtına Tokmağı'nın gerçek hedefi ve sersemletme görseli.

### Fırtına Tokmağı: Sv7 yan isabeti
- [Yerel aday ve görsel kanıt](../spell-storm-hammer-splash/REPORT.md): mevcut ana çekiç/sersemleme orijinal kalır; yalnız gerçek yan hasar konumunda kısa özgün 3B elektrik kıvılcımı. Sonraki ayrı büyü Rüzgâr Siperi.
