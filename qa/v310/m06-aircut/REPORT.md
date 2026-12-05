# Arena Forge Pro V310 · M06 Bulut Dalgıcı

**Yalnız görsel deneme dalı:** `experiment/v310-simple-fx-cleanup`. Önceki commit: `eb9d15b69b2cd9c2f1c19fa9c08a1c9654c1402e`. Aktif kaynak, ana dal, APK/AAB, Play ve canlı değişmedi.

**Normal darbe:** Ortak mor isabet parlaması temas yönünü gizliyordu. Üç seçenekte ortak efekti büyütmek vuruşu örtüyor, Alize’nin gümüş hançerini kopyalamak kart kimliğini kaybettiriyor; kısa eğimli mavi hava dilimi seçildi. Hasar alan tarafın gövde hizasına yalnız Bulut Dalgıcı’nın normal pozitif vuruşunda girer. Sağ/sol yönü gerçek konumlardan çıkar. 504 üçgen özgün GLB, Blender, aynı ağdan 8 alfa WebP karesi (544×68, 8.742 bayt). Khronos 0 hata/0 uyarı. Minyon çizimi ve hareketi 2D kalır. Bu gerçek geometri kaynaklı atlas, oyun içinde gerçek zamanlı mesh değildir.

**Özel ve giriş:** Onaylı Cloud V2 kalkış, görünmezlik, dalış, eski 12 kare ve iniş korundu. İki takım, üç şerit ve 740/800×360 kontrollü savaşta havadaki 15 adımda hedef alınamaz; 9 ham hasar denemesi 0, inişte tek hedef 28 HP kaybeder ve tekrar hedef alınabilir. İki takımın ortak yerleştirme parlaması ve kendi mezar taşı korunur.

**Denetim:** 9 eşli normal/test senaryosu × 64 motor adımı (576); kalkan, ölüm, başka minyon, özel olmadan normal ve ayrı dalış koşulu. Bozuk normal atlas 64 adım orijinal; 6 giriş/mezar ×30 adım (180) birebir. Ayrı sekiz eşli V2 dalış kontrolünün kaynak ve görünüm trace'i `verified-dive.json`. İki taraflı önizleme gerçek Chromium savaş karelerinden yavaş oynatma. Tam maç, fiziksel Android ve canlı test değil.

[Oynanış okunurluğu, Riot Games](https://www.riotgames.com/en/artedu/visual-effects) ve [ayrı iniş/darbe mantığı, Supercell](https://supercell.com/en/games/clashroyale/blog/release-notes/new-game-mode-merge-tactics/); dış varlık ve mekanik alınmadı.

- Önce HTML SHA256 `49c666c19fbf46600183ef0fa23bd581640fb3a3a899796f92f7d31562690899`; sonra `50605042d928ae8c805b74b61819f7a61e7f2c3d8f33be501899b8e06146f8c5`.
- Video SHA256 `6cd29ba400bb30ba8a66d554a5b8bed299c38ad635b22c347f35c692323f73fd`. Yeniden üretim zinciri `../roster-vfx-method/rebuild.sh`.
- `python patch.py old.html new.html`; bozuk atlas QA kopyasında yalnız `m06Aircut` URI gövdesi `AAAA`. Playwright `B`, `NODE_PATH`; `test.cjs`, `entry.cjs`, `compare.py`, `dive-audit.cjs` ve `dive-compare.py`. `CAPTURE=0` kamera dosyası çekmeden tüm dalış testlerini çalıştırır. Geri dönüş bu adımı atlamaktır.
- Sıradaki M07 Toprak Yarıcı. Güncel önceden kabul edilmiş görünümü ölçmeden değiştirme.

İlk koşuda tek bir giriş parlama çıpası 3 piksel farklı çıktı; hazır sahne çiziminden sonra aynı koşular tekrarlandı ve 180 adım eşleşti. Yeniden kurulum scripti ayrı çıktı üretti ve adayla bayt bayt aynı.
