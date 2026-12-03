# V310: Reklamsız Arena Forge mağazası ve Google Play

Kullanıcı 03.12.2026’da ödüllü reklamı (05E) iptal etti. AdMob, reklam SDK’sı veya reklam karşılığı sandık hızlandırması eklenmeyecek. Yerine Google Play’in uygulama içi satın alma akışı hazırlanacak; bu kayıt satış yayını değildir.

## Heroic: Magic Duel'den öğrenilenler

- [Oyunun arayüz sanatçısı](https://dreamaze.artstation.com/projects/lVmZYe) mağaza, teklif penceresi ve abonelik ekranını belgeliyor. [Dönemin arayüz çalışması](https://www.behance.net/gallery/82615421/HEROIC-Magic-Duel-UI) elmas/teklif rafını gösteriyor.
- [Topluluk arşivi](https://heroic-magic-duel.fandom.com/wiki/STARTING_THE_GAME): para ile elmas paketleri, süreli teklifler ve aylık kartlar; elmas ile bazı sandık, altın ve etkinlik geçişleri. [Kapanış açıklamasının arşivi](https://heroic-magic-duel.fandom.com/wiki/Eldonian_Sunset) satışların 2023’te kapandığını bildiriyor. Artık çalışan bir Heroic ödeme akışı doğrulanamaz; kesin eski fiyatlar çıkarılmadı. Marka, kod, ürün çizimi veya mağaza ekranı kopyalanmadı.

## Arena Forge ilk katalog

| Ürün | Sabit ürün kimliği | Tür |
| --- | --- | --- |
| Kor Halesi | `afp_hero_skin_ember_v1` | Tek seferlik kahraman kozmetiği |
| Gölge Sureti | `afp_minion_skin_shadow_v1` | Tek seferlik minyon kozmetiği |
| Altın Geçit | `afp_portal_theme_gold_v1` | Tek seferlik portal kozmetiği |

Üç ürünün mevcut kimlikleri korundu. Var olan iki proje görseli ve yeni özgün Altın Geçit WebP’si kullanıldı. Sonraki ürün önerisi: sabit içerikli kozmetik paketi veya portal teması; abonelik ve oyun gücü satan ürünler ilk katalog dışı. Kredi, ücretsiz ilerleme, Kupa Yolu, sandık ve mevcut Sezon Bileti ekonomisi korunur.

## Uygulama ve doğrulama

- Hazır, etkin olmayan [oyun içi önizleme yaması](https://github.com/marazali02012-wq/Arena-Forge-Pro/blob/673b6e2d02dfce6b5e6a336b947e6a31c3db1890/qa/v310/play-magaza-onizleme.patch). Bu dosya GitHub’dadır; oyun HTML’sine uygulama ve alınabilir kozmetikleri gerçek hesapla donatma henüz yayınlanmadı.
- Taban HTML SHA256 `a7b255b92b5cbe92b54bb7213f8061074b0a5d784581ba4a834dc1ad1e26efbf`; yerelde yamalı aday `074f92db28165d7401033594689bf013ede46004f8bb58c16f5646794822da25`. Yerel Chromium: 800×360 ve 740×360 gerçek oyun mağazasında üç görsel, üç doğru kimlik, kapalı tuşlar; hiçbir Android ödeme çağrısı, bakiye, kupa veya kayıt değişikliği yok. Baseline/aday görsel karşılaştırıldı.
- Canlı açılıştan önce [Google Play Billing bağlantısı](https://developer.android.com/google/play/billing/integrate), sunucuda Google ile satın alma doğrulaması, hesaba tek seferlik teslim / geri yükleme / iade senaryoları ve [lisans testçisiyle gerçek Android ödeme penceresi](https://developer.android.com/google/play/billing/test) gerekir. Fiyat Play ürününden gösterilir; burada fiyat belirlenmedi. Hali hazırdaki web hazırlığı açık ödeme değildir. Üretim ödemesi, Play Console ve APK/AAB yayımlama adımları gerçekleştirilmedi.
