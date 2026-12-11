# A05 V7 — A04 ile birleşik QA kabulü (12.12.2026)
 
Kullanıcının 8,5/10 yeterlilik kararı uyarınca A05 V7 kabul edilerek ayrı birleşik QA adayına bağlandı. Bu görsel puan nesnel bir ölçüm değildir. Yeni çizim döngüsü yok; küçük hesaplanan ayak kayması kabul edildi. V8 reddedilmiş adaylar kullanılmadı.
 
- Güncel A04 girdi SHA256: `5cd2aed5e2f61e9581e0a466f4a46b8a5c05980f63bc1a6802dd7b57adade548`.
- Yeni birleşik QA HTML SHA256: `f32027e3647bfcc5d1e1d6d51dc80047743053ac542cc3c12a7b2820908850f9`.
- Exact A04 atlasları kaynak transferi Actions 48893221070, artifact 16578903437 üzerinden alındı; dört Git blob özeti ve ZIP SHA256 eşleşti. A04 kaynağı önceki hızlı ödül girdisinden iki reconnect yaması ve orijinal A04 kurucusuyla birebir oluşturuldu.
- Yeni A/B: A05 özel 35, ölüm/mezar 66, normal/yürüyüş 173, A04 normal/yürüyüş 191. Toplam **465/465** mekanik adım eş. A04 191 çizim adımı eş. Özel 34+34 HP; normal 50+33 HP. Mezar oluştu ve temizlendi. JS ve motor hatası yok. İlk gözlem denemesi açılışta zaman aşımına uğradı; gözlem kancası düzeltilerek tam test yeniden çalıştırıldı.
- Birleşik HTML'de kontrollü ilk elde Koçbaşı gerçek kart komutuyla oynandı; 40,2 oyun saniyesinde doğal portal mağlubiyeti, 25 çizim kaydı, normal/idle/hurt/special. Yürüyüş kontrollü senaryoda doğrulandı. Bu test canlı PvP veya fiziksel Android değildir.
- Savaş A/B ekranları gözle incelendi. V7 seçimi korunur. A04 kalkan özel yeteneği bu tur yeniden çalıştırılmadı. Önceki mekanik testleri korunur.
- Kurucu: `python qa/v317-full-audit/integration-phase28/a05/build.py A04.html renderer.js A05.html`. Renderer özel Drive paketinden çıkartılır. Yeniden üretim byte-exact, geri dönüş byte-exact, yanlış girdi ve mevcut çıktıya yazma reddedildi. Mevcut A04 kurucusu ve yayın dosyaları değiştirilmedi.
- Özel Drive / Faz 28 / 04: `A05_A04_Nihai_QA.zip`, 15.213.751 bayt, SHA256 `f40a2d4c91865a86df73b2774ec7b92bba11c284d80f18c46b3a630cbd43167d`. Renderer, kurucular, A/B izleri, iki test programı ve ekranlar paket içinde.
- Sonraki minyon: A06. Bu ayrı QA adayı, üretim Android HTML, ortak entegrasyon dalı veya Play yayını değildir.
