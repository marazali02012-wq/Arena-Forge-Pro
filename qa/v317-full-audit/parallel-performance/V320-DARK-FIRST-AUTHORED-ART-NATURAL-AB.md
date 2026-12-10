# V320 — Karanlık Geçit ilk boss resmi: doğal saatli aday A/B
**Durum:** Yerel Canvas kabulü 2/2 aday ve 2/2 stok hata tekrarı. Sadece performans dalında isteğe bağlı, geri alınabilir QA yaması. Ana çalışma dalına, gerçek Android paketine, sanat dosyalarına, canlıya veya Play'e alınmadı.

Stok `585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777`; bağımsız aday `73a997fb1a114324790cf45c6dbc6a55eb4bb1772a602bd4683f81e679abd07b`. +275 bayt, tek beklenen kaynak eşleşmesi, ters işlem birebir stok SHA'yı döndürür. Karanlık Geçit'in gerçekleşmiş yerel düellosunda, `af263DuelBossDef` tarafından seçilmiş bossun mevcut idle atlasını bir maçta bir kez `af263BossImg` ile erkenden ister. Yeni sprite/dosya yok; global boss hazırlığı, `af36ForceBoss` koşulu, bekleme veya doğum saati değişmez. Online, eğitim ve kılık değiştirilmiş modları mevcut `af263DuelBossDef` zaten dışarıda bırakır. Bekleme kilidi yok; atlas decode bozulursa bu yama onu garanti etmez.

Chromium 142, seri Canvas oturumları, ağ kapalı. Gerçek `AFPDarkPass.start` (yerel misafir açılış fixture'ı); gerçek kart sürüklemeleri, motor saati değişmedi, zorla spawn yok. İlk savaş turu Küllerin Hükümdarı seçildi. İlk boss Canvas karesi, doğru kaynaktan doku çizimi, dış golem ve spawn okumaları ayrı izlendi.

| Koşu | Motor doğum saati | Tetik / rakip portal HP | İlk gerçek boss karesi |
| --- | ---: | --- | --- |
| 740×360 stok | 38,920 sn | Portal / 0 | Yanlış golem, 1 kare; doğru atlas +78,0 ms |
| 740×360 aday | 39,931 sn | Portal / 0 | Doğru Küllerin idle atlası, 0 yanlış kare |
| 800×360 stok | 45,010 sn | Zaman / 23.270 | Yanlış golem, 1 kare; doğru atlas +62,6 ms |
| 800×360 aday | 45,003 sn | Zaman / 14.270 | Doğru Küllerin idle atlası, 0 yanlış kare |

Dört koşuda tek boss, aynı mantıksal kimlik/HP 118/atak 15/hız −0,0775/periyot 1,35. Kart oyununun doğal farkı olarak koridor ve portal canı birebir aynı değil. Aday atlası 0,65 motor saniyesi dolayında hazır; ilk gerçek doğru çizim stock `AFP263BossArt` ile tam src eşitliği gösterdi. İlk karede Canvas'da doğru idle atlası var (mesh hazır demek değil). Dört gerçek ilk Canvas karesi gözle karşılaştırıldı. 740'ın ilk koşucusu yalnız 45 saniye tetik saydığı için, gerçek portal-tetik kareleri alındıktan sonra çıkmıştı; hata satırından ham ölçüm ve Canvas korunup düzeltilmiş 800 kapısında koşullar ayrı sayıldı. Eylemsiz ilk deneme boss öncesi bitmişti ve kabul sayılmadı. Küçük birim sınaması inactive/diğer mod/uygunsuz anahtar, bir maçta tek istek ve mevcut tick zincirinin devamını doğruladı.

**Açık:** Uçurum Ejderi ve Boşluk İmparatoru atlasları doğrulanabilir kaynak baytları olarak mevcut ama doğal savaş rotasyonları çalıştırılmadı. Chrome83 fiziksel/emülatör kabulü, düşük hızlı decode ve gerçek kullanıcı donanımı açık. Bu sadece ilk rota için görsel düzeltme adayı, boot performans iyileştirmesi veya yayın onayı değildir. Global ön hazırlama HOLD kalır.

- [Uygula/geri al aracı](apply-v320-dark-idle-warm.py) · [Doğal koşucu](probe-v320-dark-idle-warm-natural.py).
- [740 stok](v320-dark-natural-740-portal-stock.json) · [740 aday](v320-dark-natural-740-portal-candidate.json) · [800 stok](v320-dark-natural-800-stock.json) · [800 aday](v320-dark-natural-800-candidate.json).
- [Özel Drive ZIP: 4 gerçek ilk kare, ham kayıtlar, QA kodu](https://drive.google.com/file/d/1gTnQ62bCmt9aARxhLFylivwnkSEJHtRP/view), 6.091.013 B, SHA256 `05241d0973f094a12fd23df88c7aafc87f769e0b246e8c6cb8e14a8279437dcd`; CRC ve owner-only Drive hash doğrulandı.
