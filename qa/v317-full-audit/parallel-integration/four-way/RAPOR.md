# Dört V320 yaması, izole uyum kapısı

V320 585578e4… → G01+G12v2 b8ed4852… → peer 6fa10169… → G18 866ca6b6d535eb203047b46f1b79b0dc05895fbb500a4e681e266f16ff51f249. Beş G18 kaynak çıpası tekil ve geri dönüş exact; önceki üç yamanın ters doğrulamaları önceki QA dal kayıtlarında. Yama hatayı izole etme amaçlı; üretim HTML'si değiştirilmedi.

- **G01 Canvas** (12 × 110): 1.320 mekanik iz eşit, +7,137–7,732 CSS px. İlk araç çağrısı CHROMIUM ortam değişkeni eksik (çalışmadı); düzeltilen kuru değil gerçek tekrar geçerli. G02 eski sorun kapanmadı.
- **G12 gerçek DOM + Canvas QA yoğun panel**: 740/800, 128 mekanik adım eşit, 82 gerçek çakışma → 0 ve eksik etiket yok. İzole V2’nin ölçülen kutuları aynı.
- **G18 gerçek Canvas**: 740/800, 12 vaka, 204 konum probu eşit, 8 katman hareketi, 2 sürüklemesiz kontrol, 4 gerçek bırakma; yasal alt koridor ve 2 enerji tek kez aynı. [Kareler](G18.webp). Yazılımsal WebGL’de Canvas geri dönüşü, WebGL kabulü değil.
- **Karanlık Geçit**: iki ayrı gerçek Chromium 740/800, yerel yetkilendirme/loopback sunucusu. Bot yok; doğal maç 87,83 sn; 20/20 geçerli kart, koltuk 1/2 18/19 çekiş, aynı takım galip, kupa 80/125, birer fiş. 4/4 yeniden yükleme sonucu korundu, 0 JS hatası. Bunlar canlı hesap, bulut kayıt veya diğer sekiz mod kanıtı değil.

G03, G15, Gizli Bölge/diğer mod ve FBX görsel yamaları bu HTML'ye dahil edilmedi. Sonraki kapılar: G18+G12 aynı anda kalabalık gerçek oyun ekranı, diğer modlar, doğal WebGL ve fiziksel Android. Sürüm yayınlamak, AAB üretmek veya ana çalışma dalına ürün HTML'si taşımak bu testlerin parçası değildir.
