# Android ilk maç, sayaç sonucu ve portal HUD takibi

[Android CI 48268202185](https://github.com/marazali02012-wq/Arena-Forge-Pro/actions/runs/48268202185) 740×360 / 800×360, ikisi de başarılı. APK'da ölçülen HTML SHA256 `6040422faaa76e7685165395bc8201383a8a3651e03a3698aa7e02fa03a014cd`, kaynak 7da9c78bb72f484e076ac84675e2fa8842a80d31. Artifact 16266452529 ve 16266701208 için SHA256, ZIP CRC ve profil JSON karşılaştırması doğrulandı.

- 12 saniye gerçek dokunma olmadan 6 ölçüm: 03:00, 0 yerleştirme; kredi 250, TP 0, maç ve zafer 0. Öncesindeki Android RED [48254907797](https://github.com/marazali02012-wq/Arena-Forge-Pro/actions/runs/48254907797) hiç kart oynamadan maç bitiriyordu.
- Her iki ölçüde gerçek Android sürüklemesi ile eğitim 2/2 ve sayaç ilerledi. Doğal zafer; 250→300 kredi, 0→50 TP; bir maç ve bir zafer. Zorla kapatıp tekrar açınca profil kanıtı aynı.
- [Dört gerçek ekran](EGLITIM-SAYACI.webp): 740 beklerken/ilk kart sonrası, ardından 800 beklerken/ilk kart sonrası. İlk kart sonrası kare sayaç değişmeden hemen önce çekildi; ilerleme CI testi ayrıca kanıtlıyor.
- Bu karelerde yeni yan hata: bekleyen maçın portal HUD'ı 39.819/%100, ilk kartta 10.186/%26 görünüyor. Asıl can ilk karttan önce 10.186; eski HUD ancak simülasyon başladıktan sonra tazeleniyordu. Sonraki aday portal değeri hazır olur olmaz HUD'ı tazeliyor. Eski gerçek başlangıç işlevinin izole testi RED, aday normal enerji/enerji artırma yollarında 2/2. Yeni emülatör testi bekliyor.
- Gerçek telefon, çevrim içi, ana dal, AAB ve Play kapsam dışı. Portal değeri veya ödül kuralı değiştirilmedi.
