# V310 M18 Buz Şövalyesi · Kar Hattı

Yalnız Arena Forge Pro görsel test dalı. Kaynak M17 aday SHA256
17030b26f9ceb420a982045d1f9a97109b15800a03e90eb60f23364512dd4e79.
V3 aday SHA256 8a414af89bfd50d5858c6eabb8811acaa808a3683a79cab71ed2a2d1528846e4.
Tam aday dosyası bu commit'te yok; korumalı rebuild zincirinin son adımıdır.
Ayrı tekrar üretim ve cmp eşit. Her ekleme tersine çevrilip giriş baytları doğrulanır.

- Gerçek CC0 [Quaternius UAL2 FBX](https://quaternius.com/packs/universalanimationlibrary2.html),
  SHA256 d26d0e9f4a202d473194c056045143095a605a53ba1d823ef24055be4b86851d.
  Blender headless 30 FPS: normal Sword_Regular_A_Rec (f11), Kar Hattı Sword_Heavy_Combo
  (alçak süpürme, f15; tam dönüş kopyalanmadı). Retarget sabit Arena kamerasında gerçek
  kalça/el/omuz yönünü kullanır; oyun rotası ve gerçek konum değişmez.
- Orijinal 2D çizim ve kılıç. 2799 birebir RGBA pikseli rijit orijinal kılıçta; 922
  yalnız daha önce kılıçla örtülü piksel tamamlandı; maske dışı 0 değişiklik.
- Önceki görünür ice_slash ve hedef temasları iyi, korunur. Kaynak frost_ridge
  çizici son temizleme tarafından etkisizleştirilmişti; onu global açmadım.
  Özgün gerçek 3B kristal yüzleri M18'in mevcut, ancak çizilmeyen koridor olayı
  üzerinden, olay x0/x1 ve life değerlerinden projekte olur. En çok 12 prizma
  bir dalgada; yeni ışıkta geometri sahne grafiği/bağımlılığı yok. Düşük yolda
  mevcut atlas, vuruş ve eski gövde pozu kullanılır; yeni kristal yok.
- Ön video mavi üst koridorda Kar Hattı yazısını göğüs/kılıç üzerine getiriyordu.
  V3 başlığı arkaya aldı, güvenli ekran boşluğu yoksa ters tarafa alır.
  Kırmızı orta koridor ve iki telefon ölçüsünde açıkça ayrıldı; tüm HUD'a dokunulmadı.
- ALT3/Risk: yeni 3D karakter, geniş ışık katmanı ve mevcut 2D + kontrollü yerel
  hacim karşılaştırıldı. İlk ikisi orijinal silüet/okunurluk ve mobil yük riskinden
  elendi. V1 renk maskesinin kalan mavi kılıç izi reddedildi. V2'de kaynakta
  yazılan çizimin son temizlik tarafından durdurulduğu gerçek oyunda ölçüldü,
  yüz sayısı 0. V3 doğrudan yalnız bu olayda doğrulandı.
- Görsel ilke: [Riot VFX](https://www.riotgames.com/en/artedu/visual-effects)
  yön/tehdit okunurluğu; [Heroic sanat ekibi](https://nikoladamjanov.artstation.com/projects/N51EWN)
  silüet/koridor bağlamı. Başka oyundan varlık alınmadı. Kaynak dosya CC0.
- Yeteneğin asıl tanımı değişmedi. Örnek atk29 ×.4=11.6, HP −12; öndeki en yakın
  üç aynı koridor, arka/komşu/dördüncü yok. Yavaşlatma 1.8 sn, saldırı temposu
  2 sn ×1.2 süre çarpanı, x1 farkı .15. Yetenek püskürme sırası değişmez.

Gerçek sahne kontrollü yerel Chromium'dur. Testte saat deterministik, fiziksel
Android, online, tam maç veya üretim FPS ölçümü değildir. Ana/aktif dal, Play,
canlı servis, APK/AAB değişmedi. Geri dönüş M17 parent ve exact girişte mümkündür.

## Doğrulama kanıtı

Oyun motoru videosu (10.80 sn ve 270 kare):
normal vuruş, iki takım Kar Hattı, normal hız ve yan yana yarı hız.
MP4 tam decode edildi; boyut 1197173, SHA256
690eb9235fcc394affb6b268848aca415a489664f2cdb44e25e9358be44bba13.
Erişim Drive sahibine özeldir; GitHub'da sahne kareleri [battle-board.jpg](battle-board.jpg).

Giriş/ölüm ayrı denetiminde, iki takımda gerçek kart yerleştirme ve hasardan ölüm
sonrası 32 giriş atlas çağrısı ve 46 özgün mezar atlas çağrısı aynı. Durum
ve koordinatlar 138 eşli karede aynı, mezar normal süreyle kalktı.

[28 savaş senaryosu / 1416 eşli kare](results-proof.json) ve
[2 giriş-ölüm senaryosu / 138 eşli kare](entry-proof.json). Toplam 30 senaryo,
1554 eşli kare. Normal 16 isabet aynı; tam kalite 24, düşük kalite 18
Kar Hattı isabeti aynı. 6 sersemletmede isabet ve yeni kristal yok.
Normal hareketlerde 2 buz parçası; Kar Hattı'nda en çok 12 prizma. Tam kalite için
740/800, iki takım, üç koridor. Zincirde M18 bir sonraki yama; sırada M19.
