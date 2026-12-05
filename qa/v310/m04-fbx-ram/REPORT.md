# Arena Forge Pro V310 · M04 Sıçrayan Koçbaşı: gerçek dört ayaklı FBX

Test dalı: `experiment/v310-simple-fx-cleanup`. Önceki test HEAD: `c2e89a3da417f5cb596be565cc8f5c3ef7bc73ed`; aktif taban `e19bc23033c7a80d22f2b4ec084283a6674b4b91`. Tam HTML, APK/AAB, canlı, Play, ana ve aktif taban değişmedi.

**Kök neden / ALT3.** Koçbaşı iki hareket için aynı 8 karelik 2D saldırı şeridini kullanıyordu. Yalnız yeniden zamanlama kaynak hayvan kemik hareketi eklemez; insansı animasyon bu gövdeye uymaz. Ücretsiz CC0 Stag ve Bull gerçek FBX eylemlerini içe alıp karşılaştırdım. Boğanın kısa boyun ve toynak hareketini seçtim; yeni model, doku veya bacak görseli koymadım. Yalnız stok saldırı hücreleri kaynak baş/namlu açısı ve ön toynak iziyle yerel deformasyon alıyor; ön ayak değişikliği sadece havadayken. Root, oyun içi sıçrama yayı, mesafe ve temas değiştirilmedi. Stok ayağın yerdeki sabit çizimi korunur. [Heroic minyon sanatı](https://nikoladamjanov.artstation.com/projects/N51EWN) ve [Riot okunurluk rehberi](https://www.riotgames.com/en/artedu/visual-effects) referans; varlık kopyalanmadı.

**Bağ.** Blender 4.3.2 / 30 FPS, `Bull.fbx`, CC0 1.0; `Attack_Headbutt` (1–32) ve `Jump_toIdle` (1–53). `cells.json` her atlas hücresinin gerçek kaynak numarası ve kemik izdüşümü. Normal 50/33 gerçek isabette f19, özel gerçek hasarlı inişte f33. Normal boynuz ve özel kırılan taş efektleri farklı, mevcut 3D kaynaklı transparent atlasları, görsel merkezleri ve süreleri korunuyor. Oyunda çizilen şey 2D atlas, gerçek zamanlı 3D gövde değil. Bir alternatif saldırı atlası 640×480; bir kez yüklenir, yeni WebGL/rig bağımlılığı yok. Fiziksel Android performansı ölçülmedi.

**Test / görsel denetim.** 11 eşli normal/portal/koruma/öldürme/diğer kart senaryosu ×64; 8 eşli özel/iptal/koruma/öldürme/diğer kart ×61. Eski hasar, konum, faz, darbe VFX, etkilenen hedefler, portal ve mezar olayları karşılaştırıldı. Açık/koyu, iki takım, üç koridor; normalde 50 ve 33, özelde dört hedef 34'er; iptal yeni uçuş/iniş yaratmaz; farklı kart yeni hücre çizmez. Normal yeni atlas bozukken eski çizim tam piksel eş (28 kare). Özelde oturumlar arası tarayıcı yerleşim farkı yüzünden ekran piksel eşliği sayılmadı; ayrı aynı yerleşimli tekrarda 61 adım, 13 iniş VFX çizimi ve mekanik birebir; yeni poz çizimi sıfır. 6×30 gerçek yerleştirme ve mezar adımı eş. Önce/sonra görüntülerinde normal farkı küçük ama darbeye eş, özelde öndeki ayak ve baş belirgin ayrılıyor. Tam maç, fiziksel Android ve online ayrı.

- Önce HTML SHA256 `2b97a686ce55316a106e3f0ddda453a061d02e77c4c1ed7a36ea1585ba293ef7`.
- Sonra HTML SHA256 `83e190128d30cb3eee553049d200a90fbfcd3acdaa0561bd9f01cbede3d0ab15`.
- Video SHA256 `0a315a4744b7c8fbfde02154efbb2c8186dd2e0da2f00d8f1adc398c32d34b62`; `proof.webp` gerçek önce/sonra kareleri. Video, orijinal 40ms motor adımlarından yavaş sunum.
- Geri dönüş: zincirin son `m04-fbx-ram/patch.py` adımını çıkar. Sırada M05 Alize Bıçaklı: iki gerçek hançer hareketi, mevcut arkaya geçme ve güçlü rüzgâr etkisi korunur.

Reprodüksiyon: `sample.py` Blender ile; `gzip -n` ve `build.py orig.html`; aynı hash'li aday için `patch.py m03-fbx-v2.html m04-candidate.html`. B/NODE_PATH Chromium; `normal.cjs` / `special.cjs` taze iki dosya ile. `QA_NOSHOT=1` çalıştırma izleri, `SECOND=1` normal ikinci temas videosu, özel bozuk atlas testi `ONE=1 QA_NOSHOT=1` (tam tuval şartı kontrolü için ayrıca `QA_CANVAS=1`). QA'da yalnız `m04Src` data URI gövdesine `AAAA` yazılır, sonra `compare.py` ve `video.py`. 

- Yeniden kurulan zincir adayla bayt bayt eşleşti.
