# H03 · Orman Okçusu grubunun ikinci oyuncuda çizimi

Normal 2/2 enerjiyle iki test oyuncusu da Orman Okçusu kartını orta koridora sürükledi; bir karttan iki okçu ve iki taraftan gerçek atışlar. 740×360 birinci oyuncu, 800×360 ikinci oyuncu, yerel WebSocket ve çalışma ortamının yazılım WebGL'i. Test destesi/ilk el düzenlendi; enerji, HP veya atış işleyicisine müdahale edilmedi. Bu tam maç veya fiziksel Android testi değil.

Kök neden: taraf ve ön/arka işareti iletiliyordu, fakat eşleşen görsel grup kimliği yoktu. Çizici ikinci oyuncuda arkadaki okçuyu ayırmıyordu. Yalnız bu kartın çizicisi için sınırlı sayısal grup bilgisi taşındı; oyun grup alanı, hasar, konum, menzil, enerji ve atış çözülmesi değişmedi. Alanı olmayan eski durumlarda mevcut çizim korunur.

Adayda ikinci oyuncuda sıfır olan arka offset gözlenen geçişte 22,44 px. Aynı arka ok iki ekranda: birinci oyuncu −22,30, ikinci +22,44 px (ayna). İkinci taraftaki ok çıkışı çizilen arka okçudan hesaplandı; yay kirişinin tam konumu ölçülmedi. Her iki koşuda 13 ana oyuncu hasar olayı çözüldü; farklı gerçek maç zamanları nedeniyle bu birebir hasar izi kıyası değildir. Bir ilk taban koşusu kartı sürükleyemedi; aynı testte yeniden koşulan taban geçti. [Savaş kareleri, aynı zaman değil](OKCULAR.webp) · [Ölçüm](SONUC.json).

Girdi `bec808764cd6a2eb734a62771a59eb60156dd6935b283e0df1e4b0f37c7245f8`, aday `2d6c9209c16df90cac5e84fc6b022ac8cc257455c7f77b04001efc7cb6fb3f72`. Ters yama girdiye birebir. Canlı, Play, ana dal ve AAB değişmedi.
