# A08/G10/A09 — aynı savaşta üç etki doğrulaması

Exact altılı `0be1f941d3a0b38c77e9f0865f9e782530087061f9527f5baeee6029da8e2bd4` ve exact yedili `d159429acc5be36a690835a61e3078fb202228d044fbcb36a0536284ba33daa8`. [A09 ayrı geniş kontrol](../RAPOR.md). Gerçek Arena motorunun aynı kapalı ağ savaşı içinde üç koridorda kanca, kukla çekişi ve Altın Nöbet çalıştırıldı; koşullar kontrollü olduğu için **doğal çevrimiçi maç değil**. 740 dost, 800 rakip, her birinde canlı ve kuklacının gerçek stun yoluyla kesilmesi. 4×100 = 400 eş mekanik adım; HP/X/portal/RNG, kalkan/çekiş/sersemleme kayıtları birebir.

- Canlı iki vakada her sürümde **7’şer ortak karede** kanca + kukla + altın flaş gerçek draw işareti aynı adımda; hook+puppet 22, gold+hook 7, gold+puppet 10. Sabit gerçek sonuç: kanca hedefi 27 HP kayıp; kukla hedefinin HP’si aynı, .063 yer değiştirme; kalkan emme üst değeri 360. Bu sayıların hiçbiri yeni denge önerisi değil.
- Kesilen iki vakada üçlü aynı kare yok (0→0). Önceden kalan kukla + kanca örtüşmesi 14→4; kesilme öncesi 4 geçerli kare korunur, sonraki sahte kukla izi 0. G10 + A08 ortak kare 7→7, etkileri/işaretleri aynı. kukla hedefi yer değiştirmedi. Sahte pozitif üretmek için sonuç veya hasar enjekte edilmedi.
- 2×2 kontrollü düzenek, spor zamanı gerçek cihazdan ölçülmedi; diğer taraf/koridor eşleşmeleri, canlı/GL, fiziksel telefon ve A01 dışarıda. Yedili oyuna veya yayına geçirilmedi.

## A07 ayrı statik aday değerlendirmesi

[4 scope hunks](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/804dfa3f5c394bf2d10b47cd40ad327120354b19) exact V320’de `1f31e9cb…` çıktı yeniden doğrulandı, yedilinin dört kaynak ankrajı teker ve yeni ankrajlar yok. Bellekte deneme ileri SHA `d11e751e030f34e298fce31c5a74a70c3fd7b0ff4928e6bf8cadba4d478678f6`; iki yönde geri dönüş birebir. Yedilideki ortak `afp298Emit` giriş fonksiyonu stok ile birebir, değişiklik yalnız Buz Elementali kart+23 numaralı atlas+impact koşuluna girer; `impact(u,c)` motordan mevcut cast nesnesini alır. Paylaşılan çizici içindeki başka davranışlar için bu statik kontrol yeterli değil. Sekizli çalışma adayı dosyası yazılmadı/kurulmadı, koşu ve ürün entegrasyonu yok.
