# V317 | Tarayıcı adayının birebir yeniden üretimi

- [C04 Android denemelerindeki](https://github.com/marazali02012-wq/Arena-Forge-Pro/actions/runs/48113385334) eski V309 içeriğini V317 sanma. Önceden yerelde doğrulanan gerçek 82.720.261 baytlık V317 tarayıcı adayını, eski yerel V316 AAB'den çıkarılmış HTML üzerinden 26.500 baytlık bir kaynak farkıyla yeniden ürettim.
- Kullanım: eski V316 AAB içindeki base/assets/www/index.html dosyasını çıkar; bash rebuild.sh ile yeni HTML yoluna üret. Kaynak, yama ve çıktı SHA256 ile kilitli; mevcut dosya değiştirilmez. Ters yama yerel V316 HTML'yi birebir geri verdi.
- 4/4 doğrulama: gerçek V316→V317 birebir eşleşme; yanlış kaynak reddi ve çıktı yok; mevcut çıktı korunuyor; sarkan hedef sembolik bağlantıya yazılmıyor. Ayrıca ters fark birebir V316. Test edilen HTML SHA256 12d636f784a7066e60343449644082c2339015c1b60e4d62a5ac3a33245656dc.
- Android sarmalayıcısının beklediği afp309BootReady işareti her iki HTML'de de mevcut. Bu statik kontrol V317 Android açılışının geçtiği anlamına gelmez. Tam Android/Play denetimi ve fiziksel cihaz açık.
- Bu yama eldeki tarayıcı adayını tekrar üretir; tüm V317 kabul edildi veya Android paketi hazır demek değildir. Gradle kaynak girdileri ve Play değişmedi; yeni AAB yok.
