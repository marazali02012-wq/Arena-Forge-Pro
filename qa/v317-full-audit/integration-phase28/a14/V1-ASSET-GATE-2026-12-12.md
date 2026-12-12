# A14 İskelet Kalkanlı — V1 animasyon adayının varlık kapısı

12.12.2026. Önceki A14 emilim efekti RED korunuyor. A13 Canvas piksel kapısı tamam, WebGL ortam engeli açık. Dot 59 minyon denetimi ayrı. Astra sunucu kodu, HTML boyutu ve eski atlaslar değiştirilmedi.

A12_Nihai_QA.zip içindeki prepare.py yöntemine göre mevcut üretilmiş gerçek GIF'in 16 kaynak pozu işlendi. Üst kenara değen kaynak kare 2 dışlandı. 15 kalan poz 384x384 hücreye taşındı; alpha bbox altı 340, tüm hücre kenarlarında en az 20 piksel pay, her karede tek bağlı alpha bileşeni. Kaynak kare 10 sağ kenar payı yalnız 1 piksel, yakın görsel denetim gerekir. Bağımsız hareket/IK ölçümü yapılmadı; bbox hizalama IK değildir.

Duruş 4 görüntü (3 özgün), yürüyüş 4, normal saldırı 5 (4 özgün + duruş), savunma 5 (4 özgün + duruş). Şeffaf GIF kare sayısı, alfa köşesi ve bbox kaynak eşliği tüm 18 oynatma karesinde ve birleşik 18 karede doğrulandı. PNG atlas, dört GIF, birleşik GIF ve telefon boyutlu temsili önizlemeler paketlendi. PNG kare dizisi gözle incelendi: kalkan/silah ayrımı okunuyor, yürüyüşte farklı bacak pozları var, ileri kılıç hamlesi mevcut; hareket kalitesi ve 8.5/10 kabulü henüz kanıtlanmadı. Hasar/ölüm, gerçek savaş isabet ve mevcut emilim etkisi entegrasyonu açık. Ürün kodu değişmedi; üretim kabulü yok.

Drive: https://drive.google.com/file/d/1lD8z_udhfr3iDJ-Xj91wzkCxQpGjVMET/view
ZIP 3083580 B, CRC geçti; SHA256 483aa9dfb65c3844ac30133ac85c81e677049e751337da1efc05754ad4600683.
source_16.gif f06228b324fd680a6556083021af129fc24becc045c27b3e6a5b124437d84a10
prepare.py 3b7e5899951cc1bc71436f0a426c4f7b2738c4cff51fd8b9174081540eba88e4
manifest.json de48f8422ef309d09681f7f2b2f68570b7887e7e826b54108fdfba5b487de57b
A14_Atlas.png 93c8420a6ee23b0e122262a75f2ff9f046a2745eaa89401c30f43d7bac2bdba7

Tekrar üretim: ZIP çıkar, `python prepare.py source_16.gif /tmp/a14-v1`. Pillow/numpy/scipy gerekir. Önce gerçek GIF görsel kabulü, ardından eksik animasyon ve dar motor yaması; eski çizici geri dönüş yolu korunacak. Fiziksel cihaz kullanıcıya ait.
