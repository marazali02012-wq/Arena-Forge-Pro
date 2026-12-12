# M39 Büyü Mührü ikinci temas — exact-source QA

Unpruned birleşik HTML doğrulandı: SHA-256 `bb5644046840fb34c8e6b80e56da323f2a600efae54ccd616020b8229d93eef9`, 116.057.809 bayt. A10/A11/A12 özel kaynak zinciri bellekte doğrulandı; bu teslimde HTML, atlas veya özel bağlantı yok. Oyun değişikliği yok.

54 kontrollü vaka (2 takım × 3 koridor × 9 durum): 18 gerçek temas; 6 geç bağışıklık vakasında 0 can/kalkan kaybına rağmen ikinci `ability_burst` olayı kuyruğa alındı. İlk mühürden sonra gecikme .13 sn. Örnek hasar: normal 41 HP; tam emilim 0 HP ve yaklaşık 41,064 kalkan; kısmi emilim 31 HP + 10 kalkan. Ölüm, sahadan çıkarma, şerit/menzil terk ve erken bağışıklıkta ikinci olay yok. Kasetten alınan eski mühür ve patlama çizicilerine temizlik sarmalayıcısından 0 çizim çağrısı ulaştı. Ayrı FBX veya başka aktif katmanlar bu testte gözlenmedi; ekrandaki tüm efektlerin yokluğu kanıtlanmadı.

Test gerçek kaynak işlevlerini ve temizlik sarmalayıcısını exact HTML'den alır; dış oyun bağımlılıkları fikstürdür. X/y zamanlama, tam maç, gerçek Canvas kareleri, 740/800 karşılaştırması, online, Android ve yeni görsel kabul sonucu yok. Genel patlama çizicisini açmayın. Sonraki test aynı büyü kimliğinde gerçek can veya kalkan azalmasını taşımalı; sadece HP sonucuna bakmak tam emilimi yanlış sınıflandırır.

Yetkili exact kaynakla: `python m39_extract.py EXACT_HTML | node m39_receipt.cjs`. Koşu ayrıca bellekte kurulmuş exact adayla yapıldı. Sonuç SHA-256 `e83ed669f4fe058f189e691cb34a7bbeaeb78e4ffed69d278165f3a510226d81`. Geri alma: yalnız bu QA klasörünü kaldırmak yeterli; oyun dosyası değişmedi.
