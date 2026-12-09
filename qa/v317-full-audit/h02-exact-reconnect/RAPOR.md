# H02 · Son Android kaynakta 1v1 dönüş bildirimi

Önceki [H02 yaması](../h02-reconnect-notice/RAPOR.md) farklı HTML SHA tabanında kalmıştı. Son emülatör adayında yeniden ürettim: kopan tarafta **KAPAT** dokunuşu uyarıyla beraber devam eden maç bağlantısını da siliyordu. Sebep, arama ve yeniden bağlanma ekranlarının aynı kapatma ve iptal işleyicisini kullanması.

[Uygulama](apply.py) yalnız SHA256 `591a4bb8d0caa207abd48b1bb4871dca928bd3b1e6a84d6ac919286e48b94b7b` kaynağını kabul eder. Oyun sürerken KAPAT ve geri yalnız bildirimi kapatır; kuyruk iptali kullanılabilir kalır. Yeniden bağlanırken arama ve iptal kontrolleri gizlenir; CSS gruplanmış basit seçiciler kullanır. Aday SHA256 `39812a75e3e29872d3347bebea28284954babbf9a4c046c988e06e6e165c5895`.

- RED: 740/800 iki oturum, maç bağlantısı kaybı tekrarladı.
- PASS: 740/800 ve ters koltuk düzeninde 800/740; normal sırada İPTAL çalıştı. Maçta KAPAT ve Geri bağlantı referansını korudu. Dönen oyuncunun gerçek kart sürüklemesi rakibe ulaştı. Aynı oda/koltuk kaldı, bot devreye girmedi; 100 kupa, 250 kredi, 0 sonuç makbuzu, 0 sayfa hatası.
- [Ham ölçümler](SONUC.json), [6 gerçek oyun karesi](KANIT.webp). 740×360 ve 800×360.

Yeniden üretim: önceki H02 [verify.py](../h02-reconnect-notice/verify.py) aynı loopback WebSocket adayıyla (SHA256 `6bcada581d0643832da9baee62bd5eabd19d635daf9576f8753b4cb1b47ba23a`). Kaynak ve aday için ayrı `QA_HASH`, sırasıyla `QA_VARIANT=red` ve `QA_VARIANT=fixed` kullan; adayı iki koltuk düzeni için `QA_SWAP=0/1` ile ayrı klasörde çalıştır. [Kanıt birleştirici](collect.py).

Bu, yamanın son emülatör kaynağına taşınmış bağımsız yerel adayıdır. Gerçek çevrimiçi hesaplar, fiziksel cihaz, sonuç/kupa uzlaşması ve son AAB'ye katılması bu testin kapsamı değil. Canlı sunucu, Play ve ana dal değişmedi. Geri dönüş: yama uygulanmamış SHA kaynağı saklı, bu QA adayını kullanma.
