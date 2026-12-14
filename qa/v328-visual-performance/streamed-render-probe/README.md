# V328 · akışlı 50 minyon çizim yükü, 800×360

Bu düzenek özel R4 HTML'sini (`c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743`) yerelde yalnız 127.0.0.1 üzerinden sunar. İzlemeli 121.578.434 B belge SHA-256 `5402af41f0a1939b6e669600548507c6673fc6d3c68106d9dd41940fd2894233` eski tanıyla aynı; Python iki tam belge kopyası tutmaz. `--check` tarayıcısız doğrulama. Çalıştırırken `--chrome` ile doğrulanmış yerel Chromium yolunu, `TMPDIR` olarak çalışma alanında ayrı dizin, çıktı olarak yeni özel dizin ver. UI üzerinden çevrimdışı Doruk ısınması, sonra aktör kopyaları ile **yalnız çizim**: tam maç, gerçek mobil cihaz, WebGL veya çevrimiçi test değil. Kılavuzdaki eski kod yorumları (ör. iki yeniden açılış) bu çalıştırmaların sonucu değildir.

| Örnek | Kare aralığı sayısı | Canvas p95 | rAF p95 / maks. | Renderer PSS tepe |
|---|---:|---:|---:|---:|
| 30 aktör, 30 sn, 9 şablon | 1.790 | 3,1 ms | 16,7 / 33,4 ms | 752,8 MiB |
| 50 aktör, 30 sn, 8 şablon | 1.770 | 5,0 ms | 16,8 / 83,3 ms | 1.168,4 MiB |
| 50 aktör, 120 sn, 8 şablon | 7.179 | 4,4 ms | 16,7 / 233,3 ms | 1.048,7 MiB |

Üçü de ayrı tarayıcı, çıkış 0, çizim/tick hatası 0. 120 sn koşusu kümülatif 30/60/120 sn Canvas p95: 4,4/4,3/4,4 ms. Renderer PSS yüke girişte 697,3; ilk 30 sn sonu 811,6; 60 sn sonu 802,5; son/tepe 1.048,7 MiB. CDP JS kullanılan öbek 96,3→103,5 MiB. PSS artışı tek başına sızıntı kanıtı değil; cgroup olayları gözlenemedi. Ölçüm aracı ebeveyn RSS tepe ≈56 MiB; bu sayı tarayıcı RAM'i değildir. Kısa testler farklı doğal şablon kadrosu ile ısındı; yoğunluğu tek değişken olarak izole etmez. Eski çöküş tekrarlanmadı ama neden bulunmadı; araç ve temp konumu birlikte değişti. Sonraki iş: sabit şablonla render parçalarını ayır ve 233 ms kareyi native izde ölç; C55'te ayrıca gerçek maç testi.

Özel ham SHA-256, sırasıyla `311e904a167821d4358e460bf2e6f047cbfbafe71f406a7504c112a8eb740623`, `dc2431889fd9f1407e901ad927b112a22e0d20ff8ec6657f52e9cf5b3cb3f25c`, `bca93a4616689475ab6307b899ea232e63f2dfe5038f72e487f00053fbf5eaf5`. 120 sn harici ölçüm `f5f584ff9df4e5b3de1ee189cfc4b0f8059b1390c573af36afa8ec95afbe6466`. Oyun/paket/canlı/Play değişmedi. Hiçbir oyun görseli veya kaydı repoya eklenmedi.
