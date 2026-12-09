# V317 B07 · Savaş tanı kayıtlarını sınırlama

Kök: ekranda görülebilen tanı son 200 satırla sınırlıyken, eski tekrar önleme Set'i kapanan maçlardan benzersiz minyon kimliği+uyarı anahtarlarını tutmaya devam ediyordu. Ayrıca yeni maçın zamanı sıfırlanınca eski maçın sonraki denetim anı kalıyordu. Bu, yeni maçın ilk saniyelerindeki uyarıları gizleyebiliyordu.

Yeni kayıt anahtarı gerçek minyon nesnesi; WeakMap eski minyonları bellekte tutmaz. İlk maç başlangıcında sayaç ve geçici tanı tabloları sıfırlanır. Son 200 kullanıcıya/QA'ya dayanak tanı satırı korunur; oyun hareketi, isabet, çizim, FPS ayarları ve ödül koduna dokunulmadı. Bu bir güvenilirlik/üst sınır düzeltmesidir; toplam RAM tasarrufu ölçülmedi.

RED: oyun kaynak fonksiyonlarının Node'da kontrollü çağrısında yeni maçın .10 saniyesinde eski UID ile gerçek uyarı çıkmadı. GREEN: yeni maç saati ve yinelenen kimlik bağımsız; aynı yaşayan minyon/aynı neden tek kayıt; 5.000 farklı tanı sonucunda son 200 kayıt. Test gerçek fonksiyonlarla, yapay olay girdileriyle; fiziksel cihaz veya tam maç regresyonu değildir.

Girdi SHA a6cfc4d2…; aday dd8e57f5… . Geri dönüş için bu SHA-korumalı adım atlanır. Önceki exact adayın 10 maç koşusu bağımsız, oyun yükünü etkileyen iki eşzamanlı tarayıcı çalıştırılmıyor. Canlı, ana dal, Play ve AAB yok. B07/H16 açık.
