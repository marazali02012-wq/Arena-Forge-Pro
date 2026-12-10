# V320 RAM: Yankı giriş/çıkış kapısı kısmi (INCOMPLETE)
Stok kaynak SHA256 `585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777`; G15 adayı kullanılmadı. Chromium headless 142.0.7444.59, çevrimdışı, 740×360. Aynı tarayıcı sayfasında gerçek misafir girişi, Yankı başlatma düğmesi, kart sürükleme ve ana üsse çıkış. Eğitim atlama ve aynı kartı hazırlama sadece test girdisi. Her savaş 10 sn civarı, erken çıkış; tam maç değildir. CDP JS heap/DOM, Linux süreç RSS ve oyun bitmap havuzu. RSS heap ile aynı şey değildir; FPS veya fiziksel WebView/C55 kabulü yok.

| Kontrol | JS heap (MiB) | DOM düğüm | JS dinleyici | Renderer RSS (KiB) |
| --- | ---: | ---: | ---: | ---: |
| Soğuk menü, GC sonrası | 62.26 | 8230 | 691 | 526076 |
| Savaş 1 orta | 67.85 | 8283 | 794 | 601140 |
| Savaş 1 sonu, çıkış öncesi | 71.60 | 8375 | 794 | 673476 |
| Menü 1 doğal | 69.65 | 11295 | 819 | 638024 |
| Menü 1, GC sonrası | 65.80 | 8577 | 795 | 594920 |
| Savaş 2 orta | 66.69 | 8497 | 807 | 616408 |
| Savaş 3 orta | 67.52 | 8783 | 815 | 623336 |
| Savaş 3 sonu, çıkış öncesi | 68.41 | 8501 | 815 | 625204 |

Sonraki satırların arada alınmış olabileceği bu tabloda tahmin edilmez. Çıkış sonrası zorunlu GC yalnız ilk menü dönüşü için elde; sıcak menü eğimi hesaplanamaz. Savaş içi dinleyici sayısı ikinci-üçüncü döngüde 807→815. Kaynak belirtilmeden/durağan menülerde tekrarlanmadan sızıntı sayılamaz. Gözlenen bitmap havuzunda 1.236.480 / 6.000.000 B, 1 hazır öğe, 0 bekleyen ve 0 çıkarma. Bu tek atlas yolu toplam GPU/decode belleği değildir. İlk maç karesi görsel kontrol edildi: gerçek Yankı HUD, üç koridor ve birimler görünür.

Bulut yürütücüsü test sırasında bağlantıyı kaybetti. Tekrar bağlanıldığında eski terminal geri alınamadı ve yerel QA klasörü yoktu. 800×360 tamamlanmadı; ham JSON, ekran karesi ve özel Drive yedeği doğrulanamadı. V317 eski emülatör kanıtı V320 sonucu olarak kullanılmadı. Üretim oyunu, mevcut sanat, G15, Android paket ve canlı ortam değişmedi.

**Sonraki geçiş:** V320 bölümlü kaynak/ZIP kaydından exact HTML’i yeniden üret; yalıtılmış tarayıcıda iki boyut sırayla, her birinde 5 döngü. Her döngüde zorunlu GC sonrası aynı ana üs koşulunda JS heap ve dinleyici ölç. Artış tekrarlanırsa uzun ömürlü window/document kayıtlarını, DOM modal yer değişimlerini ve temizlenmeyen işleyicileri kayıt/çıkış bazında ayır. Atlas sayaçlarını, süreç belleğini ve DOM öğelerini ayrı tut. Koşu biterken değil her tamamlanan boyuttan sonra kanıtı kalıcı yedekle. Aynı tarayıcı sürümünde ve fixture ile ölçülmüş referans kullan; gerçek cihaz ve ağır kalabalık WebGL ayrı kabul kapılarıdır.
