# Faz 28 · Geçmiş Sezon Etkinliği hedefleri

Bu izole yama yalnız `seasonEvHtml()` içindeki geçmiş hafta etiketlerini ve eylem sunumunu değiştirir. Mevcut maç yazıcısı yalnız aktif haftanın sayaçlarına yazar. Önceki ekran kapanmış, eksik bir hedefte **GİT** gösteriyor ve oyuncuyu artık ilerletemeyeceği bir hedef için maça gönderiyordu.

- Geçmiş başlık artık **GEÇMİŞ HAFTA**; tamamlanamayan hedef **SÜRESİ DOLDU**. Daha önce kazanılmış hedef/bonus için **AL**, alınmış için **ALINDI** korunur. Bonus yalnız hak edilmiş fakat henüz alınmamış hedef ödüllerine bağlıysa **HEDEF ÖDÜLLERİNİ AL** açıklaması gösterilir.
- Aktif ve gelecek hafta bölümleri karakter karakter aynı; ödül, kayıt, savaş ilerlemesi ve tarih hesaplaması değişmedi. Gerçek üretim HTML'inde tekil sunum bağları, exact source SHA ve ters diff kontrolü vardır.
- Faz 28 exact giriş SHA-256 `d47d0712bc03cea9b444bca08b0cf5f73362c9354a095b83a5c0df52d84bb39b`. İzole çıktı `2fe02908b84519709802d3782190ad81e70a32eb8eda096022f1a9ff448a6da2`. Geri dönüş: yamayı zincirden atla ve exact girişe dön.
- Kurulum: `python apply.py TABAN.html ADAY.html`. Kaynak VM: `python verify.py TABAN.html`; geçici tarayıcı, `CHROME=... python verify-native.py TABAN.html KANIT_DIZINI`; bu sürücü adayın HTML kopyasını diske yazmaz.
- Ortak HTML, ana dal, canlı sunucu, Play veya fiziksel Android değişmedi. R1.2 TRACE-DEBUG, FRAME-AUDIT ve RED-TEST kullanıldı.
- Localhost Chromium 142, 740×360 ve 800×360: 4/4 geçti (taban/aday). Yerel misafir test profili sezonun 16. günü ve eski görev sayaçlarıyla hazırlandı; web konsolu ile ödül verilmedi. Gerçek **AL** düğmeleriyle önceki haftalardan 150 + 200 kredi ve Usta Sandık bonusu alındı, 400 SEP yazıldı, kayıt doğrulandı. Her koşuda sayfa yenilendi; miktarlar, hak edilmiş makbuzlar ve sandık kimliği korundu, yeniden al butonu yok, pageerror sıfır. Taban ve aday ödül farkları eşit.
- Görselde iki boyutta eski hafta etiketi ve alınabilir hedeflere bağlı bonus açıklaması kontrol edildi. Diğer ekranların tümü için görsel onay değildir.
