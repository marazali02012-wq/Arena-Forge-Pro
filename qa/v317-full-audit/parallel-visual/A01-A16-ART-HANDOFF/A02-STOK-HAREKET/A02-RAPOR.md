# A02 Kök Titanı · stok hareket ve zemin teması

**Çizim, oyun değişikliği ve yayın yok.** Exact V320 SHA256 `585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777`. Kapalı ağda gerçek Chromium Canvas 2D oyun motoru, 16 ms kontrollü adımlar. Enstrümantasyon yalnızca çizim verisini kaydeder; kaynak HTML ve varlıklar değiştirilmedi.

## Doğrulanan
Her durum 740×360 ve 800×360, iki takım, üç koridor olmak üzere **12 ayrı senaryo**, toplam **36 senaryo / 2.832 hedef çizim örneği**. Takım yönü aynalama, aynı stok atlas ve altı durumun sadece aşağıdaki üçü ölçüldü.

| Durum | Çizim | Gözlenen kare | Alfa çekirdek altı → koridor merkezi |
|---|---:|---|---:|
| Yürüyüş | 2.280 | F0–F7 | −1,62…0,00 CSS px |
| Normal saldırı | 480 | F0–F7 | −1,62…+1,62 CSS px |
| Hasar tepkisi | 72 | yalnız F0 | 0,00 CSS px |

- Normal saldırı: 12/12 senaryoda tek gerçek isabet, hedef 3.000→2.955. Hasar tepkisi: 12/12 senaryoda Kök Titanı iki gerçek darbe aldı, 3.000→2.962. Yürüyüşte isabet yok. Hasar rakamları sadece testin delili, denge önerisi değil.
- Gövde kotu **`hover=0`**, çizim çıpası koridorun yer koordinatından ayrılmadı (0,00 CSS px). Stok gövde parametresi üst/orta/alt 87,80 / 90,00 / 90,00 CSS px. 80 px hücre, 320×160 / 4×2 stok atlas. Testte normal saldırı 480/480 çizimde kaynak FBX M29'dan alınmış mevcut ek gövde dönüşümüyle işlendi; bu dosyalarda yeni FBX/atlas yok.
- Ölçüm, kaynak WebP alfa ≥64 ve motorun o karede kullandığı zemin çıpası, ölçek, varsa gövde dönüşümünden hesaplandı. Negatif değer düşük sınırın izdüşüm çizgisini az geçmesi demek; fiziksel ayak kayma testi değil. Önde/arkada geometrik iki kaynak yarısı, her paçayı ayrı elle etiketlemez. Yürüyüşte ön yarı −1,62…0,00, arka −1,62…+3,24 CSS px; normal saldırıda arka yarı geçici olarak +4,78'e kadar çıkarken diğer alt sınır çizgiye yakın. Bütün uzuvları aynı anda kaldırmama için stok referans.
- İki genişlik, iki tarafın gerçek kırpımlarında F3–F5 önde pençe uzanışı okunuyor. Tepe F4'te kaynak ön ucu 80 px hücrenin solunda 3 px pay bırakıyor; saldırı ucu FX veya silah değil. Yakın savaşta parlak zemin halkası/hit/HUD, en belirgin F3–F4 ve HURT F0'da alt pençenin sınırını örtüyor. Bunu kalıcı gövde/tasarım parçası olarak çizme.
- Gövde kök/kabuk, ağır omuz ve tanınır ön pençeler. Benzer renkli kabuk kıvrımlarını baş/pençe hattından ayır; sahadaki 7 enerjili iri gövdeyi küçültme. Ayrı silah doğrulanmadı.

**Açık:** Kök Kuşatması özel yeteneği, ölüm/mezar, kalabalık doğal maç, GPU/WebGL ve fiziksel Android. Stok dosyada HURT F1–F7 bulunması, bu savaş yolunda görüldüklerini göstermiyor. Yeni çizim veya sürüm kabulü değildir.
