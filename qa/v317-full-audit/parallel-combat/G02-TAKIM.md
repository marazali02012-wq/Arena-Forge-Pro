# G02 — Aynı karede iki normal vuruş: kapsamlı olmayan kontrol

Tarihsel 800×360 alt koridor, 2,040 sn, X=.5338400000000011, HP 88/89 vakasının seed'i, sahadaki kartlar ve kurulum komutları bulunamadı. Hata açık; bu çalışma eski HP=1 testini tekrarlamıyor veya farkın giderildiğini göstermiyor.

Exact V319/V320 sürümleri, Chromium Canvas, 740×360 ve 800×360; kontrollü çevrimdışı oyun motorunda orta koridorda iki stok 112 HP M01 karşılaşması, takım/uid eşlemesi değişimli. Düzeni savaş motoru ilerletti; hasar çağrısı doğrudan enjekte edilmedi. Dört senaryoda 120'şer sabit 40ms adım, 480 eş kayıt. 1,04/2,04/3,04/4,04 sn çift gerçek vuruş; her seferinde 23+23, kaynak/hedef HP sırasıyla 89/89, 66/66, 43/43, 20/20. Bu düzenlerde motorun işleme sırası müttefik→rakip kaldı; ters çözüm sırasının geçtiğini veya doğal kart dağıtımının test edildiğini iddia etmiyoruz. Portal ve RNG eş. Oyun kodu değişmedi.

Tekrar: `CHROMIUM=... python g02-team-verify.py v319.html g02-team-v319`, V320 için de aynı, ardından `python g02-team-compare.py g02-team-v319 g02-team-v320`. 
[Görülen gerçek savaş kareleri (özel Drive)](https://drive.google.com/file/d/1DfE6b0bh7vDTwwC80YCYG2M-ScUisxA2/view); SHA256 `ab32188416a074ba48c4040a881428e0f974ea99529b4a0e5d1f4cbce209a788` geri okundu ve saklandı.
