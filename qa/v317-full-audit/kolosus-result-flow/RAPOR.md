# H10 · Gerçek motor bitişinden kalıcı kayda, ardından dört ekrana

Önceki SQLite denetimi kayıt dosyalarını okuyordu. Bu koşuda dört tarayıcının kart girişleriyle oynayan gerçek yerel V317 motoru, boss HP 0 olduğunda kendi hasar kanıtıyla kayıt akışına bağlı. Yerel ağ katmanı yalnız güvenilir motor girdisinden öğrenir ve sonuç görüntüsünü dört koltuğa bakım/test veritabanı yazması başarılı olduktan sonra iletir. Hatalı kanıtta sonuç yayınlanmaz. Aynı bitiş tekrar geldiğinde önceki kimlik ve makbuz yeniden kullanılır.

740×360 ve 800×360 her koşuda gerçek vuruşlar 336 canı 0'a indirdi. Dört ekranda tek bitiş ve bir veritabanı sonucu/dört koltuk satırı doğrulandı. İkinci sıfır can yayını kayıt sayısını artırmadı. Bir ekran koptu ve aynı sonucu aldı. Yerel ağ işlemi kapatıldıktan sonra ayrı Python işlemi aynı SQLite dosyasından aynı kaydı okudu. Bu bir canlı sunucu yeniden başlatma testi değildir. Sayfa hatası 0. Node testinde kaydı reddedilen kanıtın sonuç görüntüsüne dönüşmediği, düzeltilen kanıtın kabul edildiği, sonradan pozitif canın reddedildiği ve yeni servis nesnesinin aynı sonucu okuyabildiği doğrulandı; önceki işlem yarıda kesilme testi yeniden geçti.

Kazanan takım, gerçek ödül ve hesap bakiyesi değişmedi. Üretim HTML'i, canlı, 1v1, Android ve Play değişmedi. Testte geçici veritabanı kullanılır. Geri dönüş: yalnız bu QA klasörünü kaldır.

`node check.cjs`; `QA_WS_MODULE=<ws-mutlak-yol> CHROME=<chromium> python browser.py <tam-v317-html> <çıktı> 740` ve 800. Sonuçlar ilgili coverage.json dosyalarındadır.
