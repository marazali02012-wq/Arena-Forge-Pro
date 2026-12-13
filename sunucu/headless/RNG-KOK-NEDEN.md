# Chromium ↔ VM mekanik ayrışması: kök neden ve düzeltme · Duet · 13 Aralık 2026

Girdi: RC1.5 hakem 35ebb6a9 (özel, depoda yok). Önceki ölçümler: Claude `EQUIV-CLAUDE.md` (adım 1, `phase`), Dot `KOLOSUS-FIXED-TAPE.md` (adım 55'te RNG çağrı sayısı 15/11, sonra hedef, boss HP, portal HP ve hamle reddi).

## Kök neden
Hakemde savaş zarları ile görsel/ses zarları **tek `Math.random` akışını** paylaşıyor. Görsel/ses tarafının kaç kez zar çektiği ortama bağlı; her fazla çekim sonraki bütün savaş zarlarını kaydırıyor (doğan birimin `phase`/`cd` değeri, hedef seçimi, kart nadirliği). Kurallar aynı, zar sırası farklı.

Hakem betiğindeki 52 `Math.random` noktası tek tek sınıflandı. Ortama göre değişen tüketiciler:
1. **Ses kapısı `af222Ok`** (vuruş, saldırı, ölüm sesleri): `performance.now()` ile kısıtlanıyor, sonra `Math.random` çekiyor. Chromium hakeminde saat gerçek duvar saati; adımlar hızlı koştuğu için kapı farklı sayıda açılıyor. VM'de 60 adımda 285 çekimin 225'i bu kapıdan.
2. **Web Audio ses motoru** (sentez betiği): Chromium'da `AudioContext` var, ses çalarken zar çekiyor; VM'de yok.
3. **Parçacık `burst()`**: savaş kodunun içinden çağrılıyor; parçacık sayısı grafik ayarına (`lowGraphics`, `quality`, `reduceFx`) bağlı.
4. **Açılış betikleri**: VM'de 3 arayüz betiği hata veriyor (görsel paket, iskelet görseli); açılışta iki motor farklı sayıda zar çekiyor.
5. **Zamanlayıcı ve çizim döngüsü**: Chromium adımlar arasında çalıştırıyor, VM çalıştırmıyor.

Ölçüm (VM, `rng-split.test.cjs`, tam maç): eski tek akışta 5 bozucudan 4'ü maçın özetini değiştirdi (adımlar arası çekim, grafik ayarı, açılış çekimi, duvar saati). Çizim/zamanlayıcı taklidi VM'de değiştirmedi; gerçek Chromium'da ölçülmedi.

## Düzeltme (`rng-split.cjs`, iki motorda aynı başlangıç betiği)
- Savaş zarı ayrı tohumlu akıştan, **yalnız hakem çağrıları** (`afpFourSeat`/`afpDuel`, `start`, `advance`, `play`, `viewFor`) içinde ve ses/parçacık fonksiyonlarının altında **değilken** gelir. Geri kalan her şey ikinci akıştan.
- Saat duvar saatine değil hakem adımına bağlı (adım başına 100 ms); ses kapalı.
- Oyun dosyası, kurallar, kartlar, minyon değerleri değişmedi. İki host da (`duel/referee.cjs`, `kolosus/host.cjs`) aynı betiği kullanır.
- Günlük kimliği motor ve zar kuralını içerir: `PIN`, `:vm-sim`, `:rng2`. Bir maç yalnız onu başlatan kuralla yeniden oynatılır (`engine-pin.test.cjs`).
- Geri alma: `AFP_RNG_SPLIT=0` eski tek akışa döner (günlük kimliği de eskiye döner).

## Testler (yerel, VM hakem)
- `rng-split.test.cjs`: dört kişilik ve 1v1 tam maç, kararlı; 5 bozucunun **hiçbiri** maçı değiştirmiyor (eski akışta 4'ü değiştiriyor).
- `rng-parity.cjs` VM↔VM: 4 kişilik 387 adım, 1v1 354 adım, fark yok.
- Sunucu: 1v1 kurtarma 7/7, entegrasyon 4 çeşit, Kolosus birim 10/10, `restart`, `pg-restart` geçti.

## Açık
Bu ortamda Chromium yok (kurulum izin almadı). **Chromium↔VM eşitliği düzeltmeden sonra ölçülmedi.** Chromium olan ortamda:
`CHROMIUM=… AFP_FOUR_PACK=… AFP_DUEL_PACK=… AFP_PARITY_ENGINES=vc node sunucu/headless/rng-parity.cjs referee.html four 4321` (ve `arena`). Fark çıkarsa ilk farklı adımı bildirir; yeni bir ortam bağımlı kaynak demektir.
