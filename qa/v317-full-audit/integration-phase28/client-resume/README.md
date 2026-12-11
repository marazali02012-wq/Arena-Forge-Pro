# İstemci bağlantı sahipliği — P0 QA

11.12.2026. Dot e661594 / başlangıç QA 1999214. Kaynak: özel Drive'dan doğrulanmış hızlı ödül adayı (SHA-256 297901b04ff8da60549244c0542f12adfd65c60228bea4c90384750a3f252667).

Kök neden: matchResumable eski/kuyruk soketinin hangi maça ait olduğunu doğrulamadan global aktif maç kimliğini kullanıyordu. Aday kendi eşleşme oda kimliğini ve aktif bağlantı nesnesini doğruluyor; yeniden deneme, soket açılışı ve dönüş onayında sahiplik tekrar kontrol ediliyor. Aynı oda dönüşü korunuyor. Sunucu güvenlik kuralları ve oyun motoru değiştirilmedi.

Yerel komutlar:
```sh
python patch.py /path/original.html /path/candidate.html
EXACT_HTML=/path/original.html node --test resume-client.test.cjs
EXACT_HTML=/path/candidate.html node --test resume-client.test.cjs
```

Node 22.16.0: orijinal 2/7, aday 7/7. Beş bağlantı yarışı orijinalde yeniden üretildi. Aday HTML SHA-256 68ac6e82f70da92b39e9d49f9c386a0d2945e76a853419a2816c4c60d914b151, 87.531.062 bayt. Orijinal kaynak korunuyor, ters birleştirme bayt eşit. Patch/test dosyaları yerel ve GitHub blob özetleriyle eşleşti.

Sınır: gerçek HTML'den çıkarılmış ağ kodu, kontrollü soket/saat. Tam tarayıcı maçı, gerçek sunucu, 2v2, ödül teslimi, cihaz veya yayın kabulü değildir. Yalnız ayrı QA adayı. Canlı/ana dal/Play değişmedi. Güncel ön kontrol dosyaları ve şartname özetleri kontrol edildi, uzun tarihsel metnin tam yeniden okunması teyit edilmedi. Sonraki kabul: gerçek istemciyle aynı oda dönüşü ve farklı maç geçişi, ardından birleşik aday regresyonu.
