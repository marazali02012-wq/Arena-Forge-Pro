# A01–A16 · Görsel devir (çizim değil)

**Durum: 0/16 yeni görsel kabulü.** Çizim üretimi kullanıcı devrinde durdu. Oyuna yeni varlık, atlas, FBX, kod veya mekanik eklenmedi. Kaynak yalnız Arena Forge Pro'nun kendi mevcut varlıklarıdır; başka oyunun görseli alınmadı.

- Stok referans: exact V320 HTML SHA256 `585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777`, 740×360 ve 800×360, 32 gerçek kontrollü savaş karesi. Her kare 3 koridor × 2 takım (192 görünür yerleşim). Ayrıca iki karşılaştırma tablosu için yalnız orta koridora 32 ayrı çift karesi alındı (64 ek yerleşim). Bunlar hareket/zaman adımı veya doğal maç değildir. Render Canvas 2D; fiziksel Android, gerçek WebGL ve yeni çizimin savaşı açık.
- Eşit dünya-X yerleşimi özellikle referans konumudur. Aynı X'te farklı koridordaki büyüklerin görsel örtüşmesi bu kontrollü yerleşimde görülebilir; doğal maç sıklığına ya da sonuçlarına genellenmez.
- CSS referans yüksekliği oyun ölçeği çıktısıdır, PNG hücresi veya görünür alfa sınırı değildir. İki genişlikte orta koridor değeri aynı; koridorlara göre ayrıntılı sayılar ve gerçek (x,y) noktaları `REFERANS-ENVANTER.json` içinde. Kamera kesin 3D açı ölçülmedi; mevcut sprite/mesh'in yanal 3/4 sunumu ve zemine oturma noktaları korunmalı.
- **Sol master**: A01–A05 ile A08–A12, `data-bundled="af_new_minions.js"`, aynı varlığın `ID/state` anahtarı ve `geometry[ID]`. 4×2, durum başına 8 yer; A01–A05 80 px hücre, A08–A12 256 px. Dost sağa, rakip sola çevrilir. Seçili mevcut FBX render override'ı yalnız `bulk` manifestinde görülen kademelerde önceliklidir.
- **Sağ master**: A06/A07 ve A13–A16, `AF37_META` paket kaynak adı + `AF37_IMG`/referans portre; `AF321_ATLAS` ve aynı kimliğin parça/eklem verisi. 512×256 rig atlas ve ayrı 4×4 normal katmanı FBX ajanının teknik kataloğunda. Ekipman el bağlantı noktası ve katman korunmalı. Orijinal dosya adı, repo içinde bağımsız PNG bulunduğu anlamına gelmez.

