# A01–A16 özgün çizim devri — yalnız kaynak ve teslim şartı

**Çizim sahibi ChatGPT; ajanlar çizim üretmez.** Var olan onaylı oyun görselleri stok referanstır, yeni yenileme kabulü değildir. A01 ilk atlas RED, eski V13 yalnız kısmi arka pençe iyileştirmesi; yeni taslaklar ve eski denemeler silinmez/üzerine yazılmaz, ayrı saklanır. Yeni kabul 0/16. V320 runtime/paket/Play değiştirilmedi.

## Kaynak kimliği ve teslim

- Kaynak: tam V320 HTML SHA256 `585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777`. [Exact üretim yaması](v319-visual-candidate/patch_v320.py), [kaynak denetim belgesi](GENEL-HATA-TAKIP.md), [16 kart için gömülü anahtar/byte konumu/özgün raster SHA/format envanteri](A01-A16-V320-KAYNAK-ENVANTER.json). 1×1 placeholder hariç. Kart resmi, ekstra kaynak ve runtime atlası aynı dosya değildir. AF321’ın birleşik mesh çiziminde kullanılan parçalar ayrıca runtime şartnamesinde sınıflandırılır.
- **Yeni çizim teslim önerisi, stok zorunluluğu değil:** kaynak siluetiyle aynı perspektifi koruyan, arka plansız 1536×1536 RGBA PNG ana çizim; temiz alfa, gölge zemine gömülmesin. İstersen katmanlı çalışma dosyası yanında, yüz/gövde, silah, uzuv ve özel parçaların ayrı RGBA PNG katmanları. Yer teması/hover çıpası ve yüz yönü tek JSON’da yazılsın. Etkisiz ana çizim; büyüler/partiküller ayrı. Son WebP/atlas boyunu QA ekibi iki runtime türüne göre üretir, ana kaynak PNG kalır.
- **Açı/yön önerisi:** mevcut 2.5D yan-üç-çeyrek siluetini ve stok kamera hizasını koru. Yaklaşık 15–30° üç-çeyrek yan bakış yalnız görsel öneridir, sprite’tan ölçülmüş stok Euler/Yaw değildir. Tuple A01–A05 ve A08–A12 için 4×2 kaynak atlas yüzleme kuralı; A06–A07/A13–A16 mesh’teki kemik/part ve ayna kuralı farklı olabilir. Yeni kaynak çizim doğal yüzleme okunu ayrı etiketlesin, motor testi iki takımda doğru aynayı ve özel/normal eldeki nesneyi doğrulasın. 2D resmi eğip tüm durumları eşitleme.
- İlk teslimde yalnız **A01** için bekleme/duruş, yürüyüş, normal, özel, hasar, ölüm için farklı görünür pozlar, aynı ölçek/çapa. Mezar taşı oyunun mevcut geçişi (görsele gömülmez). Diğer 15 satır ön hazırlık; A01 gerçek motor kabulü bitmeden sonraki çizim kabul edilmiş sayılmaz. [Kabul matrisi](A01-A16-GORSEL-KABUL.md).

