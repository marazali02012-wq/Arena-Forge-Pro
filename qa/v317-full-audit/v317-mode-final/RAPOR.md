# V317 · İkinci oyuncu kart çekimi onarımı sonrası iki tam maç

Aday SHA256 920f72fba349517bcd3a05b316df27a75bfd439a63963397986788e96d02929c. Sancak Hâkimiyeti ve Gizli Bölge gerçek yerel kuyrukla açıldı. İki bağımsız Chromium istemcisi (740×360 ve 800×360); ev sahibi ve ikinci oyuncu aynı yerel sunucuya bağlı, bot veya teslim yok. Başlangıç kupası test için 100; enerji, maç saati, hasar ve sonuç değişkenleri taklit edilmedi.

- İlk 5 kart sınırlamasının geri gelmediğini yalnız sürükleme denemeleriyle değil, motorun gerçekten kabul ettiği kart harcamaları ve çekilen kartlarla ölçtük.
- Sancak'ta üç koridor kullanıldı ve bitiş bayrak puanından geldi. Gizli Bölge'de alt koridor oynandı. İki ekranda tek ve aynı kazanan, tek ödül kaydı, hasar yazıları ile ölçülen can/süre kutuları arasında sıfır kesişim.
- [Sayısal sonuç](SONUC.json), [maç ve sonuç ekranları](MACLAR.webp). Gizli Bölge bu çalışmada PvP kuyruğudur; tek oyunculu üç aşama zinciri değildir. Android cihaz, gerçek kimlik, canlı servis ve Play değişmedi. Oyun kodunda bu tur yama yok.

Yeniden üretim: Klasörde flag ve secret çıktı dizinlerini oluştur; QA_SHA=920f72fba349517bcd3a05b316df27a75bfd439a63963397986788e96d02929c bash run.sh flag 27864 EXACT_ADAY.html ve aynı hash ile bash run.sh secret 27866 EXACT_ADAY.html; python collect.py.
