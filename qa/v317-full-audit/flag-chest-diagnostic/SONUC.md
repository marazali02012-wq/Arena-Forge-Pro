# Bayrak sandığı: maç ödülü değil, ana üs rehberi

[İlk koşu 48280157729](https://github.com/marazali02012-wq/Arena-Forge-Pro/actions/runs/48280157729): çevrimdışı Arena 740/800 iki zafer, +275 kredi/+2 mod madalyası ve bir sandık, iki yeniden açılışta aynı; iki arşiv SHA256/CRC doğrulandı. Sv20 test destesi. Bayrak ilk iki işte yalnız sandık alanının 0→1 değişmesi nedeniyle RED.

[Ayırıcı koşu 48290113234](https://github.com/marazali02012-wq/Arena-Forge-Pro/actions/runs/48290113234), exact `591a4bb8d0caa207abd48b1bb4871dca928bd3b1e6a84d6ac919286e48b94b7b`. Chromium 740/800, iki arşiv 16276084354 ve 16278130085 SHA256/CRC. Oyun kodu değişmedi.

- Maçsız misafir ve yeniden açılış: sandık yok, rehber başlamamış.
- Doğal Bayrak zaferi: tek zafer, +260 kredi ve +2 Sancak Madalyası. Sonuç ekranında iki ölçümde sandık yok.
- Gerçek Devam: ana üs değil, Sancak Hâkimiyeti menüsü açılır; sandık hâlâ yok.
- İlk ana üs açılışı: rehber 1/4 ve RAM/kayıtta aynı tek `afguide-*` kimliği. İkinci açılışta kimlik ve maç ödülleri aynı; tekrarlama yok.

CI RED olarak kalır: eski test bütün alanların maç ekranı ile aynı kalmasını, ayırıcı test Devam düğmesinin doğrudan ana üsse gitmesini bekliyordu. Kaydedilen ardışık durumlar [JSON](KANIT.json) ve [gerçek ekranlarda](BAYRAK-VE-REHBER.webp) ayrıca doğrulandı. Ayrı başlangıç sandığı var; Bayrak maç ödülü kaybı veya ikinci ödeme gözlenmedi. Fiziksel cihaz, çevrim içi ve diğer modların güncel aday kabulü ayrı.
