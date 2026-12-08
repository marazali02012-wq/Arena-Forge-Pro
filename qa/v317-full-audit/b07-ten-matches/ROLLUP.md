# B07 · İşleyici belleğinin hangi türü geri dönüyor?

- Exact V317, 800×360, Chromium üç Yankı oturumu ve normal menüye çıkış. Aynı süreç ve sayfa, ağ dışarıya kapalı, tarayıcı hata olayı yok.
- Savaş sonrası birinci→üçüncü menü: işleyici PSS_Shmem 119,05→138,80 MiB (+19,75), anonim PSS 361,73→363,55 MiB (+1,82). Global window/document/body dinleyicileri 94/74/0 değişmedi.
- Aynı süreçte 8 sn menü beklemesi ve ardından yapay bellek baskısı: işleyici RSS 602,01→466,01 MiB (−136,00). PSS'de paylaşılan bellek 135,74→6,21 MiB (−129,53), anonim 362,98→357,04 (−5,94), dosya eşlemesi 58,01→57,94. RSS toplamı ile PSS alt satırları farklı ölçümlerdir; birbirine eklenmez.
- Bu testte geri bırakılan PSS'nin büyük kısmı paylaşılan bellekti. Hangi tarayıcı/yüzey tahsisi olduğu henüz kanıtlanmadı; Android ve 10 oturum artışının tamamına genellenmez. Sıradaki inceleme: paylaşılan eşlemeleri isimlerine göre ve Canvas/WebGL çizim modu ile ayırmak.
- Uygulama kodu veya görseller değişmedi; fiziksel Realme ve FPS açık.
