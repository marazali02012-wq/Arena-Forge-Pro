# v310 — orijinal v309 üzerinden yeniden başlangıç
02.12.2026. Kullanıcı talimatı: eski geliştirme yamaları bırakıldı, orijinal dosyaya geri dön ve listeye baştan başla.
Aktif dal: restart/v310-original-baseline. Temel commit 38839b185f7fa1531539d8d4e2471404b6736867. Orijinal ArenaForgePro_v309_NETLIFY.zip CRC temiz; index.html 68.759.392 bayt, SHA256 44660d8b0817349fa932c7ee7b77ffd0e8cecd41eedf1eafd1ab170b86817908, GitHub v309 başarılı derlemesindeki 15171558398 artifact APK HTML ile bayt bayt aynı. Bu dalda eski v310 onarımları yok; main/Play/canlı sunucu değişmedi. Önceki dallar arşiv olarak kalır. Sürüm 309, yeni 310 yükseltmesi son aşamada.
## Yeni sıra (tamamlanmadıkça ilerleme yok)
- [ ] 01: Orijinal APK/HTML tabanını gerçek giriş, ana üs, eğitim ve normal Arena savaşında ölç. Önce modern WebView, sonra mevcut desteklenen eski sürümler; sorunu yeniden üretmeden kodu değiştirme. Ana üs ve büyü/HUD tasarımını koru. Siyah ekran, şeffaflık, taşma, eksik kart/büyü veya sahte ekran kabul edilmez.
- [ ] 02: 59 minyonun gerçek saldırı/isabet/hasar, çarpışma, içinden geçme, hedefleme ve hareket/yetenek hataları. Her minyon tek tek.
- [ ] 03: Online iki cihaz, tek sonuç, kupa, ödül, sıralama; hile korumasını devre dışı bırakma.
- [ ] 04: Dokuz mevcut modda gerçek tam maç; Kolosus boss, Bayrak, Yankı ve diğer modlar.
- [ ] 05: Sandık, Pass/Kupa Yolu, minyon parçaları, etkinlik ödülleri, ödüllü reklam.
- [ ] 06: Mevcut sohbet/arkadaş sisteminin doğrulanması.
- [ ] 07: Performans ve bellek ölçümü, varlık yükleme, gereksiz çizim; düşük cihazda 30 FPS hedefi.
- [ ] 08: Ölüm sırasında yanlış iskelet ve görsel kimlik.
- [ ] 09: Heroic referanslı özgün 2.5D kalite, FBX hareketi, ışık, gölge, rol/boy ayrımı, etkiler ve ses; mevcut kart/büyü yerleşimi değişmez.
- [ ] 10: SDK uyumluluk, gerçek cihaz, genel regresyon, 310 version, APK/AAB en son.
## Görsel denetim şartı
Kullanıcının 1000046744.jpg (1536x691; SHA256 53dd4ac81d6fbaa33bb4a1adc0f52516243451b1eafd29709be4144866aa691b) hedef ana üs referansı: altın çerçeve, koyu paneller, kırmızı ARENA, sağ/sol tam görünürlük. 1000046743.jpg (691x1536; SHA256 3bd5f4d0fdb88f3dc1c3073096a8c5d32d6b84f9e252a416ec0991077311e4e0) reddedilmiş görsel örnek. Her ekranın gerçek PNG'si incelenir; piksel sayısı tek başına kabul değildir. Gerçek cihaz/modern tarayıcı ve eski WebView ayrı raporlanır. Kullanıcı puanı 2/10, hedef 6/10; ölçmeden başarı iddiası yok. X10, RED TEAM, KÖK NEDEN, FACT CHECK, TEST; bir iş bitmeden diğerine geçme.
## Başlangıç kanıtı
Orijinal ZIP ve APK birebir kaynak eşleşmesi yerel olarak yeniden doğrulandı. Chromium tam oyun açılışı ERR_BLOCKED_BY_ADMINISTRATOR ile engellendi; yerelde tam oyun görüntüsü alınmadı. Önce orijinal Android artifact'i test et, hiçbir onarım adayını otomatik uygulama. Bu belge ve yeni QA harici oyun kaynak dosyaları değişmedi. Heroic sanat/mekanik referansı https://nordeus.com/press-releases/heroic-magic-duel-launches-today/ ; https://engineering.nordeus.com/heroic-magic-duel-deep-rl/ ; https://dreamaze.artstation.com/projects/0XDJz5 . Telifli varlık ve kısıtlı simülasyon kodu kopyalanmaz.
