# VM ↔ Chromium hakem eşdeğerliği · Claude · 13 Aralık 2026

Duet'in tarayıcısız hakemi (c92eb759, 99ca3aa8) bu ortamda gerçek Chromium ile karşılaştırıldı. Duet dosyalarına dokunulmadı; araç `equiv.cjs`.
Girdi: RC1.5 hakem 35ebb6a9, paketler `four.engine.json` 88a04e19…, `arena.engine.json` 5928635d… (özel, depoda yok).

## Yöntem
Aynı hakem, aynı shim (`__afpSimNow`), aynı sim saat (Date/performance.now = adım zamanı), Math.random maçtan hemen önce aynı tohumla yeniden kurulur, aynı komut düzeni. Her adımda advance() özeti + 4 koltuğun görünümü hash'lenir.

## Sonuç (four, tohum 4321)
| Karşılaştırma | İlk ayrışma | Adım | Hamle (koltuk 1–4) | Karar |
|---|---|---|---|---|
| VM ↔ VM | yok | 22/22 | 9/11/10/10 | B |
| Chromium ↔ Chromium | yok | 44/44 | 20/22/20/20 | B |
| VM ↔ Chromium | adım 1 | 22/44 | 9/11/10/10 ↔ 20/22/20/20 | B ↔ B |
| VM ↔ Chromium (1 px görsel, lean327) | adım 1 | 22/44 | aynı | B ↔ B |

- Her motor sim saatle **kendi içinde tam deterministik** (PostgreSQL yeniden oynatma için gereken koşul).
- İki motor **birebir eşdeğer değil**. İlk fark: adım 1'de yeni doğan birimlerin `phase` değeri (Math.random). Görsel boyutu sebep değil (1 px ile Chromium aynı kaldı).
- Kök neden: ortak `Math.random` akışını çizim/efekt/ses yolları ortama göre farklı tüketiyor (VM'de çizim taklit, efekt paketi yüklenmiyor; Chromium'da çalışıyor). Kurallar aynı, rastgele dizi farklı.
- VM'de açılışta düşen 3 satır içi betik yalnız arayüz: görsel paket (afp_veri1.js), giriş ekranı (AFQA_ENTRY_V36067), ana ekran (af207-home-ui). Savaş kodu eksik değil.

## Gerçek sunucu testi (bu ortam)
- `qa/render.test.cjs` gerçek Render giriş noktası, 4 koltuk, hakem tick, kimlikli dönüş, bot devri: Chromium hakem **geçti**, VM hakem (`AFP_REFEREE_ENGINE=vm`, `AFP_CLOCK=sim`) **geçti**.
- `kolosus/native.test.cjs` kendi Chromium hakemini kurar; VM seçeneğini kullanmaz. VM kanıtı sayılmaz.

## Karar önerisi
VM hakem Render Free için uygun aday (Duet: tepe 147–177 MiB). Koşullar:
1. Bir maç ve onun yeniden oynatması **aynı motorla** yapılmalı; motorlar maç ortasında karıştırılmamalı.
2. `AFP_CLOCK=sim` zorunlu (saat bağımlı RNG kayması). Canlı sonuçları eski Chromium hakemine göre değiştirir; kullanıcı onayı gerekir.
3. Kalıcı çözüm (yayın sonrası): savaş RNG'sini çizim/ses RNG'sinden ayırmak. Bu istemci motoru değişikliğidir; şimdi yapılmadı.
