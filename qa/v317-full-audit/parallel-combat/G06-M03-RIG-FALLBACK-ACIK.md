# G06 | M03 Donduran Ok, geçerli hedef/gönderici kimliğine rağmen görünen rig yoksa

**İzole kaynak testi RED, oyun/cihaz kabulü değil.** Exact 3e2aed20a61e7880b29fc126fbcddd3564f0d23cc95be18b99d441dfc7fb749c, gerçek çizim closure SHA256 68312bf014634437ff8c96f6836bd1eb268cb23da9dbac168fe8b56e957fe398. Önceki eski/yeni gönderici ve hazır rig 9/9 kabulünü tekrar etmez.

- Görünen M03, doğru takımdaki geçerli sender/target UID ve hazır rig → iki ilerleme adımı da gerçek yayın kemik başlangıcını kullanır.
- Gönderici bulunamazsa mevcut dünya oku fallback'i 2/2 çalışır. Aynı geçerli gönderici görünür ama rig yoksa işlev erken dönüyor: alıcı 0/2, yerel yetkili 0/2. Rig sonraki adımda hazırlanırsa ancak geç başlayan 1/2 çizim. Hiç çizilmemiş/gizli olabilecek gövdeyi görünür yapma amacı yok.
- Bu, mevcut koşulun kaynak düzeyinde boşluk bıraktığını ispatlar. Gerçek eski WebView, normal GPU, performans, canlı maç, ağ veya fiziksel cihazı çalıştırmadı. Kapsam yeni ok, mekanik, ağ mesajı veya dış istismar değil; var olan görselin yerel kararı.
- Sonraki kabul: gerçekten görünür eski renderer M03'ü doğal yasal özel atışta test et; kapalı/taşınan/minyon ölümü hâlâ çizilmesin veya mevcut beklenen kural korunsun; hazır yaydan tam açılım ve tek etkinlik unchanged. Gerekirse yalnız görünür legacy dalına mevcut güvenli dünya uçuşunu bir kere bağla; yarı yolda başlangıç atlatma ve çift ok olmazsa değerlendir. Şimdilik ürün yaması yok.
