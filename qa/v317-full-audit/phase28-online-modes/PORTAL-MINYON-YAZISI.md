# Faz 28 · Arena ikinci koltuk hasar yazısı ayrımı
Aynı exact HTML SHA-256 `d47d0712bc03cea9b444bca08b0cf5f73362c9354a095b83a5c0df52d84bb39b`. Mevcut iki doğal yerel maçın saklanan Canvas ve oyun metriği yeniden okunmuştur. Yeni tarayıcı koşusu veya fiziksel cihaz yok.

| Korunan koşu | 1. koltuk çizim sayacı | 2. koltuk çizim sayacı | 2. koltuk son minyon olayı ID | 2. koltuk portal HP düşüşü gözlemi |
| --- | ---: | ---: | ---: | ---: |
| Arena, karşıt ordular üst/alt koridor | 13.899 | 0 | 0 | 218 |
| Sancak, üç koridor (pozitif kontrol) | 14.036 | 5.503 | 144 | 157 |

Canvas sayacı çizilen negatif yazı karelerini sayar, benzersiz vuruşları saymaz. Son olay kimliği, ulaşan olay sayısı değildir. Portal HP düşüşü gözlemleri iki istemcinin farklı çizim/snapshot sıklıklarıyla toplandığından sayıları eşit olmak zorunda değildir.

**Neden:** Otorite minyon HP kaybı olayını `af317MinionDamage` ile kaydeder ve `minionDamage` alanında iletir. `af317PresentMinionDamage` takipçide aynı kimliği en çok bir kez çizime ekler, x'yi aynalar. Portal isabetinde farklı yol yalnız yerel `addCombatText` çağırır. Takipçi portal HP havuzunu snapshot'tan alır ama portal için sayı olayı almaz/üretmez. Bu teknik kapsam bilinçli filtrelenmiş minyon yayın yoludur; portal yazısının ürün gereksinimi hakkında yeni karar değildir.

**Kontrollü kaynak kanıtı:** Gerçek portal helper 463 HP eksiltti, otorite bir glif oluşturdu; minyon event listesi boş, takipçide yeni HP 39.356 ve 0 glif. Gerçek minyon helper `-29` için bir olay hazırladı; takipçi aynı snapshot iki kez uygulandığında bir sayı, doğru aynalı konum. Arena 0 tek başına takipçi minyon playback arızası veya bozuk Canvas ölçeri kanıtlamaz; Sancak aynı exact gözlemcinin takipçi olayını ölçebildiğini gösterir.

En küçük sonraki ek doğrulama: bir doğal Arena maç kesitinde iki taraf aynı üst koridora kart bırakır; iki yerde karışık takım görünümü, takipçide kabul edilmiş minyon olay ID’si ve ölçülen glif kaydedilir. Portal yazıları ayrı sınıf kalır. Hazırlık/test ayrımı korunur. Kaynak, sunucu, canlı, Play, ekonomi ve görevli başka QA dosyaları değiştirilmedi.

Özel kanıt ZIP SHA-256 `cf7d1ce50c9ede744e11a54d649cdc4d0b6aee0755750bf2b845674869db1095`; 4.643 bayt, CRC temiz, Drive sahibi dışında paylaşılmadı. ZIP içinde kaynak kontrollü test ve ölçüm vardır; oyun HTML'si yok.
