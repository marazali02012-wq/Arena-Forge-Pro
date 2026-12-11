# Dört koltuklu Kolosus QA

Bu klasör yerel oda, oturum, kopma ve dönüş testlerini, WebSocket denetimini ve izole saha simülasyonunu içerir. Socket denetimi dört bağlantıyla çalışır. Dört tam oyun istemcisiyle yapılan 2v2 kabul testi ayrı bir yayın adımıdır.

Bu klasörden ortam değişkensiz oda, tekrar ve yeniden bağlanma testleri çalıştırılabilir.

```sh
node --test colossus-room.test.cjs colossus-replay.test.cjs colossus-reconnect.test.cjs colossus-session-reconnect.test.cjs
```

Saha, deste ve boss testleri için [12 yamalı aday](../evidence/staging/P0-TWELVE-PATCH-PIN.md) HTML dosyasının mutlak yolunu `EXACT_HTML` olarak ver. Socket denetimi ayrıca `ws` gerektirir. `colossus-contract.cjs` ayrı olarak [11 yamalı kaynak](../evidence/staging/P0-ELEVEN-PATCH-PIN.md) ile çalışır.

Faz 28 tabanı `80796b2f…` ve hızlı ödül arayüzü adayı `297901b0…` de hash kapısından geçer. `colossus-socket.audit.cjs` dört ayrı bağlantının aynı takım sonucunu ve aynı terminal parmak izini aldığını kontrol eder. `colossus-contract.cjs` seçilen HTML'nin bağlantı sözleşmesini ayrıca okur.

## Gerçek kaynakla kopma / dönüş regresyonu · 11.12.2026

Dot'un hızlı ödül QA ZIP'inin üç özel Drive parçası geri alındı. Birleşik ZIP 63.472.576 bayt, SHA-256 `611ca1dfe38f1c2121d59f2c96faa4f0383efb298da7102174947577509091b6`, CRC temiz. İç index.html 87.530.444 bayt, SHA-256 `297901b04ff8da60549244c0542f12adfd65c60228bea4c90384750a3f252667`. Mevcut pilotun kaynak modülleri GitHub blob özetlerine eşit olarak yerelde yeniden kuruldu. Arşivdeki önceki 61 test gerçek HTML ile 61/61 geçti; yeni üç gerçek kaynaklı dönüş senaryosu eski oturum/adapter ile 0/3, güncel oturum/adapter ile 3/3. Yeni testin Git blob SHA'sı `ba3bf2c5d5aad6bc2edf9b76468b8b122f663338`. R1.2 NETCODE-SYNC, DELTA-DEBUG ve regresyon kapısı kapsamı; uzun tarihî şartnamenin tam yeniden okunması teyit edilmedi.

```sh
EXACT_HTML=/absolute/path/index.html node --test colossus-real-source-resume.test.cjs
```

M01 pilotu gerçek kaynaktan çıkarılan hareket, isabet ve boss işlevlerini kullanır; bu test dört tam tarayıcı istemcisi, canlı kimlik doğrulaması veya gerçek ödül teslimi değildir. Exact istemcinin createHandshake fonksiyonu hâlâ yalnız partySize=2 kabul ediyor. İki taraflı oyun durumunu ve gerçek ağ taşımasını değiştirmeden yalnız bu sınırı kaldırmak yeterli değildir. Tam 2v2, gerçek cihaz ve birleşik yayın paketi açık. HTML değişmedi; geri dönüş için önceki kaynak commit'leri ve Drive yedeği korunuyor.

## Dört koltuklu ayrı istemci katmanı · 11.12.2026

Sol son QA başı a9cfa658, Dot 71302383, ortak dal 0a96060e kontrol edildi. İki oyunculu gerçek istemci ve turnuva akışı korunuyor. Dört koltuklu pilotun anlık görüntüsüne oda/koltuk ve kabul edilen global komut sırası eklendi. Yeni `TeamClient` yalnız pilot protokolünü tüketir: her koltukta ayrı kart/enerji, B takımı için ters saha ve göreli dost/rakip, aynı tick içinde gelen yeni komutun ayrı sürümü, tek komut onayı, eksik hamle replay'i, diğer koltuğun/odanın snapshot reddi ve iki kazanan/iki kaybeden görünümü. Üretim kimlik doğrulaması ve UI entegrasyonu değildir.

R1.2 NETCODE-SYNC, DESYNC-FINGERPRINT, RED-TEST: eski session ile yeni sözleşme 0/6 (oda/koltuk/sıra alanları yok), yeni session 6/6. Exact 297901b0 ve birleşik a895baa2 ile ayrı ayrı 70/70 yerel test geçti (Node 22.16.0). Her iki HTML'nin AFP_MULTIMODE_ONLINE_FOUNDATION_V1 betiği dışındaki bütün baytları eş; bu nedenle yalnız izole pilot kaynak hash listesine a895baa2 eklendi. Kapsam: kaynak çıkarımlı M01 saha/amaç, mevcut oda, kaynak, tekrar, kopma testleri ve altı yeni istemci senaryosu. Gerçek dört tarayıcı, tüm kartlar, canlı servis ve ödül teslimi değildir.

```sh
EXACT_HTML=/path/a895baa2.html node --test colossus-*.test.cjs
```

Geri dönüş: a9cfa658 öncesi snapshot sözleşmesi korunmuş Git geçmişindedir; HTML değiştirilmedi. Yeni istemci henüz HTML'ye bağlanmadı. Gerçek dört tam istemcili 2v2 için kalan P0: gerçek çizim/komut köprüsü, tüm kart/yeteneklerin motor desteği, gerçek ağ taşıması ve doğrulanmış sunucu sonucu/ödül. Ana dal, ortak dal, Play ve canlı sistem değişmedi. Güncel R1.2 ve şartname kaynakları kontrol edildi; uzun şartnamenin tüm tarihsel satırlarının yeniden okunması teyit edilmedi.

## Tam Chromium ekranlarıyla dört koltuklu QA

```sh
python3 build-four-seat-client.py /path/combined-a895.html /path/four-seat.html
python3 colossus-team-wire.audit.py /path/combined-a895.html /path/four-seat.html
```

Yerel sunucu mevcut M01 motorunu çalıştırır. İzole tarayıcı bağlayıcısı dört ayrı koltuk için oyunun mevcut kart sürükleme, savaş alanı, boss ve sonuç ekranlarını kullanır. Dört istemcide boss hasarı, dördüncü koltuğun aynı odaya dönüşü, ortak terminal hash ve birer sonuç doğrulandı. İki zafer, iki mağlubiyet. Aynı aday üzerinde normal Arena 1v1 eşleşmesi ve kart hamlesi ayrıca geçti. 59 minyonlu sunucu motoru ve ödeme bu pilotta açık.
