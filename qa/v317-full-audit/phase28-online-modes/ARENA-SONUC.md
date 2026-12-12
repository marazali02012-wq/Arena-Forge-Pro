# Faz 28 · Kupa Savaşı doğal yerel sonuç denetimi
Oyun HTML SHA-256 `d47d0712bc03cea9b444bca08b0cf5f73362c9354a095b83a5c0df52d84bb39b`, kaynak `0a96060e5b0e71154d6b59b8fd9bb3dffce12a8b`. Sancak kanıtı aynen korundu. Eski H02 tam maçının hash'i farklıydı; önceki exact Faz 28 Arena yalnız yedek bot **başlangıcıydı**.

- Chromium 740×360 ve 800×360 iki bağımsız yerel istemci, aynı WebSocket odası, gerçek kuyruk/maçta bot yok. Sentetik kimlik/veri deposu. Maç İKİ oyuncuyla normal sürdü; pes, zorlanmış sonuç veya hız/hasar ayarı yok. Koltuklar 10/7 kart oynadı, 9/7 yeni kart çekti. Üst ve alt koridorda doğal oyun, iki istemcide 428/218 portal HP düşüşü gözlemi.
- **47,42 sn** sonra doğal portal sonucu: kazanan koltuk 1, iki farklı sonuç ekranı (zafer ve kayıp), her profilde tek maç sonucu/makbuzu. İkinci okumada sonuç, kupa/kredi ve kayıt sayıları değişmedi. Ödül tutarlarının gerçek sunucu ekonomisi bu testin kapsamı değil.
- Ham koşudaki birleşik denetim, takipçi istemcide izlenen Canvas hasar yazısı sayacı 0 olduğu için kırmızı kaldı (ev sahibi 13.899). Bu gözlem, izlenmeyen ağ çizim dallarını elemez. Görsel kabul verilmedi ve hata olarak doğrulanmadan kod değiştirilmedi. İkinci denemede Chromium maç başında `Target crashed` ile durdu; tam maç değildir. `/tmp` kapasite baskısı sonradan gözlemlendi ama tek kök neden olarak doğrulanmadı.
- Saklanan ilk koşunun doğal sonuç kapısı ayrı `verify_arena_record.py` ile geçti. Sonuç ekranları ve doğal savaş görüntüleri gözle kontrol edildi. Ana dal, canlı, Play ve oyun HTML'si değişmedi; yama veya geri alma gerekmiyor.

Bu iş kolunda **2/9 yerel doğal tam maç**: Sancak ve Arena (Arena sonuç kapısı doğrulandı, bir görsel gözlem açık). Arena yedek bot koşusunun başlangıç kabulü ayrı. Gerçek hesap/canlı/Android/ekonomi ve diğer modlar doğrulanmadı.

Kanıt: `sonuc.json`, `result-gate.json`, gerçek Chromium `kareler.webp`. Çevrimdışı yeniden doğrulama: `python verify_arena_record.py raw`. Ham kanıt sentetik oda ve kullanıcılarla yerel koşuya aittir. Test canlı servise bağlanmadı.

Özel kanıt ZIP SHA-256 `e2a075946bab14149ea7d583fa3016b09b7b6bfcb946b49208cf73563ab9d01f`; 534.373 bayt, CRC temiz. Drive geri okuma özeti aynı ve erişim yalnız sahipte. Ham kanıt Git dışında kaldı.
