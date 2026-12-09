# V317 · Kupa Yolu sahnesinde ne kazanıldığı

- Minyon parçası: orijinal kartın yanında kristal parçası ve hangi minyona kaç parça eklendiği. Kredi: altın temalı sahne ve cüzdandaki gerçek fark. Tek tıklama birden fazla eski kupayı işlerse, başlık bunu belirtir; sonuç ekranında kredi toplamı ve en fazla iki minyon adı görünür, fazla minyonların gerçek parça adedi ayrıca yazılır. Bu yalnız görsel kayıt özetidir.
- Hesaplamaya ham tasarım sayısı değil, oyunun ödül işlemi öncesi ve sonrası gerçek kayıt farkı girer. Tek alım ve kalıcılık değişmedi. Minyon açma, kredi ve parça miktarı, ödül eşiği, cüzdan, ekonomi veya maç motoruna dokunulmadı. Canlıya/Play'e çıkılmadı.
- 740×360 Chromium: 25 kupa, +75 kredi ve Kehribar Şövalye +3 parça. 800×360 azaltılmış hareket: 250 kupa toplu alım, +325 kredi, Kehribar Şövalye +3 ve Gölge Avcı +3. Alınmış kart tekrar açılınca efekt olmadı; yeniden yüklemede ödül tek kaldı. [Önce/sonra](ONIZLEME.webp), [ölçüm](SONUC.json).
- Yeniden üretim: python apply.py ONCEKI.html ADAY.html; CHROMIUM=... EXPECT_STYLE=0 python verify.py ONCEKI.html base2; CHROMIUM=... python verify.py ADAY.html final; python collect.py base2 final. Geri dönüş için önceki HTML'ye yamayı uygulama. Test kurulumu kupa sayısını yerel profilde seçti; hiçbir gerçek hesap değişmedi.

Aday SHA256 920f72fba349517bcd3a05b316df27a75bfd439a63963397986788e96d02929c.
