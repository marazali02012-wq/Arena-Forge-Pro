# Arena Forge Pro · A01–A16 sanat devir teknik şartnamesi

Çizim ChatGPT'de. Bu klasör yalnız mevcut oyunun atlas/rig sözleşmesini ve kanıtlı kaynak izini verir. Yeni çizim, deneme görseli, oyun içi entegrasyon veya yayın yok. Ölçüm exact V320 `585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777` üzerindedir. Daha yeni ürün adayına aktarımda kaynak haritaları tekrar ölçülür.

- **A01–A05:** Native 80×80 hücre, 4×2; WebP alfa hareket sayfası 320×160. **A08–A12:** Native 256×256 hücre, 4×2; 1024×512. Sol profilden çiz, oyuncuya bakış oyunun aynasıyla; ayrı `idle/walk/attack/skill/hurt/death` teslim et. Stokta beş sayfa var, `skill` seçimi sonraki onaylı kart entegrasyonunda yapılacak. Sağ/sol, per-frame [üst, ayak, ön, ağız/silah hizası], hover ve mevcut ölüm çıpası JSON'da. Her klip için gerçek hareket kareleri; duruş kopyalanarak sayılmaz.
- **A06/A07 ve A13–A16:** Sağ profilli AF321; WebP/PNG alfa gövde+ekipman dokusu **512×256** (sol 256×256 gövde, sağ panel ayrı ekipman). Soketler/eklemler JSON'da. Normalde ayrıca 4×4, 16 karelik kart özelinde non-square atlas; diğer hâller gerçek AF321 rig üzerinden. Gövde yenilendiğinde eski normal-piksel sayfasını karıştırma. Soketleri yeniden ölç, sonra onaylı gövdeden normal atlası derle.
- V320’deki kart/portreler, gövde, kemik ve FBX/yardımcı kol yolları ayrı. Satırların mevcut atlas/portrenin bayt SHA256'sı ve V310 arşiv raporunun Git blob'ı var. FX-only FBX gövde animasyonu değildir.
- 6 gerçek durum: bekle, yürü, normal, özel, darbe ve mevcut mezar. 740×360 / 800×360, iki takım, üç şerit. HP/menzil/enerji/konum aynı; ağız/el/silah/pati, katman, kafa/kol, zemin ve VFX zamanını gerçek vuruş anında gözle karşılaştır. Mezar kullanılınca normal ceset ekleme. A01 stok 72/72 QA ayrı; diğer 15'inin yeniden çizim kabulü yok.

Tekrar: `python extract.py /path/to/exact-v320.html A01-A16-RIG-SPEC.json`. Pillow doğrulanmış renk kanalı, alfa ve raster ölçülerini açar. Çizim çıkartmaz, kaynak oyunu değiştirmez.
