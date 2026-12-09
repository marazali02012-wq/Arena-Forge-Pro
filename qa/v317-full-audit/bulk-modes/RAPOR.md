# V317 · Sancak Hâkimiyeti, Karanlık Geçit ve Gizli Bölge

Aday HTML SHA256 `062050b4000508e7c4c70ec2810befee77bd2f858d78136fafa43d203092700a`. 740×360 ve 800×360 iki bağımsız Chromium istemcisi; yerel WebSocket sunucusu, iki oyuncu koltuğu. Test profili 100 kupayla başlatıldı. Kontrol gerçek kart sürükleme; enerji, hasar, oyun saati veya sonuç yazılmadı. Bot/teslim yok. Oyun kodu ve Play değişmedi.

- Karanlık Geçit orta koridor, Gizli Bölge alt koridor, Sancak üç koridoru kapsayan yerleşim denemesi. Karanlık/Gizli doğru ağ kuyruğunu kullansa da beklenen iç oyun motoru adı `duel`; ilk test iddiayı yanlış kurduğu için düzeltilip tekrar çalıştırıldı. İlk kırmızı sonuç kod hatası sayılmadı.
- [Ölçümler ve bitiş türleri](SONUC.json), [maç ve sonuç kareleri](MACLAR.webp). Kupa canı/zaman kutusu kesişimleri izlenir, her kural ya da bütün görüş alanı için garantiyi genişletmez. Bunlar seçilen üç **yerel PvP** akışı; Karanlık Geçit'in tek oyunculu seri ödülü, Gizli Bölge'nin üç aşamalı PvE zinciri, diğer offline modlar, gerçek cihaz ve canlı servis doğrulaması değildir.
- Yerelde tekrar: `bash run.sh flag 27864 EXACT_ADAY`, `bash run.sh dark 27865 EXACT_ADAY`, `bash run.sh secret 27866 EXACT_ADAY`, `python collect.py`. `monitor.js` yalnız test sayfasına eklenir. QA kimliği gerçek Google hesabı değildir.

## Sonuç ve bulunan hata

Sancak bayrak puanıyla; Karanlık Geçit ve Gizli Bölge portalla bitti. Her maçta iki istemcide birer uzlaşılmış sonuç; kazanan 100→125, kaybeden 100→80. Üst/orta/alt Sancak'ta doldu, Karanlık orta, Gizli alt koridorda oynandı. Eş zamanlı en çok 13/15/16 aktör. Sayılan HUD kesişimi 0. Bu ölçümün bir sınırı var: üç maçın hepsinde ikinci oyuncu ilk 5 kartı oynadıktan sonra eli otomatik dolmadı. Sonuç kayıtları gözlemlendi ama adil maç kabulü değildir. Ayrı RED/GREEN testiyle çözülüyor.
