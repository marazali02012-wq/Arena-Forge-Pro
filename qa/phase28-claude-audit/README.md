# Faz 28 — Claude bağımsız sistem denetimi (RC1.4b 3.60.326)

Aday: paket `256d9a5709ea529af7c95d904d97996a0ab00a7f81d29d3379d3d83d57fac0b6`. Bütün çalıştırmalar yerel Chromium, ağ kapalı, misafir profil.
Kod değiştirilmedi: aşağıdaki taramaların hiçbiri gerçek oyun hatası göstermedi. Özel HTML ve ekran görüntüleri depoya konmadı.

| Alan | Araç | Sonuç |
|---|---|---|
| Sandık (Basit/Usta/Delüks), Pass/Kupa Yolu, etkinlik ödülü | `qa/v310/chest-flow.cjs`, `pass-road.cjs`, `event-rewards.cjs` (740) | 5/5 geçti |
| Dokuz mod, yerleşik `afp296Audit` (NaN, ters bakış, yanlış koridor, takılma, görünmez, temizlenmeyen ölü) | `nine.cjs` + `__AFP296Issues` toplama; 800, 740 düşük grafik, 740 seviye 1 | 27/27 maç bitti, 0 sorun |
| Görünmez minyon (canlı, sahada, hiç çizilmeyen) | `vis.cjs`; doğal 60 sn, 36 birim kalabalık, 59 türün hepsi 118 birim | 0; tek kayıt Kül Mandası yutması (kasıtlı, 4 sn) |
| Yetenek hazırken kullanmama | `stall.cjs` NAT | Kılıçlı Asker ortak şartlı, İskelet Savaşçı yalnız ölümde: tasarım |
| Ardışık maç sızıntısı | `leak.cjs` 6 maç, GC sonrası | JS heap 70,4–70,6 MB, DOM/dinleyici/canvas sabit |
| Çizim belleği | `canv.cjs` | canvas ~55 MB, çözülmüş resim 198 MB; 2. maçta artış yok |
| Sürüm geçişi A15 → 326 | `mig.cjs` | kayıp alan 0, iki tarafta hata 0. Okçu→Muhafız dönüşümü eski `formation` alanında Muhafız'ı düşürüyor; deste `preparedDeckTypes`ten geldiği için oyuncu etkisi yok, değiştirilmedi |

Bayrak ve Gökyüzü zaferinin sandık vermemesi `af36IsCustom` tasarımıdır; Yankı kendi sayacını (`afpEchoV1.wins`) tutar.
Açık: fiziksel düşük Android RAM/FPS, gerçek Google girişi, imza/Play. Kolosus dört istemci sunucu kaydı Astra'da 4/4.

Kullanım: `NAT=1 node stall.cjs <html> <out.json> 24 60000 <seed> 740`, `node vis.cjs <html> <out.json> 25000 5 800 118` (`ROSTER=` ile tür listesi), `node leak.cjs <html> <out.json> 6 25000 740`, `node mig.cjs <eski.html> <yeni.html> <out.json>`, `node canv.cjs <html> <out.json> 40000 740`.
