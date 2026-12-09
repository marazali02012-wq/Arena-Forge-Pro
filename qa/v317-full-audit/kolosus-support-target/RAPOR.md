# H10 · Takım şifası ortak Kolosus'a yazılmasın

İki ayrı yerel RED: B takımının Işık Şifacısı eski düşman takım etiketine bakarak ortak Kolosus'u yaralı dost saydı (140 → 200,48) ve asıl takım arkadaşı 61,60'da kaldı. Komutanın Yeşil Şifa büyüsü de aynı koridordaki dost listesine boss'u ekliyordu (140 → 216,8768). Bunlar boss'un kendi yeteneği değil.

Düzeltme, yalnız işaretli dört koltuk adayında ortak boss'u dost kart ve komutan destek listelerinden çıkarıyor. Işık Şifacısı doğru yaralıya yöneliyor (61,60 → 81,76); portaldan gelen Yeşil Şifa takım arkadaşını 87,2256'ya çıkarıyor. Boss 140, rakip 61,60'da kaldı. Menzil, koridor, şifa oranı, maliyet, hasar veya ödül yenilenmedi. İşaretlenmemiş solo Kolosus eski şifayı almaya devam etti; bu modun davranışı değiştirilmedi.

Testler gerçek Işık Şifacısı hazırlık/atış döngüsünü ve yerel komutan büyüsünün motor çözümünü çalıştırdı. Başlangıç canı ve simetrik konumlar kontrollü; büyü henüz dört oyuncu arayüzünden ayrı ayrı kullanılabilir diye kabul edilmemeli. Bu iki yol geçti; her pasif, kalkan ve diğer destek yeteneği için tam kapsam iddiası yok. Canlı servis, Play, gerçek cihaz, takım galibi/ödülü açık. Geri dönüş: bu QA katmanını kullanmadan kolosus-basic-parity adayına dön.

Ek çapraz test: iki tarafta kartın şifası +20,16. Yeşil Şifa'nın gözlenen +24,64 / +25,6256 / +29,46944 değerleri mevcut komutan ve tohum ayarlarıyla değişti; bu bir hasar/şifa eşitliği testi değil, doğru hedef testi. Her yeni denemede boss 140'ta kaldı. Görsel karşılaştırmada ışık ve yeşil alan boss yerine doğru dost minyonda görülüyor.
