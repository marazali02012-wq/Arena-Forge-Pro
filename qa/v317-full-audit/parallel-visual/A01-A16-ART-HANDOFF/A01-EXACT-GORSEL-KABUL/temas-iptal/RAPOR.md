# A01 temas, ıskalama ve iptal

Aynı exact seven d159429a ve seven+A01 d14bde92, Canvas2D, orta koridor, 740×360 / 800×360 ve iki takım yönü. 20 eşleşen koşu, 1.640 x 2 adım, 16 mekanik alanda sıfır fark. Kontrollü motor senaryoları; hedef değiştirme QA fixture tarafından yapılır, gerçek maç değildir. Kaynak/çizim değişmedi.

- Normal: t004 hazırlık, t011’de temas izi yok, t012 gerçek -26 ve yeni sprite mor izi aynı karede. Hedef t005’te yan koridora çıkarıldığında yalnız ilk hazırlık karesi kaldı; hasar, hasar yazısı, hedef temas izi yok.
- Gölge Çenesi: pozitif t059 hedefe gerçek çene, t080 ilk -16. t014 hedefi ayrılan negatif koşulda 25 hazırlık karesi ve t035’te caster patilerinde mor ışık var; rakibe çene, hasar yazısı veya HP değişikliği yok. Gövdedeki hazırlık parlaması hedefe sahte temas değildir. Seçili pozitif karelerde ikinci hedef temas izine rastlanmadı; bütün grafik kareleri veya WebGL kapsanmadı.
- Baştan hedef yoksa yalnız idle; saldırı, skill, hasar yok.
- Bu kontrol, önceki döngü/zemin/süreklilik RED kararını değiştirmez. Palette alternatifi bu karşılaştırmanın parçası değil.

[Sahibi dışında paylaşılmayan kanıt](https://drive.google.com/file/d/1PHHmMZSkUm_UpUvE0Nzntkji_ONUfQEf/view), SHA256 `48039e2655c3a6e2cf4ed349923b88578d648fbae6ec2e07d27312d1d888585a`, 359.439 bayt; çift trace, iki gerçek ekran levhası, QA scriptleri.
