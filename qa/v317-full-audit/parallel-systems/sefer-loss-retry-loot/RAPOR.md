# Sefer gerçek yenilgi, tekrar, zafer ve kayıt zinciri

Exact ortak DEV commit `c1606d033e5624ee0edddbbf104e9f0611bce4a3`, HTML SHA256 `3431e70d77d682509dd8bb276f784a2d243b0be80d29bb82c6e909ff7d6e5b63`. 740×360 Chromium, localhost, misafir. Mod lobisi uygulamanın yönlendiricisi, Savaş/Tekrar Dene normal düğmeleri, gerçek kart sürükleme, iki yeni sayfa. Savaş ayarı değişmedi, legal açık seviye 20 kart fixture. Fiziksel Android/canlı ve 800 kapsam dışı; oyun kodu değişmedi.

1. Sefer 1 doğal savunmasız yenilgi 42 sn; birlik/büyü 0, oyuncu portalı doğal olarak 39.819 kaybetti. Kredi ve TP 0, Hikâye Sayfası/parça/ekipman yok, doğru aşama 1, tek mağlubiyet kaydı. Sonuçta ayrı bir sandık karesi göründü; rehber kaynakta başlangıç sandığı verebilir ama bu koşu sandık kimliğini izlemiyor, sandık kaynağına onay verilmedi.
2. Gerçek TEKRAR DENE same aşama 1; yeni kredi, Hikâye Sayfası, eşya veya ikinci kayıt yok.
3. Altı yasal sürüklemeyle Sefer 1 portal zaferi 27 sn. Sefer 2 açıldı, bir mağlubiyet ve bir zafer, kupa 0. Kredi 250→250→250→532: +100 temel zafer, +82 aşama, +100 hesap seviye 2 ödülü. Bir Hikâye Sayfası, +2 Ruul parçası, tek H1 `storybook:1` ekipman, kitap makbuzu bir. İki yeni sayfada aynı değerler; sayfa hatası yok.

## Testte yanlış ön kabul korunur
İlk araç exit=1: eski +40 beklentisi oyuncunun en az bir kart oynadığı farklı eski vaka içindi. `afIsAfkLoss` sıfır eylemli yenilgiyi açıkça 0 kredi/TP sayar; bu run’ın oyuncu eylemi sıfır. Benzer şekilde eski +182, bu temiz kayıttaki +100 hesap level 2’yi saymıyordu (`af326LevelReward(2)=50×2`). Doğal run tam olarak kaydedildi; test silinmedi, tekrar oynatılmadı. `verify-saved-run.py` aynı exact gerçek source anchorları ve ham 740 kaydını ayrı doğruladı (exit=0). Bu kayıt hiçbir oyun yamasını birleştirmez.

[Özel görsel ve ham kayıt ZIP](https://drive.google.com/file/d/1iEdBxhPlYzf67e1S7rISQdsoBMCojfsZ/view) · SHA256 `31d271c9153aae357b23c4d17be2adda9744bc69210f9286dd76dd4c31624f85` · CRC/Drive okuma kontrolü geçti.
