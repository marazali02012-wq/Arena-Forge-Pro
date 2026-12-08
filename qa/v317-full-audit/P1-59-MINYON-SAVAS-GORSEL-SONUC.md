# V317 — 59 minyon gerçek saha görsel denetimi, 08.12.2026
- Kaynak: exact V316 HTML SHA256 28ea48b8149f5c5ecfdde43f1691c644cb443b01943e432bf5fc33eb597e4687. [CI 47965745990](https://github.com/marazali02012-wq/Arena-Forge-Pro/actions/runs/47965745990), artifact 16125133102. ZIP 490 giriş, CRC temiz, yerelde SHA256 cdf273671a378ff0bd70a9997dae831d8cc47e04109ac14031a04d894b1be111 doğrulandı.
- 59 farklı kart x 2 takım x 4 sahne karesi = 472 gerçek renderer ekranı; 118 satır, 117 hata bildirmedi, 1 RED. 800 dost/740 rakip, orta koridor, kontrollü 2D idle/iki yürüyüş/darbe karesi. Doğal maç, WebGL, gerçek normal/özel atak veya tam animasyon kabulü değil. Altı montaj yerelde gözle incelendi; 16 aday gerçek ölçekte ve 2x yakınlaştırmada ayrıca karşılaştırıldı.
## Yeniden çizim önceliği (görsel değerlendirme)
1. afn_gece_yirticisi — yüz, mor yele ve dört bacak kenarları bulanık; eklem ayrımı.
2. afn_kok_titani — yüz, pençe ve kabuk zemine karışıyor; büyük ölçekte çamurlaşma.
3. afn_toprak_yarici — baş, ön pençeler ve gövde sınırı belirsiz.
4. afn_kehribar_sovalye — küçük ölçekte yüz, bacaklar ve silah okunmuyor.
5. afn_sicrayan_kocbasi — gövde, bacak ve kıvrımlı boynuz kenarları bulanık.
6. af37_ates_elementali — tek sıcak renk, gövde/kol ayrımı zayıf.
7. af37_buz_elementali — tek mavi renk, uzuvlar ve buz plakaları belirsiz.
8. afn_zincir_kiran — koyu metal ve zincir ayrıntıları sıkışık, kenarlar yumuşak.
## İkinci öncelik: kontrast ve okunurluk
- afn_kirik_kuklaci: ince kollar ve pelerin zemine karışıyor.
- afn_kirik_saat_efendisi: ince dişli/halka detayları, soluk mor-kahve.
- afn_donuk_mizrakci: ince yatay mızrak saha çizgisiyle birleşiyor.
- afn_kapi_ustasi: gri-kahve gövde/kalkan düşük kontrast.
- af37_iskelet_savasci: ince kemik silüeti zeminde kayboluyor.
- af37_iskelet_kalkanli: koyu kemik/zırh ayrımı zayıf.
- af37_tas_devi: kahverengi zeminle benzer değer; önceki 2.5D aday korunarak karşılaştırılacak.
- af37_orman_ruhu: kahverengi kabuk/ayaklar zeminde düşük kontrast.
- Kalan 43 için bu dört pozda yeni gövdeye ihtiyaç kesinleştirilmedi; tam hareket veya kalite onayı değildir.
## Ayrı RED — Gölge Suikastçı
- af37_golge_suikastci dostta idle/4, walk/2, walk/4, walk/6; şeffaflaşma var fakat _vis mevcut. Rakipte ilk idle/4 görünür; walk5/11/hurt _vis null, atlas kaydı idle/4 olarak kalıyor, oyun x .52→.43576 ilerliyor. Bu üç sahnede karakter görünmüyor. Tasarlanmış gizlilik mi, yanlış takım filtrelemesi mi, fixture mı olduğu açık; gerçek hedef ve beceri koşuluyla karşılaştırmadan mekanik değiştirme.
## Kök neden adayı ve koruma
- Bazı AFNewMinions atlas çizimlerinde büyük ölçek/az ayrıntı, stok iskeletlerde düşük renk/değer ayrımı. Kaynak kare çözünürlük, atlas örnekleme ve gerçek cihaz karşılaştırması yapılmadan tüm bulanıklığı tek nedene bağlama.
- Ateş Elementali için yeni ImageGen konsepti çizildi; henüz GitHub binary/rig yok. Lav Golemi zaten benzer kömür-lav görünümünde: iki kartın silüetleri ayrılmadan kabul etme.
- İlk çizimleri sırayla özgün şeffaf varlığa dönüştür, atlas/rig ve gerçek hareket testine bağla; önce/sonra iki yön ve doğal saldırı; geçmeyen aday üretime alınmaz. Hasar, menzil, hız, boy, ekonomi, HUD, mezar taşı, ana dal ve Play korunur.
