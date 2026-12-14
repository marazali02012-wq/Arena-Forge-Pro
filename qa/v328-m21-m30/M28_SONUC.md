# M28 Lav Golemi · deri yırtılması onarımı (V328 · Ajan 3 · 14.12.2026)

Rehber: Oyun Geliştirme Yöntemleri R1.2 (RIG-PIPELINE, FRAME-AUDIT, COMBAT-LAB, ASSET-GATE). Giriş R4
`c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743`, aday HTML
`be885027566fec27ef263c7976181cc55e9737848127758a2f0023c7801eda05` (121.576.729 B, özel, depoda yok).

## Puan
- Önce 7/10: sanat ve renk iyi, ama saldırı ve özel saldırıda sol yumruktan sarkan koyu şeritler, sağ yumruktan sağ
  dize uzanan lastik gibi bant, kasıkta gerilen deri.
- Sonra 9/10: şeritler ve bant yok; yumruklar tek parça hareket ediyor. Kalan: kasıkta 5–7 kat gerilen birkaç küçük
  üçgen (ekranda fark edilmiyor) ve taramanın R4'te de verdiği `sink-13/14` ölçümü (ayak gölge üstünde görünüyor;
  bu yama dokunmadı, değeri aynı).

## Kök neden (tarayıcıda deri ağı ölçümü)
Probe her karede her üçgenin dinlenme ve pozdaki kenar oranını ölçtü; en çok gerilen üçgenlerin köşe ağırlıkları:
- Yumruk alt ve dış kenarı köşeleri (sol y196–204, sağ x200–212) `weightsAt` içinde ROOT veya karşı baldıra bağlı;
  yumruk kalkınca bu köşeler gövdede kalıyor (gerilme medyanın 12–17 katı).
- Sağ uyluğun dış kenarı (x166–176) ön kol bandına düşüyor; kol kalkınca uyluk parçası kolla gidiyordu.
- İki bacak arasındaki köşeler sol ve sağ baldıra karışık bağlı; bacak-bacak hücreleri ağın kopma mantığına girmiyor
  (10 kat gerilme, 432 karenin 427'sinde).

## Yama `m28_lav_skin.py` (yalnız bu rig, opt-in `afFist` ve `afArmCut`)
1. Boyalı yumruk diskleri `[[72,178,24],[190,178,24]]` ön kol kemiğine bağlanır; bacak segmentine 0,8·lr'den yakın
   pikseller hariç.
2. Pelvis altında sol kol x>99, sağ kol x<176 pikselleri kola bağlanmaz (boyalı uyluk).
3. Bir köşe kolu bacakla veya iki bacağı birbiriyle karıştırmaz; baskın taraf alır.
4. Bacak-bacak hücreleri ve pelvis altında kolu gövdeye bağlayan hücreler kopma mantığına girer; kopan hücrenin
   köşeleri hücre merkezinin baskın kemiğine tam bağlanır.
Eklem noktaları, poz, efekt çıkış noktası, atlas, statlar, hasar, menzil, zamanlama değişmez. Ters yama girişi bayt
bayt geri verir.

## Testler (tohumlu, gerçek `tick` döngüsü, 240 savaş + 30 sersemleme adımı + ölüm/mezar, dost ve düşman)
| Ölçüm | 800×360 | 740×360 |
|---|---|---|
| Mekanik fark (durum, x, HP, zaman; 308 satır) | 0 | 0 |
| Olaylar (isabet, özel, çağırma) ve ölüm anı | aynı | aynı |
| M21–M27, M29, M30 piksel özeti | 308/308 aynı (her biri) | aynı |
| Sayfa/tick hatası | 0 | 0 |
| 3 katından çok gerilen üçgen (800) | 178 → 109 | |
| Gerilme puanı (kare × kat, 800) | 105.734 → 25.473 (−76 %) | |
| 8 katından çok gerilme olayı (800) | 5.863 → 311 (−95 %) | |
Çizim maliyeti: üçgen sayısı aynı (3.152), köşe 1.825 → 1.889 (+64, %3,5; kopan hücrelerin kendi köşeleri).
Cihaz (telefon) testi yapılmadı.

## Kanıt
`/mnt/project-files/v328/evidence/M21-M30/M28/`: `M28-800-once-sonra.gif`, `M28-740-once-sonra.gif` (120 kare yan
yana), `M28-800/740-anahtar-kareler.png`, `*-heat-*.png` deri ısı haritası, `*-scene.png` sahne, `*-ally.png` kare tablosu.
