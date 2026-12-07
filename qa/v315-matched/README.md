# V315: Aynı sahada Android donma A/B tekrarı

Önceki tekli A/B karşılaştırmasında en uzun rAF aralığı 3050→2183 ms idi; farklı maç sonu sahnesi listesi ve tek ölçüm nedeniyle iyileşme onayı verilmedi. Bu deney aynı API30 emülatörde temiz oyun verisiyle AB/BA/AB, üç çift yürütür. 740×360, gerçek çevrimdışı Kupa motoru, başlangıç kupası ve maç sayısı 0, aynı 51150 seed ve aynı deste; karşılaştırma sahası canlı oyunda aftower0 olmalı. Oyun gerçek zamanda ilerlediği için komut ve sonuç zamanlaması tam eşitlik iddiası değildir. Son ekran kanıtı maç sonuna denk gelebilir; tek başına görsel kabul değildir.
 
Taban: doğrulanmış V315 HTML. Aday: yalnız düşük grafik seçiliyken önceki DPR sınırı. Yeni oyun yaması veya AAB yok. Test APK'ları deposa/Play'e gönderilmez. İzler, başlangıç ve maç içi saha kimliği, tuval ölçüsü, kare aralıkları ve temas sayıları sonuç arşivinde. Başarısız denemeler de arşivlenir. Android WebView iz yöntemi: https://developer.android.com/develop/ui/views/layout/webapps/trace-webview . Emülatör sonucu Realme C55 FPS veya yayın onayı değildir.

İlk deneme 47815794608: CDP global kapsamından yalnız oyun kapanımı içinde tanımlı saha fonksiyonu çağrıldı; 0/6 geçerli ölçüm. Arşiv CRC/SHA doğrulandı. Düzeltilen test aynı kapsam içindeki salt okuma köprüsünü kullanır ve çizicinin aktif saha kimliğini de kontrol eder.
