# Q04 / H04c: Delüks sandıkta üç kartın yerleşimi

- Kaynak: `d525709f1b81bf022caed10437745b15259b2438` sandık adayı (`fb47492c…`).
- Aday HTML SHA256: `6748de5e1b17395894f5b02b110afbc246711698b1e47d470aff9e03c4e0292c`.
- RED: 740×360 önceki adayda ilk ödül kartı x=198,52'de başlıyordu, açık sandığın sağ sınırı x=253,50. Yaklaşık 55 px yatay örtüşme; ilk kart sandığın önüne çıkıyordu. İki CSS seçici denemesi tek başına bunu değiştirmedi; tarayıcı hesaplanan yerleşimde eski tam genişlik ortalamasını uyguluyordu.
- Düzeltme: Yalnızca ödülü başarıyla kaydedilen sandık animasyonunda, yatay genişlik ≥650 px iken kartlar sağdaki ayrı bölgeye yerleşir. Var olan kart çıkış noktası ölçümü, sandık çizimleri, animasyon, depo ve ödül hesabı korunur. Genel ödül ekranları ve dar ekranların eski düzeni değiştirilmedi.
- Önce/sonra: [İki ölçüden gerçek oyun kareleri](KARSILASTIRMA.webp). Kart portreleri rastgele ödüle göre değişebilir; karşılaştırma konum içindir.
- Kontrollü Chromium: 740×360 ve 800×360; Basit (75 kredi, 1 kart), Usta (175 kredi, 2 kart), Delüks (350 kredi, 3 kart). Sayaç dolmadan ve kayıt reddinde ödül/animasyon yok; ödül ve açılma sayacı bir kez kaydedilir, sıradaki sandık korunur, yeniden açınca tekrar ödül yok. Hareket azaltma davranışı da kontrol edildi. Kartların açık sandığa ve ödül yazısına binmediği piksel ölçümüyle doğrulandı.
- Tekrar üretim: `python apply.py ONCEKI.html candidate.html`, ardından `CHROMIUM=/path/to/chromium python verify.py`. Test gerçek düğmeleri kullanır; sandık hakkı ve son 2,7 saniye test kurulumu ile hazırlanır. Tam bekleme, doğal maçtan Delüks kazanma, fiziksel Android, diğer ödül ekranları ve yayın onayı açık.
- Geri dönüş: Bu tek aday yamasını kaldır veya `d525709f…` girdisine dön. Canlı sürüm, ana dal ve Google Play değişmedi.
