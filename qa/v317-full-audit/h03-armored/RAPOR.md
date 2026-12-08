# V317 H03 · Ağır Zırhlı duruş adımı

740/800 gerçek oyun çiziminde, aynı kontrollü yürüyüş ve 160 ms çizim gecikmesinde Ağır Zırhlı'nın dururken yerdeki ayak kayması 4,37→0,00 px ve 5,98→0,01 px. İki ayak aynı anda havada kalmadı; duruşa kadarki ayak izi, can, konum ve olaylar birebir. [Kare dizisi](AYAK.webp), [ölçümler](SONUC.json).

Yama sadece Ağır Zırhlı rig'ini Taş Devi'nin sınanmış iki adımlı duruş geçişine alır. Yürüyüş, hamle, hasar, menzil, hız, model ve yetenek kodu aynı.

Ayrı gerçek iki yerel tarayıcıda normal kart sürükleme (test deste/enerji, SwiftShader) iki takımın da isabet ve özel hareketi görüldü. İlk 740 karma ölçümünde duruş ve özel saldırı aynı penceredeydi, ayak konumu rakamı daha kötü çıktı; bunu saklamadık ve kabul saymadık. Ek denetimde özel yeteneğin oyunda kökü değiştirmeden gövdeyi kaydıran mevcut görüntü ofseti ölçüldü. Bu bölüm normal duruş metriğine katılmadı. Canlı tam maç, fiziksel cihaz, diğer minyonlar ve özel hareketin tam görsel kabulü açık.

Girdi SHA256 `c1aae0729fa94604f22232ed16610e39cc8f4fcad929f8dce213a081f6ed2ded`; aday `bec808764cd6a2eb734a62771a59eb60156dd6935b283e0df1e4b0f37c7245f8`. Ters yama birebir; ana dal, canlı, Play ve AAB değişmedi.
