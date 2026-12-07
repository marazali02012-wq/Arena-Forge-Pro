# V311 · Özgün iskeletli dört minyonun yürüyüşü

- Taban: `d9eb904dc045bb055d82a87af983bc2fa8e698bc`. Aday SHA256: `7dbc46e624f2679d2625007485e4a3facb095cb3710f0915562257cdf1c6dae0`.
- Ağır Zırhlı, Kızıl Düellocu, Buz Şövalyesi ve Gölge Avcısı'nın yürürken tek parça kayan 2B gövde çizimi, mevcut diz/ayak noktalarına bağlandı. Saldırı, hasar, hedef, hız, menzil, model ve efekt dosyaları değişmedi. Uygulama yalnız bu dört kesin çizim kimliğine açıldı.
- Chromium 151, 740×360 düşük ayar: iki takım yönünde ve üç koridorda 24 kontrollü önce/sonra kıyası. Yürürken 618 çizim karesinin 618'inde ayrı alt bacaklar çizildi (önce 0). Hareket rotası, isabet ve kalan can aynı. Gerçek temas/sersemlikte alt bacak çizimi açılmadı. Kule, Arena ve Yankı'da birer tam motor maçı tamamlandı. [Oyundan yakın plan karşılaştırma](before-after.jpg).
- Mızrak Ustası ve Işık Okçusu bu testte özgün iskelet yerine mavi tarafta `stormcaller`, kırmızı tarafta `flameguard` çizimiyle geldi. Bu ortak çizimlere gelişigüzel yürüyüş ayarı uygulanmadı.
- Bu bir 2B görsel düzeltmedir; yeni FBX veya 3B model eklenmedi. Fiziksel Android, diğer minyonlar ve Play yayını bu yamada doğrulanmadı.

```sh
# Önce ../approach-footwork/README.md ile üst dalın gait.html dosyasını üret.
python3 apply.py gait.html candidate.html
export B=/path/to/chromium LOW=1 WIDTH=740
NO_CAP=1 node fixture.cjs gait.html roster-baseline
types=af37_agir_zirhli,af37_kizil_duellocu,af37_buz_sovalyesi,af37_golge_avcisi
TYPES="$types" node fixture.cjs gait.html roster-before
TYPES="$types" node fixture.cjs candidate.html roster-after
node ../combat-readability/test.cjs candidate.html roster-matches tower:51150:14 arena:51150:14 echo:51150:14
python3 verify.py heroic-roster-before/result.json heroic-roster-after/result.json heroic-roster-baseline/result.json roster-matches/51150
```

> Düzeltme: İki yedek çizim gözlemi kadroda bulunmayan test anahtarlarıyla oluştu; gerçek oyun kartları için sonuç değildir. [Doğru kart ve bağımsız doğrulama](../spear-arm-fallback/README.md).
