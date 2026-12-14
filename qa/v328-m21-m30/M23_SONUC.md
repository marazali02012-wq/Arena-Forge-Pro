# V328 · M23 Kehribar Şövalye · saldırıda boy sıçraması (Ajan 3)

**Sonuç: kabul, 8/10 → 9/10.** Yama `m23_kehribar_olcek.py`, giriş R4 `c4170a64…` (M28 adayı `be885027…` üstüne de uygulanır).
Aday HTML (yalnız R4 + M23) `75fb0a6fd57799324c46c406552d3747fcd964dff6a32168fa03d0dba6c529ec`, R4 + M28 + M23 `7018de3a3179d38d30ebb4709f98d6938eab63aa64f9344352b6f32b3c785455` (özel, depoda yok).

## Kök neden
`afA04Draw` her durum sayfasını kendi ilk karesinin boyuna göre `px`'e ölçekliyor. Saldırı sayfasının ilk karesi çömelmiş
bir duruş. Ayakta duran idle ile aynı toplam boya çekilince gövde, zırh ve kılıç yaklaşık 1,3 kat büyük çiziliyor.
Hazırlık (wind-up), vuruş ve vuruş sonrası karelerde şövalye bir anda şişip sonra küçülüyordu. Atlasın kendisi temiz.

## Yama
Yalnız bu çizicide, yalnız saldırı sayfasının pikselleri 0,87 katsayıyla çizilir. 0,80 ve 1,00 ile yan yana denendi:
0,87'de kafa, omuzluk ve kılıç idle ile aynı boyda okunuyor, çömelme alçak kalıyor. Döndürülen üst nokta ve silah ucu
(can çubuğu, hasar yazıları, efektler) R4 ile aynı. Hasar, menzil, zamanlama, isabet, atlas ve diğer minyonlar değişmez.

## Test (tohumlu bot savaşı, 240 dövüş + 30 sersemleme + ölüm adımı)
| Ölçü | 800×360 | 740×360 |
|---|---|---|
| Mekanik fark (durum, x, HP, zaman) | 0/308 | 0/308 |
| Olay sayıları ve ölüm anı | aynı | aynı |
| M21–M22, M24–M30 piksel özeti | 308/308 aynı | 308/308 aynı |
| M23 değişen kare | 81/308 (yalnız saldırı sayfası) | 81/308 |
| Sayfa hatası | 0 | 0 |
| Ortalama saldırı kutusu (yükseklik × genişlik) | 140,6×158,5 → 128,3×143,0 | 140,6×158,6 → 128,3×143,1 |

Çizim maliyeti: çağrı sayısı aynı, saldırı karelerinde hedef alanı ~0,76 kat; kötüleşme yok.
Bayraklar R4 ile aynı (`nospecial`: bu kısa taramada özel yetenek tetiklenmiyor, görsel değil).

## Kalan
Saldırı çizimi idle'dan biraz daha kalın gövdeli; yeni çizim olmadan tam eşitlenemez. Telefon testi yok.

## Kanıt
`/mnt/project-files/v328/evidence/M21-M30/M23/`: `M23-{800,740}-once-sonra.gif`, `M23-{800,740}-anahtar-kareler.png`,
`{800,740}-{once,sonra}-M23-{ally,scene}.png`.
