# A01 yürüyüş render denemesi / yer teması RED

Exact çizimli yedili `d14bde9285703c804d2bc13d0a172b98a91c107b157fafe464a28e0bcc26cee7` → izole kısa Canvas render denemesi `876fce3f8a32b1f666a07d6903bc03415659934f4a2d1e99f0a40605deb7252a`. Atlas baytlarına dokunmadan, yalnız A01 960×480 yürüyüş pozunun mevcut Canvas draw sırasında saturate/contrast/brightness kullanımı ve restore. 740/800 × iki takım, orta koridor, gerçek walk→normal vuruş ve ölüm örneği: 8 vaka, 920 mekanik/pose adımı eşit, 316 yalnız-walk filtre çağrısı ve her adımda restore, attack/idle/death ve mezar etkilenmedi. İki gerçek normal isabet aynı. Bu ölçüm doğal maç, performans veya görsel kabul değil.

Farkın kaynağı opak yürüyüş paletinin orta griye sıkışması: Y10/Y90 ~33/150, idle 19/175; orta doygunluk .261→idle .393. Filtre yalnız görünüşü biraz canlandırır, gerçek render 740 örneğinde görüldü. Filtresiz A01 dosyası korunur. Kısmi matematik kontrastta kesme/clipping riski ve legacy Android filtre desteği açık, filtre kalıcı patch değil.

Native seçim denemesi (SwiftShader istenmiş, politika/guard kaldırılmamış): actual 740 walk/normal ve ölüm sahnesi mode 2d, AF321.hasGL false, `software-webgl-canvas`, GL draw/frame 0/0. **Canvas geri dönüşü**, WebGL test PASS değil.

Pati kırmızı: aynı 240px hazır hücre içinde ön yer temasının 144 ms body translation sırasında 8,951/9,677 CSS px kayması sürer; filtre, yeni timing veya gövdeyi komple kilitleme bunu çözmez. Görsel gate RED ve çalışma dalı runtime/ana/Play değişmedi. Ayrı ChatGPT kaynak devrinde yerel pati pivot/örtüşme ve pose şartları var.
