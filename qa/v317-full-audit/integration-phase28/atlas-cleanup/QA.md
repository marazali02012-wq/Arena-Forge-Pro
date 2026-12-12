# Eski atlas temizliği — A12 sonrası (12.12.2026)

Kullanıcı talimatı: "Eskileri sil dosya şişirme". Yeni minyon animasyonları doğrulandıktan sonra eski, artık gereksiz hareket atlasları adaydan çıkarılır. Yeni ve eski hareket atlaslarını sırf arşiv amacıyla aynı oyun HTML'sinde tutma. Portre, halen kullanılan ölüm/mezar, önizleme ve yükleme yedeklerini işlevsiz bırakma. Geri dönüş arşivi oyun paketinden ayrı tutulur. Her sonraki minyonda kullanım denetimi, boyut öncesi/sonrası ve regresyon zorunlu.

- A12 girdi: cb4dcd8010ebca2795aa4ef6e18a79b9c5a8a3981a20fc1d2d1feed7914781b8.
- Temizlenmiş QA çıktı: e3c89f1c24aca5f65c858436955117af2a8785202ca4911253ac8c1954922627.
- A04, A05, A08–A12 için 21 eski walk/attack/hurt sayfası ve eski Koçbaşı bulk atlası çıkarıldı; toplam 22. Eski idle/death, kart portreleri, mezar taşları ve diğer türler korundu. A01–A03 ve A06–A07 eski fallback kayıtları bu tur silinmedi. Geri dönüş bayt eş, değişiklik yalnız af_new_minions.js bölümünde.
- Boyut: 116.054.468 → 112.803.977 bayt. Kazanç 3.250.491 bayt (~%2,80). APK/AAB sıkıştırılmış boyutu ve cihaz belleği ölçülmedi.
- Tam dokulu Chromium/Canvas: 7 minyon normal/yürüyüş, A12 portal ölüm ve onarım; 9 kontrollü senaryo, 1228/1228 motor adımı, 27/27 örnek canlı/önizleme/ölüm raster kontrolü eş. Sonuç JSON dosyaları bayt eş. JS/motor hatası yok. Tüm özel yetenek kombinasyonları, tam doğal maç, soğuk yükleme ve sıra dışı boss fallback, WebGL, fiziksel Android ve canlı PvP bu tur ayrı doğrulanmadı.
- Kullanım: python atlas-cleanup/prune.py A12.html A12-clean.html report.json. Girdi hash kapısı ve ters yama doğrulaması mevcut. Yeni A13 çalışmasında temizlenmiş QA çıktı esas alınsın; önceki A12 kurucusu ve yedekler değiştirilmesin.
- Özel Drive Faz 28 / 04: Eski_Atlas_Temizlik_QA.zip, 9.166.413 bayt, SHA256 19c8481e51e2d128d607826d32eb5ea75698d556c9dbf060581e73283a73ce2e. Kurucu, test kodu, iki iz, 18 ekran ve rapor içerir; Drive metadata eşleşti.
- Ana dal, Android üretim HTML, canlı ve Play değişmedi.
