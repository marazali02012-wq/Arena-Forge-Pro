# Exact P0 · Tam Yankı ve tek kişilik Kolosus

Aynı dokunulmamış aday `79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73`; ilk kaynak/Sefer kanıtı `cd99853a951fc7d4e4c9b7abe74c1df2a001ab69`. P0 M01, A11 ve diğer ayrı adaylar karıştırılmadı. Bu checkpoint'te oyun kodu değişmedi.

- **Yankı 800×360:** üç kez gerçek Devam, dört dalga doğal zaferi (120 motor saniyesi, 30 gerçek kart sürükleme). Portal canı üç geçişte korundu. +38 kredi, +2 Yankı Özü, kademe 1→2, kazanç iki açılışta korundu ve ekran okunuyor. Eski 740/800 geometri kanıtı ayrı; 740'ta tam maç yok.
- **Tek kişilik Kolosus 740×360:** normal mod ekranında gerçek Savaşa Gir. Boss ilk karede ve saldırı animasyonunda görünüyor. Doğal zafer (21 motor saniyesi, beş gerçek kart sürükleme), kademe 1→2, +200 kredi ve tek Titan Çekirdeği defterde, iki açılışta korundu. Kolosus sonuç PNG'si sayaç animasyonu sırasında; Titan'ın son ekranda görünmesi test edilmedi. 800 solo, dört koltuklu 2v2 ve canlı doğrulama yok.
- İki koşuda sıfır sayfa hatası. Yerel misafir hazırlığı yardımcı kartları seviye 20 yapar; zaman, hasar, can, sonuç veya ödeme enjeksiyonu yok. 9/9 değildir. Fiziksel Android ve Play yayını yok.

Yeniden üretim: `CHROME=/yerel/chromium python smoke/echo-full.py EXACT_79F029.html KANIT echo 800` ve `CHROME=/yerel/chromium python smoke/colossus.py EXACT_79F029.html KANIT colossus 740`. `checkpoint.py` kayıtların aşama aşama tutulmasını sağlar. HTML/varlık Git'e veya kanıt ZIP'ine eklenmedi.
