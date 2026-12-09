# V317 güncel B07/Q08 adayını yeniden kurma

Bu zincir doğrulanmış 12507864… V317 oyun anlık görüntüsünden başlar; V316'dan tam üretim zinciri değildir. On bir adımın her birinde yama dosyasının, girdinin ve çıktının SHA256'sı zorunlu. Yanlış eski kaynak reddedilir, var olan APK/HTML üzerine yazılmaz.

Yerel yeniden kurma 11/11 geçti; son SHA256 c2e79fe3118f46d536a1376d5a6e9b08cd21422f1076ce49e9a7baadbd0e9f37 ve önceki oyun adayıyla cmp tam eşleşti. Bu bir APK ya da AAB derlemesi, emülatör, fiziksel cihaz veya yayın onayı değildir.

Kullanım: python3 qa/v317-full-audit/v317-rebuild-b07/rebuild.py <doğrulanmış-başlangıç.html> <yeni-çıktı.html>

## Sonuç rehberi sonrası 12. adım
`MANIFEST.11.json` önceki doğrulanmış c2e79fe3… zincirini arşivler. Güncel manifest sonuç rehberi adımını ekler; yerelde 12/12 adım ve gerçek çıktı byte eşleşmesiyle SHA256 db3b4826f1ea66847477193b6438aee09e2e119d9923faa8cfca38e5d632d5ce doğrulandı.

## Sonuçtan bağımsız sandık metni, 13. adım
MANIFEST.12.json db3b4826… zincirinin arşivi. Güncel 13/13 yerel adım çıkışı 1f422eaca8033a59f7fcd5c8632d0110d4acd091fde3580c7fb80e6aa5353dd2 ve adayla byte eşit.
