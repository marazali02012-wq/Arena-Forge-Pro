# M13 — Katmanlı iki el tutuş kapısı
Bu klasör **çizim değildir**. Kaynak 93470ce5… animasyonunun omuz ve balta ekseninden türetilen uygulanabilir çizim koordinatları ve hata kapısıdır. Oyun koduna, mevcut çizime veya hasara dokunulmadı.

- `guide.svg`: 740×360 ve 800×360 boyutlarda, iki bakışta özel saldırı ortası örneği.
- `pass.json`: 48 örnek. 2 boyut × 2 yön × duruş/hazırlık/hamle/toparlanma × üç zaman noktası. CSS koordinatlarıdır (ekran soldan ve üstten, piksel). Orta koridor referansı; koridor yüksekliği veya Android doğrulaması değildir.
- Sol/sağ yön aynasında ekrandaki sıraya göre katman değiştirme: etiketler anatomik olarak aynı uzvu izler. Ayrı şeffaf plakalar, arkadan öne: gövde → uzak ön kol → uzak avuç → yakın ön kol → yakın avuç → balta → uzak kavrayan parmaklar → yakın kavrayan parmaklar. Balta başı, tam sap ve gizlenen avuç içi özgün ek çizim gerektirir; eski pikselleri maskeleyerek tamamlanmış sayma.
- Sap koordinatı, dipten 0, uzak soket 16, yakın soket 46, başa doğru uç 88 rig birimi; soket aralığı 30. Bir uzatma ya da hasar ayarı değil, değişmez çizim kılavuzudur. Kol uzunlukları kaynak omuz/dirsek/bilek noktalarından gelir.
- Geometri çalıştır: `python gate.py --fixture` veya `python gate.py yeni-koordinatlar.json`. `python gate.py --emit` geçer sentetik örnek verir. Çıktı bilerek `artAccepted: false` tutar. Gerçek katman alfası, doğal ara kareler, yüz kapanması, baltanın el/ön kolla karışmaması ve Android maç görünümü ayrıca görüntüyle doğrulanmalı.
- Kaynak projeksiyonu için depo çalışma dizininden `bash v328-next-m13/stream.sh | node v328-next-three-cues/compose.cjs --emit | node v328-m13-layer-gate/project.cjs`. Projeksiyon yerel M13 kaynak atlas/metaverisini okur; bunlar bu teslimatın parçası değildir.
