# V317 B07 · WebGL karakter dokularının menüdeki ömrü

Exact 7f5df725… . İlk 800 Chromium koşusunda oyun software WebGL'i algılayıp tasarlandığı gibi 2D Canvas'a döndü. WebGL çağrısı yoktu; bu koşu WebGL kanıtı olarak RED. Oyunun kuralları, WebGL tercihi ve kaynak dalı değişmedi.

İkinci 740 koşusunda yalnız test belgesinde SwiftShader'a izin verildi. İki gerçek Doruk açılışı, kart sürükleme ve onaylı Çıkış gözlendi; tam maç sonucu/ödül iddiası yok. Gerçek software WebGL çizimi ölçüldü. İlk menüde 4 karakter dokusu ve 8 mesh tamponu kaldı. Hızlı tekrar girişte dördü yeniden yüklenmedi, yalnız yeni karakterin dokusu ve iki tamponu eklendi. İkinci çıkış ve 2,5 sn menü bekleme sonunda 5 doku ve 10 tampon hâlâ kayıtlıydı: yüklenen RGBA mip seviyeleri 3.495.260 bayt, verteks/indeks 420.768 bayt. Bu yaklaşık 3,73 MiB kaynak verisidir; toplam GPU veya cihaz RAM ölçümü değildir.

Kök: WebGL karakter kaydı aynı bağlamda hızlı tekrar için her karakterin GPU kaynaklarını tutuyor. Normal temizlenen HD ve atak bitmap havuzlarından ayrı. Her çıkışta hemen silmek hızlı dönüşte dokuları tekrar yükletir; 2D'ye zorlamak da tanı değil kalite değişikliğidir. Sıradaki ölçüm: gerçek onaylı çıkıştan sonra 13 sn bekle, kaynakların kalıp kalmadığını test et. Kalırsa gecikmeli/iptal edilebilir temizliği adayla, sonra sıcak hızlı dönüş ve soğuk yeniden girişte görsel/fps etkisini ayrı ölç.

B07/H16, Android ve gerçek cihaz/Play kapıları açık. QA-only, oyun ve yayın değişmedi.
