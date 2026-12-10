# A13 İskelet Savaşçı ve A09 yeniden güncel — görsel kaynak ayrımı

**Ortak geliştirme HTML:** `b837987d6893b283f7c65cd35db5b783bed51216c685c0e4f23e2e18c54c7c52`. Kaynak veya oyun değiştirilmedi.

## A13, kaynak + tarihî gerçek kareler

- V320 `585578e4…` ve güncel b837… rig JSON’u birebir; SHA256 `e5c6eedbda3e8dab7ca0997b2d4611ea80521b37fcb5e1072c4147a48cc8d6e5`; M16 normal 14 anahtar aynı, SHA256 `acf696141965e44ccb65f5386793b7c7bacf97fc804df9bcdc4a84ca200e18c7`. Aktif kaynak sağa dönük biped, sol el kısa kılıç, sağ el küçük elips kalkan. Sol kabza [88,167] doğrudan sol el noktasında; sağ el [164,167], kalkan merkezi [170,172], ayaklar [88,228]/[148,228]. Bu koordinatlar bind pose, çalışırken kayma olmadığını tek başına kanıtlamıyor.
- Önceden çekilen V320 gerçek normal (740 dost ve 800 rakip, orta şerit) karelerinde üç kafatası açık; kalkan/fildişi ön kollar ayrışıyor, kabza ile dirsek kıvrımı yakın rakibin parlak zırhına karışabiliyor. Alt halkalar bacakları örtüyor, tek kareden ayak basışı veya silah kayması iddia edilmez.
- Aynı V320 iki normal ölüm örneğinde düşen tek üyenin eski mezarı ve kalan iki savaşçı seçiliyor; Son Kemik −3 gerçek HP. FBX'in ayrı yönlü parça adayı `1a7cd7a3359…` **b837… ortak HTML’de yok**; teknik kanıt güncel entegrasyon ve yeni minyon kabulü yerine geçmez.
- Sanatçı yönü: üç üyenin okunur küçük kafatası/sağ kalkan kimliğini koru; sol kılıç ile kemik parmak arasında tek net koyu/açık ayrım ve dirsek çıkıntısı. Alt çerçevede 2–3 görünür eklem düzlemi; tebeşir kontur veya yeni ekipman yok. Güncel gerçek yürüyüş/normal kanıtı aşağıda; çizim kabulü halen ayrı.

## A09, güncel exact rebase kareleri

Mevcut b837 kontrollü gerçek Canvas çıktısında 740 dost şerit 0 ile 800 rakip şerit 2 hareketli örtüşme görüntüsü ayrı incelendi: mor işaret çekilen hedef üzerinde, bağımsız mavi küre yerinde ve mor örgü boğulmamış. İki t34 kesilme karesinde yalnız caster sersemliği yıldızları var; eski yanlış mor işaret, örgü ve hedef üstü kalıntı yok. Bu, yalnız bu dar efekt rebase’in görsel kontrolüdür; A09 bacak/tüm gövde veya yeni çizim kabulü değil. Entegrasyonun nicel özeti 10 vaka/860 eş adım, yanlış işaret 232→0, max uzaklık 42,336→0 CSS px (ayrı entegrasyon kaydı).

[Özel ZIP: eski gerçek A13 kareleri, güncel A09 kareleri, henüz koşturulmamış A13 test düzeneği](https://drive.google.com/file/d/1VFP3AnJ0k043psTzkYLVfPtbJ-mGyWsT/view). 934906 bayt, SHA256 `ed577eb7c97e90af280508302c83c16bc028e1339a827694e192032a2dd46dcd`, yalnız sahip.

## A13 güncel gerçek yürüyüş / normal: kabza yeşil, isabet pozu RED

Exact ortak HTML `6126d7f6fd8ab65e4aff34c9d8a9db792c734f34588bd4aac4bf7c7dde8af930`; 740/800×360, iki takım yönü, orta şerit, 8 kontrollü Canvas2D, 1.520 adım. Kısa kılıcın sol kabza kontağı tüm gerçek projeksiyonlarda 0 CSS px hata; mekanik −15 t143 ve −15 t206 aynı. Tespit edilen kusur silahın kopması değil: hedefe dönük eksen üzerinde uç pozitif yarıya henüz geçmemiş, gerçek hasarda merkez arkasında −4,878…−6,049 CSS px; sahne görüntülerinde düşmana değdi izlenimi yerine arkada açık çizgi görülüyor. Uç ilk kez t147/t210, tam dört adım (64 ms) sonra öne geliyor. Diz inceliği korunmuş, yürümede ayak eklemi −1,899…−3,574 CSS Y bandında; bu bir taban-alfa ayağın yere kilitlenmesi ölçümü değildir.

Önerilen sınır: yalnız A13 normal FBX görsel örnekleme fazını atağın son hazırlığı/ilk toparlanması arasında düzenle; HP/isabet zamanını, el/kabza bağı, öteki M16 işleyişi, yürüyüş ve özel ölüm/mezarı değiştirme. RED test mevcut; henüz aday geçmedi veya entegre olmadı. [Güncel özel savaş kareleri ve iz](https://drive.google.com/file/d/1azkkC63bJphD6fX0IKMGVxcbMTH-SO04/view) 754766 bayt, SHA256 `5152a92b58e9cd0ef0a2f5685af57d3c3dc98cd3a58b6b3b08d21f11bf296baf`; yalnız sahip.