| Kod / Minyon | Kaynak portre | Stok atlas izinin boyutu | Çizim işareti — öneri |
|---|---|---|---|
| A01 Gece Yırtıcısı | `afn_gece_yirticisi` 384×384 WebP | 320×160 / 4×2, hücre 80, zemin çıpası 61 | Alçak yatay siluet; ön/arka pençeler ayrık, yürüyüşte dört ayrı destek noktası. Isırma normal saldırıyı gölgelemesin. |
| A02 Kök Titanı | `afn_kok_titani` 384×384 WebP | 320×160 / 4×2, hücre 80, zemin çıpası 70 | Kök/zemin teması ve gövde ağırlığı; dallar kolları veya yüzü örtmesin. |
| A03 Toprak Yarıcı | `afn_toprak_yarici` 384×384 WebP | 320×160 / 4×2, hücre 80, zemin çıpası 63 | Tünel giriş/çıkış silueti, zemin referansı ve kesilmeyen baş; tünel efekti ayrı. |
| A04 Kehribar Şövalye | `afn_kehribar_sovalye` 384×384 WebP | 320×160 / 4×2, hücre 80, zemin çıpası 63 | Kehribar zırh ve var olan el/silah kimliği; diz-dirsek ve el kavrayışı okunur. |
| A05 Sıçrayan Koçbaşı | `afn_sicrayan_kocbasi` 384×384 WebP | 320×160 / 4×2, hücre 80, zemin çıpası 68 | Yana yakın kısa koçbaşı silueti, yere basış ve havadaki gövde ayrışsın; iniş ve darbe aynı poz değil. |
| A06 Ateş Elementali | `minion.full.af37_ates_elementali` 256×256 WebP; `32_Ates_Elementali.png` kayıt adı | 512×256 ortak gömülü atlas; AF321 runtime/normal katmanları ayrı | Kanatsız iki ayaklı kor gövde, alev tepesi ve iri kollar; eklem maskeleri yanma efektiyle örtülmesin. |
| A07 Buz Elementali | `minion.full.af37_buz_elementali` 256×256 WebP; `33_Buz_Elementali.png` kayıt adı | 512×256 ortak gömülü atlas; AF321 runtime/normal katmanları ayrı | İki ayaklı buz zırhı ve iri yumruk; kristal uçlar alfa kesimine değmesin. |
| A08 Zincir Kıran | `afn_zincir_kiran` 384×384 WebP | 1024×512 / 4×2, hücre 256, zemin çıpası 224 | Gövdeyi ve eli zincir çizgilerinden ayır; zincir uç ve bağlantı noktaları ayrı. |
| A09 Kırık Kuklacı | `afn_kirik_kuklaci` 384×384 WebP | 1024×512 / 4×2, hücre 256, zemin çıpası 195.2 | Kontrol eden kollar ile ip/kukla ayrı katman; ön/arka el okunur, efekt gövdeyi kapatmasın. |
| A10 Kırık Saat Efendisi | `afn_kirik_saat_efendisi` 384×384 WebP | 1024×512 / 4×2, hücre 256, zemin çıpası 217.6 | Saat mekanizması okunur; mevcut havada duruş korunur, yapay ayak basışı ekleme. |
| A11 Donuk Mızrakçı | `afn_donuk_mizrakci` 384×384 WebP | 1024×512 / 4×2, hücre 256, zemin çıpası 201.6 | Mızrak uzunluğu ve uç boşluğu; elde sürüklenme veya kırık bilek olmasın. |
| A12 Kapı Ustası | `afn_kapi_ustasi` 384×384 WebP | 1024×512 / 4×2, hücre 256, zemin çıpası 217.6 | Kemer/kapı ve gövde silueti birbirine girmesin; nesne ayrı. |
| A13 İskelet Savaşçı | `minion.full.af37_iskelet_savasci` 256×256 WebP; `22_Iskelet_Savasci.png` kayıt adı | 512×256 ortak gömülü atlas; AF321 runtime/normal katmanları ayrı | Çıplak kemik, paslı kısa kılıç ve ezik küçük yuvarlak kalkan; kalkanlı ile siluet aynı olmasın. |
| A14 İskelet Kalkanlı | `minion.full.af37_iskelet_kalkanli` 256×256 WebP; `25_Iskelet_Kalkanli.png` kayıt adı | 512×256 ortak gömülü atlas; AF321 runtime/normal katmanları ayrı | Zırhlı iskelet, yıpranmış kalkan ve kısa çelik kılıç; kalkan ayrı katman ve sabit kavrama. |
| A15 Taş Devi | `minion.full.af37_tas_devi` 256×256 WebP; `35_Tas_Devi.png` kayıt adı | 512×256 ortak gömülü atlas; AF321 runtime/normal katmanları ayrı | Kaya levhalar ve kalın kollar; V320 boş yumruk, mevcut dev boyu/temas çıpası korunur. |
| A16 Orman Ruhu | `minion.full.af37_orman_ruhu` 256×256 WebP; `34_Orman_Ruhu.png` kayıt adı | 512×256 ortak gömülü atlas; AF321 runtime/normal katmanları ayrı | İki ayaklı ağaç ruhu, kabuk/kara yosunu/yaprak ve dal ön kollar; el-kol yaprakta kaybolmasın. |

## QA teslim kapısı

