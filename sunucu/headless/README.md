# Tarayıcısız hakem · 13 Aralık 2026

**Durum: çalışan deneme. Canlıya bağlı değil. Sunucudaki Chromium hakeminin yerine geçmedi.**

Amaç: Render Free 512 MiB içinde, Chromium olmadan aynı savaş kodunu çalıştırmak (R1 §2 COMBAT-LAB, R1.2 §12.7).
Yöntem: 35ebb6a9 hakeminin satır içi betikleri Node `vm` içinde, görselsiz DOM/canvas taklidiyle çalışır.
Görseller lean327.cjs gibi 1 piksellik gif olur. Savaş kodu değiştirilmedi. 1v1 için `duel/referee.cjs` `compile` aynen kullanılır.

## Dosyalar
- `dom-stub.cjs`: görselsiz tarayıcı yüzeyi, ağ kapalı.
- `vm-referee.cjs`: betikleri çıkarır, tohumlu Math.random kurar, isteğe bağlı sim saati.
- `pack.cjs`: çevrimdışı derleme adımı. 121 MB hakemi (pin 35ebb6a9) ~4 MB `four`/`arena` betik paketine çevirir.
- `probe-vm.cjs`: qa/free327/probe.cjs ile aynı komut düzeni (`AFP_MODE=four|arena`).

**Paketler özel kaynaktan türetilir. `*.engine.json` herkese açık depoya konmaz (.gitignore).**

## Ölçüm (yerel, Node 22, tek süreç, `AFP_CLOCK=sim`)
Girdi: Arena-Forge-Pro2 `claude/gifted-franklin-reqx21` be7f31ef teslimi. `referee.html` 35ebb6a9 ve `index.html` 94a8747f, RC1-MANIFEST (fdedc185) ile eşleşti.

| Mod | Tohum | Kabul edilen hamle | Karar | Özet | Tepe RSS |
|---|---|---|---|---|---:|
| 2v2 four | 4321 (2 kez) | 9/11/10/10 | B | 9bbe75bb… aynı | 172 MiB |
| 2v2 four | 777 | 7/6/5/7 | A | e0299d04… | 149 MiB |
| 2v2 four | 9001 | 7/6/5/6 | B | f065dbbe… | 147 MiB |
| 1v1 arena | 4321 (2 kez) | 11/12 | koltuk 2 | a35976b3… aynı | 176 MiB |
| 1v1 arena | 777 | 12/13 | koltuk 1 | 410ab148… | 174 MiB |
| 1v1 arena | 9001 | 16/16 | koltuk 1 | a1638cf0… | 177 MiB |

Tepe RSS = /proc VmHWM, Node dahil. Maç 0,2–0,4 sn sürer. Paket yerine 121 MB HTML doğrudan yüklenirse tepe 446–558 MiB olur; bu yüzden Render'a yalnız paket gitmeli.

Chromium karşılaştırması (Astra free327 kanıtı, aynı tohum ve komut düzeni):
- 2v2 küçültülmüş girdi aynı dosya (e4e29920). Chromium hamle 9/11/10/10, karar B. VM aynı hamle ve karar.
- 1v1 küçültülmüş girdi aynı dosya (736b65be). Chromium hamle 11/12, koltuk 2, ele geçirme 0/0. VM aynı.
- Özet hash'leri farklı. Chromium kendi içinde de tutarsız: aynı dosya Headless Shell ile 17/20/18/18 verdi. Adım adım özet karşılaştırması bu ortamda yapılamadı (Chromium indirilemedi). Eşdeğerlik **kanıtlanmış sayılmaz**.

## Kök neden: saat bağımlılığı
`af222Ok` (ses ve efekt kısıtlayıcısı) `performance.now()` okur ve geçerse ortak `Math.random()` akışından sayı tüketir.
Makine hızı tohumlu rastgele sırayı kaydırır. Eski yapıyla saat hızı değiştirilince aynı tohumda kabul edilen hamle 15 → 25 oldu.
Free327'deki tam / küçültülmüş / Headless Shell farkıyla uyumlu; Chromium'da ayrıca ölçülmedi.
Etki: PostgreSQL yeniden oynatma, yeni süreçte saat farklı akarsa son özeti tutturamayabilir.
`AFP_CLOCK=sim` hakemin saatini adım zamanına (`last`) bağlar; oyun kuralı değişmez ama canlı sonuçlar etkilenir. **Canlıya uygulanmadı, kullanıcı onayı gerekir.**

## Açık
- Sunucuya bağlama (duel/host, kolosus/session aynı `step/view/play` arayüzüyle) ve Render cgroup altında ölçüm.
- Chromium ile adım adım özet karşılaştırması.

## Geri dönüş
Klasör bağımsız. Hiçbir sunucu dosyası bunu çağırmıyor. Silmek yeterli.
