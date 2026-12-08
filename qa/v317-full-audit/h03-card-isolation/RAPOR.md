# Arena V317 H03 · kart sürüklemeyle dev örtüşmesi

- Kaynak SHA256: `d93bc45a35d05f3785d9d2450fa7a459cb93ae616edce052f7460b402f1e37c3`. Önceki [B01 önce/sonra denetimi](../b01-depth/RAPOR.md) ve düzeltmesi korunuyor; bu koşuda yeni oyun yaması yok.
- İki ayrı 740×360 / 800×360 Chromium istemcisi, loopback Arena WebSocket, test kimlikleri ve yazılım WebGL. Normal el/enerji denemelerinde iki hedef kart aynı anda oynanabilir olmadı; bunu görsel regresyon kabulü saymadık. Son kontrollü koşuda her iki test destesine hedef kartlar ve başlangıç enerjisi hazırlandı. Canlı istemci/oyun kuralları değişmedi.
- Her iki kart fareyle normal şekilde sürüklendi; sunucu ve oyun kendi birimlerini oluşturup yürüttü. Taş Devi orta, Zincir Kıran alt koridorda birbirini kesti. İki istemcide 15 ve 16 çizim çağrısında mevcut alt koridor düzeltmesi çalıştı. İncelenen geçişte ön birlik okunuyor, iki birim canı 303 ve 169, istemci hatası yok. [Gerçek savaş kareleri](DEV-KORIDOR.webp).
- Bu tek kontrollü eşleşme senaryosu; doğal enerjiyle tam maç, diğer komşu koridor sırası, arkada tamamen gizlenen birim ve fiziksel cihaz açık. Yeni AAB, canlı/Play değişikliği yok. Geri dönüş: yalnız bu QA kaydı.
