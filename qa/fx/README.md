# 3.60.326 TEST · C55 üstüne efekt kontrolü

Özel C55 HTML dosyasından ayrı aday oluşturun. Kaynak ve kareler depo dışında kalır.

```sh
python3 qa/fx/patch.py "$C55" "$FX"
node qa/fx/edge.cjs "$FX"
node qa/fx/audit.cjs "$FX" "$OUT"
GL=1 node qa/fx/audit.cjs "$FX" "$OUT_GL"
```

Node, Playwright ve /usr/bin/chromium kullanılır. Test kodu sadece yerel HTTP yanıtına eklenir. 740×360 ve 800×360 ekranlarından alınan koridor kesitleri karşılaştırma için küçültülür. Büyü kareleri geniş alanı gösterdiği için yatay ölçü sıkıştırılmıştır. Koordinat testi doğrudan oyun fonksiyonlarıyla yapılır.

- 0 grubu 25 büyü. Orta koridorda geçersiz dış dokunma, ardından hedef işleyicisi, isabet öncesi ve sonrası, komşu koridor canı, iki yönlü eşzamanlı kullanım, olay ve efekt kuyruğu. Seviye 1, sabit diziliş. Portal büyülerinde hedef menzil dışında kalabilir.
- 1 grubu 59 minyon. Normal saldırı, özel yetenek koşulu ve ölüm efekti çağrısı. İskeletin yeteneği ölümde çalışır. 2 grubu sekiz boss saldırı türü. m grubu dokuz modda ortak örnek olarak mage. Bu koşullar tam maç veya fiziksel dokunma testi değildir.
- GL seçeneği SwiftShader ile büyüleri ve dört menzilli örneği sınar. Efekt çizim koduna yeni atlas, doku, hazırlık işi veya parçacık eklenmedi.
- Gölge Dikilitaşı için motorun iki taraflı .14 ve .86 sınırlarını önizlemeye yansıtır. C55 üzerinde 9 uyuşmazlık, adayda 54 karşılaştırmada sıfır. Geri dönüş için özgün C55 dosyasını kullanın.

## Teslim ve sınırlar

Her iki boyutta 59 minyon, 25 büyü, 8 boss türü için dörder kare, ayrıca 9 modda birer ortak örnek. 92 grubun 91'inde değişiklik yok. Bu sayı tekil atlas veya parçacık adedi değildir. İlk taramada iki top mermisi 330 ms anında uçuşta kaldı. Ek SwiftShader koşusunda her iki top, ok ve enerji atışı için t1 öncesi ve isabet kontrolü geçti. 50 tekil büyü örneğinde komşu düşmanın canı sabit kaldı ve ikili kullanımdan sonra izlenen kuyruklar boşaldı. Tüm hareketli hedef, seviye ve donanım birleşimleri denenmedi. C55 Android 15 fiziksel testi açık.

- HTML SHA-256 82e85fcf13d062348a1e086efeeb42b6a3c6354ff966fe17bf5cd083aafd0c71
- APK SHA-256 91d59cf132f645d9bb139cc4898a6046f91485b148f919713499db96b7566516
- Sertifika b80dbcce5beeade66b3c78e099efa7450d4fe4d2d02df298bd376344314f5369
- Özel Drive kurtarma paketi 1_XbZySMIqc_oiMz4ghgDRNnbW2ZaTNVU, SHA-256 7a402723b2d07790dcde3dad0b6073db2b2b03af2ba0b49fc73b97835994cca0. Önceki 326 test APK ile birebir oluşturma ve cmp geçti. Tam APK yüklemesi Drive kotasına takıldı.
- Kare arşivi SHA-256 5bca516c2af2cc36d563d0a8b7f279f7605760e37e474c7f791c65c117e89f8a
