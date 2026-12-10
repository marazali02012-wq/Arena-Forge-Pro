# V317 · M02–M04 · Orman Okçusu özel atış hazırlığı

M03 Donduran Ok zaten isabet edip yavaşlatıyordu; normal FBX yürütme kodundaki özel-poz dışlaması, özel atışta eski KayKit CC0 yay gerilimini çizdirmiyordu. Arşivdeki M03 klibinin mevcut V317 örneklerini özel yeteneğin gerçek hazırlık ve salış fazlarına bağladım. Normal poz yolu, kullanılan 2D çizim, hasar, hedef, hız, yer ve bekleme süresi değişmedi. Ham 3D model veya GIF eklenmedi.

- Taban: M01+eski toplu aday `4a4985e618bdc2553c45d2756bb54067e8a066bc392761b9e56062520ae75e63`.
- İzole aday: `7dab89d32344c5fd25ce786825126e145da5fbbd4ad4f1dab20b0f1a79ac161a`. Eski toplu ZIP ve yayın kaynak dosyası değiştirilmedi.
- 740×360 ve 800×360, iki takım ve üç koridor. 12 özel atış, 12 normal atış, 12 hazırlıkta kesme. 2.088 eşli adımda can, yavaşlama, konum, faz, portal, isabet ve salış olayı eşit. Normal kayıtlar birebir. Özel koşuda 13 gerçek hasar; hazırlık kesilince ok olayı ve hasar yok. RED: özel hazırlıkta 0 FBX pozu, salışta yok. GREEN: hazırlanırken 10 poz ve gerçek salışta yay pozu aktif.
- M02 Çelik Siper ve M04 dört ayaklı Bull FBX atlası için 24 ek eşli vaka / 1.200 adım birebir. M02 12, M04 27 kontrollü hasar. İkisinde mevcut özel çizim görüldü; yeni animasyon veya tam gövde onayı değil.
- [Gerçek oyun kareleri](KANIT.webp), [yayı kontrol eden ölçümler](SONUC.json) ve [komşu minyon regresyonu](KOMSU.json).
- **Açık:** V317'nin eski `scout_arrow` çizgisi kapalı; bu yama o çizgiyi veya yeni bir uçuş efektini açmıyor. Donduran Ok'un görünür uçuşu ve yay ucundan çıktığı doğrulanmadı. Kalabalık doğal maç, cihaz, hasar ve mezar kapsamı ayrı. 59 tam FBX sayılmaz.

Yeniden üretim: `python apply-m03-special.py base.html candidate.html`. Chromium yolu `CHROMIUM`; `python verify-special.py base.html red red` beklenen RED, `python verify-special.py candidate.html green green` geçmeli. `python compare.py red green .`. İki aday için `python verify-neighbors.py HTML OUT`, ardından `python compare-neighbors.py neighbors-before/trace.json neighbors/trace.json`. Geri dönüş: yalnız bu yamayı atla; taban baytları değişmedi.
