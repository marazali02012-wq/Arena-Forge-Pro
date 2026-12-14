# V328 · M02 + M19 + M39 + M58
 
Exact `6d87242cb84785a2dcd277aa93b8cd9b408fd83f17e8683cce5a7432ff80648d` → `428a859faf92c3f42215a08f39f65d92d642e643381e201e518c2542981aa171` (121585550 bayt, +650). Dokuz eşsiz aralık, dört ayrı aday SHA kontrolü, değişen tam JS bloğunda önce/sonra sözdizimi ve birebir geri alma. `compose.cjs` exact özel HTML'yi stdin'den alır; `--emit` yalnız stdout'a. Tam oyun/özel görsel depoya eklenmedi.
 
M02 Çelik Siper: seçilen ilk hedef ölür veya koridordan çıkarsa, geçerli alan darbesinin yer efekti boş/eski noktada kalıyordu. Bu durumda yalnız görsel, mevcut alan darbesinin çıkış noktasını kullanır. 30 kontrollü kaynak vakası: iki yön, üç koridor, yakın hedef, hedef kaybı, dış sınır ve kesilme. 18 stale hedef düzeldi; geçerli yakın hedefte ve kesilmede eski davranış korunur. Hasar, kalkan, süre ve ağ şeması aynı. Fixture girdileri yerelde tutulur, yayımlanmadı.
 
M19, M39 ve M58 ayrıntıları önceki `m19-m39-m58-visual-candidate/` kaydında. Son birleşimin doğal BOT ve Android kabulü henüz yok. R4, canlı ve Play değişmedi.