A01 stok exact V320: [altı durum ve mevcut karakter kimliği](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/8bdeca9d59d65faf43a77c6259721f4becc0dcaf), 72 kontrollü vaka / 6.048 adım, ayrı yeni çizim doğrulaması yok. İki takım, üç koridor, 740/800 gerçek oyun ekranı. Kaynak/aday SHA, ayak/hover, el/silah, gerçek hasar ve yetenek, ölüm ve mezar taşı ayrı. Durum yoksa veya alfabetik yön kaymışsa RED; aynı mekanikler/ekonomi/59 ID/Play korunur. Görsel ekran referanslarının GitHub kaydı tamamlandığında aşağıdaki gerçek motor ölçüleriyle bağlanır.

### Kesin V320 teknik eşleme (16/16 kaynak, yeni çizim kabulü 0/16)

[FBX/rig sözleşmesi](https://github.com/marazali02012-wq/Arena-Forge-Pro/blob/4b389ec9c3fbaaa592c979ec8dbfcd64fd879e98/qa/v317-full-audit/parallel-fbx/a01-a16-art-spec/README.md) · [Tam makine tablosu: per-frame çıpa, alfa, atlas ve arşiv blob’u](https://github.com/marazali02012-wq/Arena-Forge-Pro/blob/4b389ec9c3fbaaa592c979ec8dbfcd64fd879e98/qa/v317-full-audit/parallel-fbx/a01-a16-art-spec/A01-A16-RIG-SPEC.json). 16 kimlik ile portre SHA’larının eşleşmesi bağımsız olarak kontrol edildi. AF321 kartlarda 256×256 orijinal paket resmi (`minion.full.*`), 512×512 son portre ve 512×256 gövde/ekipman dokusu farklı kayıtlar. Stok yüz yönü, kaynak çizimin yatay yönüdür; soldaki ve sağdaki takımların aynalama kuralı değiştirilmez. Sağ/sol el taşınmaz. 2D kaynak karesinden sayısal kamera yaw ölçülmez.

A01–A05 **4×2 ×80px hücre, 320×160**; A08–A12 **4×2 ×256px hücre, 1024×512**. Beş stok WebP sayfası ayrı; yeni özel poz teslimi `skill` ayrı, normal şekli kopyalamaz. A06/A07/A13–A16 AF321 **512×256** alfa gövde/ekipman (sol 256 gövde, sağ ayrı parça); normal için aşağıdaki kart başına **4×4** atlas, diğer durumlar rig. Bunlar üretim rig montajı ölçüleridir, 1536×1536 kaynak çizim önerisi ile karıştırılmaz. Per-card teknik tablo, 740/800 gerçek Canvas’da orta koridor için motorun raporladığı nominal ölçek değerini CSS px olarak gösterir; kırpılmış görünür piksel yüksekliği değildir.

| Kod | M kaynak izi | Kaynak yüz yönü | Stok yerleşim (px) 740 / 800 | Normal atlas / kaynak | Rig/eşya kuralı |
|---|---|---|---:|---|---|
| A01 | [M58](https://github.com/marazali02012-wq/Arena-Forge-Pro/blob/228d032538938460a4bc9d321f2f8081afe55c32/qa/v310/m58-fbx-shadow-jaw/REPORT.md) | Sol | 68.19 / 68.19 | 320×160 | Dört pati ve ağız; silah yok |
| A02 | [M29](https://github.com/marazali02012-wq/Arena-Forge-Pro/blob/228d032538938460a4bc9d321f2f8081afe55c32/qa/v310/m29-fbx-root/REPORT.md) | Sol | 90 / 90 | 320×160 | Dört kök ayağı ve ağır ön gövde |
| A03 | [M07](https://github.com/marazali02012-wq/Arena-Forge-Pro/blob/228d032538938460a4bc9d321f2f8081afe55c32/qa/v310/m07-fbx-earth/REPORT.md) | Sol | 75.4 / 75.4 | 320×160 | Ön pençeler ve yer hattı; tünelde gövde yok |
| A04 | [M23](https://github.com/marazali02012-wq/Arena-Forge-Pro/blob/228d032538938460a4bc9d321f2f8081afe55c32/qa/v310/m23-fbx-amber/REPORT.md) | Sol | 69.85 / 69.85 | 320×160 | Kalkan, gövde zırhı, kavrama ve karşı vuruş |
| A05 | [M04](https://github.com/marazali02012-wq/Arena-Forge-Pro/blob/228d032538938460a4bc9d321f2f8081afe55c32/qa/v310/m04-fbx-ram/REPORT.md) | Sol | 73.18 / 73.18 | 320×160 | Dört toynak, boynuz ve iniş; insansı kemik yok |
| A06 | [M30](https://github.com/marazali02012-wq/Arena-Forge-Pro/blob/228d032538938460a4bc9d321f2f8081afe55c32/qa/v310/m30-fbx-fire/REPORT.md) | Sağ | 65.97 / 65.97 | 488×564 | Ağır alevli gövde; iki boş yumruk |
| A07 | [M31](https://github.com/marazali02012-wq/Arena-Forge-Pro/blob/228d032538938460a4bc9d321f2f8081afe55c32/qa/v310/m31-fbx-ice/REPORT.md) | Sağ | 66.53 / 66.53 | 544×584 | Ağır buzlu gövde; iki boş yumruk |
| A08 | [M59](https://github.com/marazali02012-wq/Arena-Forge-Pro/blob/228d032538938460a4bc9d321f2f8081afe55c32/qa/v310/m59-fbx-chain-hook/REPORT.md) | Sol | 66.53 / 66.53 | 1024×512 | El, zincir başlangıcı ve kanca ucu ayrı |
| A09 | [M54](https://github.com/marazali02012-wq/Arena-Forge-Pro/blob/228d032538938460a4bc9d321f2f8081afe55c32/qa/v310/m54-fbx-broken-cord/REPORT.md) | Sol | 55.44 / 55.44 | 1024×512 | Sağ el ip soketi; ip kopmadan kukla bağlantısı |
| A10 | [M55](https://github.com/marazali02012-wq/Arena-Forge-Pro/blob/228d032538938460a4bc9d321f2f8081afe55c32/qa/v310/m55-fbx-clock-field/REPORT.md) | Sol | 60.98 / 60.98 | 1024×512 | Saat çekirdeği ve mevcut hover |
| A11 | [M38](https://github.com/marazali02012-wq/Arena-Forge-Pro/blob/228d032538938460a4bc9d321f2f8081afe55c32/qa/v310/m38-fbx-frost-spear/REPORT.md) | Sol | 55.44 / 55.44 | 1024×512 | El-mızrak kabzası ve uç; ayak tabanı yerinde |
| A12 | [M52](https://github.com/marazali02012-wq/Arena-Forge-Pro/blob/228d032538938460a4bc9d321f2f8081afe55c32/qa/v310/m52-fbx-gate-repair/REPORT.md) | Sol | 55.44 / 55.44 | 1024×512 | İki el/alet ve portal onarım simgesi ayrı |
| A13 | [M16](https://github.com/marazali02012-wq/Arena-Forge-Pro/blob/228d032538938460a4bc9d321f2f8081afe55c32/qa/v310/m16-fbx-bone/REPORT.md) | Sağ | 37.7 / 37.7 | 552×560 | Sol kılıç; stok sağ koruma noktası |
| A14 | [M17](https://github.com/marazali02012-wq/Arena-Forge-Pro/blob/228d032538938460a4bc9d321f2f8081afe55c32/qa/v310/m17-fbx-ward/REPORT.md) | Sağ | 39.92 / 39.92 | 512×596 | Sol kılıç/sağ kalkan; yüzü örtme |
| A15 | [M26](https://github.com/marazali02012-wq/Arena-Forge-Pro/blob/228d032538938460a4bc9d321f2f8081afe55c32/qa/v310/m26-fbx-stone/REPORT.md) | Sağ | 87.18 / 87.18 | 620×620 | Ağır taş gövde, boş yumruk; dev ölçeği küçültülmez |
| A16 | [M47](https://github.com/marazali02012-wq/Arena-Forge-Pro/blob/228d032538938460a4bc9d321f2f8081afe55c32/qa/v310/m47-fbx-taze-filiz/REPORT.md) | Sağ | 63.76 / 63.76 | 524×576 | Orman gövdesi ve bağımsız filiz; yeni silah yok |

Stok/çizim ayrımı: A15 Taş Devi’nin eski açıklamasında taş sopa geçse de V320 gövde rig’i **boş yumruk** kullanır; oyuna eklenecek kaynak görselde yeni silah talep edilmiyor. A01/A08/A09/A10/A12 özel FBX izlerinin bir kısmı ayrı efekt/geometri yardımcılarıdır; bedene uygulanmış tam animasyon olarak sayılmaz.
