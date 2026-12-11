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

## Dönüş onayının oda ve koltuk doğrulaması

Önceki aday `68ac6e82…` açıkça farklı oda/koltuk içeren rejoin_ok mesajını kabul ediyordu. Yeni yama yalnız çelişkili bildirimi reddeder ve mevcut süre içinde aynı odaya tekrar bağlanır; eski sunucunun bu isteğe bağlı alanları göndermemesiyle uyumluluk korunur. Canlı sunucunun gerçek yanıt sözleşmesi henüz doğrulanmadı.

```sh
python ack-guard.py /path/candidate.html /path/ack-candidate.html
EXACT_HTML=/path/candidate.html node --test ack-guard.test.cjs
EXACT_HTML=/path/ack-candidate.html node --test ack-guard.test.cjs
```

Yerel Node 22.16.0: önceki aday 8/11, yeni aday 11/11. Önceki yedi senaryo korunuyor. Yeni aday SHA-256 `a895baa2b0719caa742e584036c6670c51b11e06388f2e4f28f901652abb0e12`, 87.531.366 bayt; ters dönüş bayt eşit. GitHub'daki yama ve test blobları yerel dosyalarla birebir eşleşti. Dot kontrolü `7130238`. Tam Chromium sayfası denemesi çalışma ortamında ERR_BLOCKED_BY_ADMINISTRATOR ile durdu; engel aşılmadı. Bu testler kontrollü soket/saat ile gerçek kaynak kodu üzerinde çalıştı; gerçek maç, 2v2, üretim veya cihaz kabulü değildir. Uzun şartnamenin tam yeniden okunması bu turda teyit edilmedi. Canlı oyun, ortak dal ve Play değişmedi.
