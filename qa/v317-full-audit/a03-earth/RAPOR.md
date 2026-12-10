# A03 Toprak Yarıcı · Faz 28

Faz 27 üzerine yalnız A03 çizimi ve efekt bağları. Mevcut karakter ve atlas baytları korundu. Duruş mevcut sekiz kareyi ileri/geri oynatır. Hasar tepkisi mevcut sekiz kareyi 160 ms boyunca seçer. Yürüyüş ve hasar atlasları için birer kaynak pikseli taban kaydı düzeltildi. M07 normal saldırı yönlendirmesi ve F9 isabet karesi aynı. Erişilebilir ayrı kullanıcı çizim paketi doğrulanamadı; uygulama var olan A03 kaynaklarını kullanır.

- Giriş: mevcut M07 hazırlık pozu kazma hareketinde korunur ve zeminin altına inerken kırpılır. İlerleme: tek toprak izi gerçek `u.x` ve koridoru izler. Gövde/ekipman ve gölge mevcut gömülme kapısından geçmez. Eski genel iz aynı anda çizilmez. Çıkış: M07 F30–39, yalnız başarılı varışta. Mevcut gerçek hasar ve taş/toprak etkisi korunur. İptalde bağın geçerliliği aynı karede sona erer. Uzak istemci, eski ağ olayının yörüngesini kullanabilir; canlı PvP test edilmedi.
- 740×360 ve 800×360, iki takım, üç koridor, beş senaryo. 60 eşli kontrollü Canvas karşılaşması, 3.120 eş mekanik adım. 12 başarılı tünelde 192 gömülü adımda her kare tek efekt ve sıfır gövde, çıkışta 24 hasar. Hazırlıkta ve yol ortasında ayrı iptal, hasar veya çıkış yok. 24 normal isabet F9. On iki hasar/ölüm koşusunda mevcut A03 mezarı eş. Gölgeyi atlayan mevcut koşul korundu.
- 800×360 Gizli Bölge doğal motor koşusu 46 sn, tek zafer, 12 gerçek kart konuşlandırması, sıfır JavaScript hatası. Bu maçta A03 konuşlandırması doğrulanmadı; A03'ün ayrıntılı kapsamı kontrollü karşılaşmalardır. Fiziksel Android/WebGL ve özgün yeni çizim kabulü açık.
- [Ortak kurucu](../shared-playable/build_shared.py) tam üretimde ve `--phase27` geri dönüşünde bayt eşitliği geçti. Faz 28 HTML SHA-256 `c6d1b0db05a27bb5708ed4a031a57b2329aa3764f269d197eafea76148106e2c`. [Özel oyun ZIP'i](https://drive.google.com/file/d/1D7FV30zMPuEFTc9gP0ZRIeLbVdyos0w1/view) SHA-256 `4dde5468dce47446245fe24bb6eb1b31540efd07fe68b335d7957400b4fcd825`.

## Kullanıcı referanslı yeni çizim adayı

İki madenci köstebeği referansından 12 yeni poz üretildi. Dört duruş, dört darbe ve dört kazma/çıkış pozu. Saydamlaştırılmış çizimler `build_art.py FAZ28.html REFERANS_SAYFASI.png ADAY.html` ile bağlanır. Mevcut yürüme, normal saldırı, yer altı ve ölüm rotaları korunur. Aday SHA-256 `4cbf61adb2c38f9aa65e4bdd1afcd821312ef38bfc833c41e91114ea610febd2`.

740×360 ve 800×360, iki takım, üç koridor, 60 eşli gerçek motor senaryosu ve 3.120 eş mekanik adım. Yeni hasar kareleri, iptal, görünmez tünel, çıkış ve mezar kontrol edildi. Yeni duruştan eski M07 normal saldırıya geçerken kazma ve ekipman silüetindeki görsel süreksizlik devam ediyor. Ayrı çizim adayı, ortak Faz 28 işaretçisi bu aşamada korunur.