| Kart | Kimlik/tasarım referansı | Yön / orta koridor | Gerçek karede korunacak ve yeniden çizimde gözle sınanacak |
|---|---|---|---|
| A01 Gece Yırtıcısı | `afn_gece_yirticisi` | sol / 68,2 | Kara/füme dört ayaklı, mor yele, kemik alınlık ve omuz plakası. Patileri ayır, çeneyi Gölge Çenesi ile karıştırma. 80 px stok kenar yumuşaması görülüyor. Eski P1, V8 ve V13 kayıtları üretim onayı değil. |
| A02 Kök Titanı | `afn_kok_titani` | sol / 90,0 | Ağır, kozalak/kök kabuklu baş ve katmanlı odun gövde. Omuz/kök ve ön-arka pençe boşluklarını belirginleştir; 90 px görsel dev boyu kalır. |
| A03 Toprak Yarıcı | `afn_toprak_yarici`; `m07-fbx-earth/earth-fbx.webp` | sol / 75,4 | Kızıl-kahve zırhlı, iri kazıcı pençeli ve öne eğik gövdeyi koru. Pençe/eklem ve zemin giriş-çıkışını kesik çizgi veya parlamayla gizleme; tünel akışı ayrı. |
| A04 Kehribar Şövalye | `afn_kehribar_sovalye` | sol / 69,9 | Altın/kehribar zırhlı ince ikili ayak silüeti; silah elini ve ayak tabanını altın zırh kıvrımlarından ayır. Dar gövdeyi kalınlaştırarak sınıfını değiştirme. |
| A05 Sıçrayan Koçbaşı | `afn_sicrayan_kocbasi`; `m04-fbx-ram/ram-fbx.webp` | sol / 73,2 | Kıvrımlı metal koç başlığı, kırmızı arka kütle, dar eklemli destekler. Zıplama ile inişin farkı görünmeli; eklem uçları ve dört ayak/temas gerçek kareyle denetlenmeli. |
| A06 Ateş Elementali | `32_Ates_Elementali.png` | sağ / 66,0 | Kor/alev başlığı, iri iki kol, iki ayaklı gövde; canlı kırmızı/turuncu kor fakat alev bütün parmakları eritmesin. Kanat ekleme. |
| A07 Buz Elementali | `33_Buz_Elementali.png` | sağ / 66,5 | Buz levhaları, keskin kristal omuz, ağır yumruk. Açık mavi gövde ile koyu eklem ayrımını artırırken mevcut renk kimliğini koru. |
| A08 Zincir Kıran | `afn_zincir_kiran` | sol / 66,5 | Ağır, koyu metal silüeti ve zincir. Küçük kadrajda zincir ve iki ön kol anlaşılır olmalı; yankı/FX ile gövde yerini örtme. |
| A09 Kırık Kuklacı | `afn_kirik_kuklaci` | sol / 55,4 | İnce eklemli puslu mor-kahve silüeti, baş/omuz ve el bağlantıları. İp varsa ekipman katmanı; gövdeyi iplerle veya beyaz geometrik çizgiyle gizleme. |
| A10 Kırık Saat Efendisi | `afn_kirik_saat_efendisi` | sol / 61,0 | İnce bronz/mor saat dokusu ve stokta `hover:0.17`. Yerden yükseklik kasıtlı; taban gölgesini ve gövde kıvrımını havada zıplamayla karıştırma. |
| A11 Donuk Mızrakçı | `afn_donuk_mizrakci` | sol / 55,4 | Uzun açık mavi mızrak ucu bütün kalmalı; arka el ve gövdedeki açıyı iki takım yönünde doğrula. Uç sprite/kadraj veya komşu koridoru gereksiz aşmasın. |
| A12 Kapı Ustası | `afn_kapi_ustasi` | sol / 55,4 | İnce koyu gövde ve yüksek taş/kapı biçimi; üst ve alt sınırlar, el/ayak ile ayrı ortaya çıkan kapı efekti birbirinden ayrılmalı. |
| A13 İskelet Savaşçı | `22_Iskelet_Savasci.png` | sağ / 37,7 | Çok küçük ölçek ve grup. Kafatası, çentikli yuvarlak kalkan ve paslı kısa kılıç gerçek boyda ayırt edilir olmalı; iri yaparak çözme. |
| A14 İskelet Kalkanlı | `25_Iskelet_Kalkanli.png` | sağ / 39,9 | Küçük zırhlı savunmacı, darbeli kalkan ve kısa çelik kılıç. A13 ile aynı silüet olmamalı; grup ve Kemik Duvarı ayrı. |
| A15 Taş Devi | `35_Tas_Devi.png` | sağ / 87,2 | İri taş kütle ve ağır boş yumruklar. AF37 `look` metninde tarihî taş sopa tarifi var; exact savaş karesinde ekipman olarak doğrulanmadı, yeni sopa ekleme. Üç koridor/karşı taraf görsel örtüşme riski nedeniyle boyu azaltmadan doğru katman/zemin temasını doğrula. |
| A16 Orman Ruhu | `34_Orman_Ruhu.png` | sağ / 63,8 | İki ayaklı yosunlu kabuk ve dal kollar. Yeşil/kahveyi zemine gömme; el/dal parmak ve yaprak ayırımı, ayrı iyileştirme görseli. |

**Yeni kaynak geldiğinde:** Alfa, renk/anatomi/temsil kabulü → mevcut pivot/eller/zemin normal ve her iki yön → bekleme, yürüyüş, normal vuruş gerçek isabeti, özel, hasar ve mezar → 740/800 ve üç koridorda eşleşik gerçek kayıt → yalnız hedef varlığın değiştiği checksum ve mekanik paritesi. A01–A16 dışındaki 43 minyon, hasar/menzil/enerji/maç kuralı değişmez. Hatalı/eksik kareyi kopya veya eski mekanik testle onaylama.
