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
| A15 Taş Devi | `minion.full.af37_tas_devi` 256×256 WebP; `35_Tas_Devi.png` kayıt adı | 512×256 ortak gömülü atlas; AF321 runtime/normal katmanları ayrı | Kaya levhalar, kalın kollar, ağır taş sopa; mevcut dev boyu/temas çıpası korunur. |
| A16 Orman Ruhu | `minion.full.af37_orman_ruhu` 256×256 WebP; `34_Orman_Ruhu.png` kayıt adı | 512×256 ortak gömülü atlas; AF321 runtime/normal katmanları ayrı | İki ayaklı ağaç ruhu, kabuk/kara yosunu/yaprak ve dal ön kollar; el-kol yaprakta kaybolmasın. |

## QA teslim kapısı

A01 stok exact V320: [altı durum ve mevcut karakter kimliği](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/8bdeca9d59d65faf43a77c6259721f4becc0dcaf), 72 kontrollü vaka / 6.048 adım, ayrı yeni çizim doğrulaması yok. İki takım, üç koridor, 740/800 gerçek oyun ekranı. Kaynak/aday SHA, ayak/hover, el/silah, gerçek hasar ve yetenek, ölüm ve mezar taşı ayrı. Durum yoksa veya alfabetik yön kaymışsa RED; aynı mekanikler/ekonomi/59 ID/Play korunur. Ajanların ayrı FBX runtime teknik tablosu ve görsel ekran referansları doğrulanınca bu dosyaya bağlanır.
