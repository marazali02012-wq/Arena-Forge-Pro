# B07 · HD/atak bitmap yaşam döngüsü kapsama tablosu

Aday e09696b8… üzerinde kaynak denetimi. Bu tablo oyun içinde test edilmiş olanı yalnız kaynak incelemesinden ayırır.

| Geçiş | Kod yolu | Beklenen sahiplik | Durum |
|---|---|---|---|
| Doruk sonuç → Tekrar Oyna | AF39.replay, PvE | Saldırı bitmap'i kapanır; HD etkin tekrar oyun için kaynağı korur, oynarken eski tür 20 sn sonra ayıklanır | 800 yerel doğal iki maç ve gerçek düğme |
| Doruk sonuç → DEVAM → mod | afqvGoToMode → #again | İki önbellek de temizlenir | 800 eski 12 MiB HD açık; aday 800 16→0, 740 14→0 MiB |
| Mod → tekrar SAVAŞ | modu gerçekten aç → görünür başlat | Görsel aynı boyutta yeniden üretilir | 800 yerel, yeni HD hazırlığı; 740 kısa örnekte HD yakalanmadı |
| Canlı yerel maç → Çıkış → Evet | af274ExitBattle | İki önbellek temizlenir | 800 yerel, yeni 4→0 MiB HD; 740 tekrar testi açık |
| Örümcek Akını özel sonuç dönüşü | afqvGoToMode → #afpBossRaidReturn → host.openRaidScreen | Normal #again yolunu atlar; açık HD ve saldırı sahipliğini ölç | Gerçek yerel test sırada |
| Solo Kolosus özel sonuç dönüşü | #afpColossusReturnV36074 → özel mod | Normal #again yolunu atlayabilen ayrı kod | Kaynak denetlendi; gerçek özel düğme açık |
| Yankı özel sonuç dönüşü | #again yakalayıcısı → echoCloseResult veya afqvGoToMode | Doğrudan mod ile eski düğme ayrı test | Kaynak denetlendi; gerçek rotalar açık |
| Gerçek çevrim içi sonuç / yeniden eşleşme | AF39.replay çevrim içi dalı, ayrı kuyruk | Bitmiş savaş görselleri yeni kuyruğu tutmamalı; kopma ve pause aynı değil | Kaynak denetlendi; canlı iki hesap/kopma olmadan kabul yok |
| Pause, arka plan ve geri gel | visibilitychange → pause/çizim | Maç sürüyorsa kalite düşürme ve canlı önbelleği yanlışlıkla kapatma yok | Kaynak denetlendi; fiziksel cihaz/arka plan ayrı |
| WebGL kaybı ve geri dönüş | webglcontextlost/restore | GPU bağlamı ile HD görüntü sahipliği farklı | Kaynak ayrı; fiziksel cihaz kabulü açık |

Yayına hazır veya RAM kapandı iddiası yok. RSS/PSS, gerçek C55 ve bu tablonun açık rotaları ayrı doğrulanmalı.
