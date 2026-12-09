# Arena V317 · Hazır ekipman aktarımı, 3. grup

- Önceki aday ve geri dönüş: `859c43268fe90995de28b0c02cde81445db310f5` / `3b82a40dd224d7c625b50e0d4de0540aba0d3a0e23ceb785e6868d29d8ba7856`. Yama uygulanmazsa aynı aday kalır.
- M56 Mantar Davulcusu arşivden 15 tokmak örneğini, M57 Sedef Pervane arşivden 29 pervane açılış örneğini kullanır. FBX dosyaları motorda yüklenmez. Arşiv: `228d032538938460a4bc9d321f2f8081afe55c32`; kaynak kopyaları `source/` içinde. Kaynaktaki ekipman çizim yordamları ayrıldı; eski yetenek mekaniği veya eski savaş motoru aktarılmadı.
- İlk pervane adayı, büyük FBX yer değiştirmesi nedeniyle elden açıkça uzaklaşıyordu. O aday reddedildi. Son adayın açılış açısı/tempo eğrisi korundu, pervane tabanının yer değiştirmesi mevcut çizimin eline yakın olacak şekilde sınırlandırıldı.
- Katman yalnız canlı, görünür, serbest aktörde gerçek hazırlık veya uygulama fazında çalışır. Koridor değişmesi, boşta, sersemleme, ölüm, sürükleme önizlemesi ve esaret sırasında çizilmez. Tokmak/pervane ekipman hareketi; iki yeni gövde iskeleti değildir. Mevcut 2D görseller, yetenekler, denge ve eski VFX korunur. Saptırma bir geri mermi değildir.
- RED: önceki adayda iki ekipman yolu da çizilmedi. [Sonuç](SONUC.json): Chromium Canvas, 740×360/800×360, iki takım, test yerleşimleriyle 4 eşli oyun motoru karşılaşması × 100 adım. Hasar, can, konum, yetenek fazı, hızlandırma ve gerçek mermi saptırması eşleşti. [Önce/sonra kare dizisi](GORSEL.webp). Bu doğal çevrim içi maç, hız testi, fiziksel Android veya Play onayı değildir.
- Durum: 48 kartta önceki en az bir hareket + iki kartta yeni ekipman hareketi. M49–55 ve M58–59 arşiv kayıtları efekt niteliğinde; mevcut etkinlik tetikleyicileriyle ayrı toplu aktarım bekliyor. 59 tam gövde seti yok.

Tekrar: `python apply.py source ONCEKI_ADAY.html ADAY.html`. `CHROMIUM=... EXPECT_PROPS=0 python verify.py ONCEKI_ADAY.html before; CHROMIUM=... python verify.py ADAY.html after; python compare.py before/checks.json after/checks.json; python gallery.py before after GORSEL.webp`.

Exact aday HTML SHA256: `b5faaf9f094b4bb0be45694809df02f59f2e47e6642cc622bcf4eb93a6daa36a`.
