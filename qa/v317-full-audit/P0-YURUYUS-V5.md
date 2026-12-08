# P0 — Taş Devi V5 (QA-only, kabul edilmedi)

Giriş: V4 HTML SHA256 1a5ede32990b8a792b857108c231cc2aecbf309ab82e62a3b303ba8663c0591c. V4 gövdesinin kaydı YURUYUS-V4-SAHNE.webp görsel olarak incelendi; mavi-altın tasarım korunuyor. Kayıtlı ölçümlerde V4 kısa havada kalma sapması yaklaşık -3.24/-3.23 px, önceki gövdede -2.30/-2.34 px. V4 final değildir.

Kök neden adayı: iki destek ayağının en derin örneğine göre tüm iskelete ortak yükseklik düzeltmesi diğer desteği yukarı kaldırabilir. V5 yalnız hedef yükseklik hesabını iki destek ayağının orta değeriyle değiştirir; tek ayakta önceki hesap aynıdır. Mevcut yumuşatma, ritim, görsel ölçek, hasar, hareket, boss/özel yetenek ve varlık dosyaları değişmez. Bu matematiksel hipotezdir; gerçek zaman dizisinde doğrulanması gerekir.

Yerel kontrol: Python syntax başarılı. İlk izole test çalıştırıcısı JS 'new' anahtar kelimesini fonksiyon ismi olarak kullandığından syntax RED; test çalıştırıcısında isim düzeltilince 9 örnek assertion ve 4225 iki-ayak koordinat kombinasyonu PASS. Bu yalnız hedef düzeltmenin matematiksel testi, oyun motoru, yumuşatma, video, dönüş veya fiziksel Android kabulü değildir.

Yama commit 032a862621bf8b30c7136e014e2c509cf721b988. QA workflow commit 4518c544fb0b0f333931a65a6a4bda128e54f73f. İki dosya GitHub'dan geri okunup içerik eşitliği doğrulandı. İlk workflow sorgusu boş; CI başladı/başarılı denemez. Yerel git github.com DNS RED. Gerçek HTML rekonstrüksiyonu, 740/800 video, başlangıç/duruş/dönüş, iki takım x iki çözünürlük, saldırı/özel yetenek/darbe/ölüm regresyonu, Android açık. V5 yalnız QA adayı. Oyun HTML'sine/paketlemeye uygulanmadı. Geri dönüş: apply-new-stone-walk-v5.py çalıştırılmaz; V4 ve V316 aynı kalır. P0 açık; P1'e geçme.
