# Faz 28 — Claude FBX/ayak kilidi: FL1 (atlas minyonları)

Taban: birleşik 326 `3becfe97…` + Astra aa5259e (`3983bbaf…`). Çıktı `0ba991f9…`. Uygulama: `python3 apply.py <taban> <çıktı>` (hash kapılı, ters dönüş bayt eşit).
Yalnız çizim: birim x, hız, hedef, hasar, saldırı zamanı, kayıt, P2, mezar değişmez. 112 betik syntax PASS.

## Ayrım (59 minyon, yeni tabanda)
- 33 af37 kemik rig (AF321, 2 kemikli bacak IK, mesafeyle faz): GL'de basan ayak kilitli (medyan oran 0–0,3). Değişmedi. 2D `skin2D` yedeği 48 ms önbellek nedeniyle kayar; yalnız WebGL'siz/yazılımsal GL cihazda — ayrı kayıt, Astra motor alanı.
- 9 yeni ayrı atlas (A04 Kehribar, A05 Koçbaşı, A06/A07 Elementaller, A08 Zincir, A09 Kuklacı, A11 Donuk, A12 Kapı) + A13–A15: başka ajanların taze görsel işi, dokunulmadı.
- Ortak atlas yolu (`AFNewMinions.draw`): kök neden — `geometry.stride` sanattaki basan ayak hareketinden ~%30–85 uzun ve x biriminde (çözünürlüğe bağlı); 8 karenin çoğu ikişer aynı, kare tutulurken sprite süzülür.

## FL1
- DISTANCE-STRIDE: faz ekran pikseli / (E × px/height); E = atlastan ölçülen basan taban geri kayması toplamı.
- FOOT-LOCK: kare tutulurken sprite, ölçülen kare tablosuna göre geri kaydırılır (λ=1).
- INERTIAL-BLEND: kare/durum değişimindeki sıçrama 50 ms üstel sönümle taşınır (ağırlık aktarımı).
- Gece Yırtıcısı 32 kare pençe: döngü 48 → 26 atlas px (ölçülen).
- Kapsam: Gölge Suikastçı, Ayaz Kalkanlısı, Buz Zurnacısı, Fırtına Bağlayıcı, Kar Fenercisi, Kutup Kırıcısı, Mantar Davulcusu, Ocak Dövücüsü, Sedef Pervane, Toprak Yarıcı + Gece Yırtıcısı.
- Alize Bıçaklı yalnız DISTANCE-STRIDE (kilit kapalı): pencere 0,82 → 0,26, net kayma 0,79 → 0,56.
- Dışarıda: uçan Kırık Saat Efendisi, tekerlekli El Arabalı Topçu, A02 Kök Titanı; Kırağı ve Bulut Dalgıcı (kazanç yok, değişmedi).

## Test (GL üretim yolu, 800×360, tek birim gerçek tick)
| Tür | kare kilidi önce→sonra | medyan kayma oranı |
|---|---|---|
| Fırtına Bağlayıcı (iki ayaklı) | %0 → %45 | 1,05 → 0,42 |
| Gece Yırtıcısı (dört ayaklı) | %0 → %69 | 0,45 → 0,15 (pencere 0,48 → 0,15) |
| Kırık Saat Efendisi (uçan) | değişmedi | değişmedi |
| Kılıçlı Asker (rig, kontrol) | değişmedi | değişmedi |
Diğer 9 türde kare kilidi %0–5 → %23–69. Kalabalık 24 birim 20 sn 740/800: hata 0, derinlik 0, saldırı 405→407/404→408. Doğal maç 31,5 sn hata 0. Görsel: dünya sabit ayak şeritleri ve savaş karesi özel Drive'da.
Açık: fiziksel cihaz, A04–A15 atlasları (sahipleriyle), rig 2D yedeği.
