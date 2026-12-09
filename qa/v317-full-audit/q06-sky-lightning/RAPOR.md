# Q06 · Fırtına Ejderi: Yıldırım Zinciri darbe okunurluğu

- Önce: Yıldırım Zinciri can düşürüyordu fakat isabet karesinde yalnız hasar sayısı ve küçük parçacıklarla diğer darbelerden zor ayrılıyordu.
- Aday: Mevcut şeffaf yıldırım atlası, yalnız Fırtına Ejderi'nin Gökyüzü Adaları'nda gerçekten hasar verdiği görünür hedefin isabet noktasına çizilir. En çok dört, 0,36 saniye. Gizli/gömülü/tutulan hedefte veya sıfır hasarda yeni çizim yok. Başka mod ve ejderhalara uygulanmaz. Varlık eklenmedi; hasar, sersemleme, bekleme ve hedef seçimi korunur.
- İki kontrollü eşli Chromium sahnesinde üç gerçek hedefe üçer 12 HP, zaman/konum/can aynı. Aynı simülasyon anı yeniden çizildi: önce 0, sonra 3 ayrı hedefte atlas çizimi, iki ekran boyutunda. `ISABET.webp`: solda önce, sağda sonra; üst 740×360, alt 800×360 kırpımı.
- 740'ta doğal Ada 5 maçı, gerçek kart sürükleme: tek zafer, 5→6, bir kez +285 kredi ve +6 toz; boss normal saldırısı ve zincirin gerçek 7/11/4 hasarı görüldü. 800 doğal maç ve fiziksel telefon bu adayda açık.
- SHA256: `20e1bcb2b4b2e7e9a191c13aef448f7c58c368c78b5d119831f4029ab2b19fc3`. Ters kaynak değişikliği exact birleşik 488f… tabanına dönüyor.
- `python apply.py <488f taban HTML> candidate.html`, `node guards.cjs`, `node audit.cjs <HTML> <exact-before|exact-after>`; sonuç çıkış kodlarını ilgili .exit dosyasına yaz. Doğal test: ortamın CHROME yoluyla `python natural/test.py candidate.html natural/740 natural 740`. `python collect.py` gerçek sonuçları derler. Canlı/Play/AAB değişmedi.
