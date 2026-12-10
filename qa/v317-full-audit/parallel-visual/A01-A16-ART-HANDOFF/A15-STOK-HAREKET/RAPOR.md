# A15 Taş Devi — stok silüet ve Yer Sarsıntısı

Kesin V320 `585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777`; `af37_tas_devi`. 48 gerçek Canvas2D koşu / 4.104 adet 16 ms adım: 740×360, 800×360, iki taraf, üç koridor, dört durum. Bu ayrı bir stok görsel referansı; G07 ayak testi tekrar edilmedi. Kaynak, görsel veya recovery değiştirilmedi.

- Sağ yönlü iri taş gövde; iki taş yumruk ve ayrı diz/ayak silüeti. Kaynak AF321 `atk:punch`, `w:[]` ve yürütülen her mesh örneğinde 0 bağlı ekipman. İki yön gerçek karelerinde **sopa yok**; önceki portre/konsept betimlemesi oyun ekipmanı sayılmaz. Kahverengi taş gövde silüeti şekil açısından okunuyor, taş zemin üstünde tonu yer yer zemine karışıyor. Yürüyüş taban kilidi bu testte ölçülmedi.
- Normal 12/12 t019 -39; t018 hazırlık/t021 gerçek hasar yazılı yakın kare ayrımı. Kaynakta ayrıca normal yumruk için 4×4 Canvas baked yolu vardır; bu test aday yapmaz.
- Yer Sarsıntısı 12/12 t056 -30, hedef 0.044 yatay geri, 0,42 sn sersemleme. **Görsel açık:** 740 dost/800 rakip t054→t057’de efekt yere düşerken yumruk dizin yanında/yukarısında duruyor, aşağıda taşla temas anlaşılmıyor. Özel tanım kart-özel `pose` sağlamıyor, genel AF285 vuruş evresine dönüyor; baked normal yol aktif özelde devre dışı. Çizim/entegrasyon yönü: hazırlıkta omuz ve dirseği ayır, kısa aşağı inen boş yumruk, t056 mevcut isabette net zemin teması, sonra geri toplama. Yeni eşya/ikinci etki, farklı hasar veya menzil yok.
- Ölüm 12/12 gerçek t012; 68 stok mezar örneği. Nihai sönüş ve fiziksel Android/WebGL/natural maç doğrulanmadı.

[Sahibe özel Drive](https://drive.google.com/file/d/18C-aFQ7uJiEb24Ei1W_phvfvat8iPuWf/view), SHA256 `7f8b16b53a58fdee3c13dbec7ea295f8df5c7a4458bcaca21ff66b27f1b416dc`, 429.561 bayt CRC ve geri okuma geçti.
