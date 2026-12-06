# Arena Forge V310 · Donma ve sersemletme göstergelerini ayırma

Yalnız test dalı `experiment/v310-simple-fx-cleanup`. Taban commit `fedab172972a5d7e8e92d55d6120d564b502a980` / HTML `5db329fc67647afed0ea24861a33a3657a0752a8215dc83aeb87b487dceb5b79`, aday `43c317a27ca64b13b338fef27aa28cf84b23ea1cbdc0384fdaedfd11f4e0fe0c`.
Ana/aktif oyun dalı, Play, canlı, 2D minyon ve saha varlıkları, kurallar aynı.

- Kök neden: ortak çizici her `stunUntil` süresinde üç düz sarı nokta basıyor. Sonsuz Ayaz’ın buz kabuğuna ve M09’un özel Cüce yıldızlarına ikinci bir işaret bindiriyor. Saf sersemlemede de noktalar can çubuğunun altında kalabiliyor.
- ALT3/V1 RED: aynı baş üstü konumda daha parlak kıvılcım da çubuğa takıldı. Buzu/yıldızı değiştirmek kaliteli yerleşik görseli bozardı. V2, sadece saf ortak stun için hedefin arka omzu yanında küçük yörüngeli üç yüzlü altın kıvılcımlar (düşük grafikte iki); buz ya da M09’un kendi yıldızları varken genel simge çizilmez. Taş Devi sersemletmesi buzdan uzun kaldığında geriye kalan süre görünür. Raid’in kendi atlası için mevcut istisna bırakıldı; Raid test edilmedi. [Riot: efekt ve oynanış okunurluğu](https://www.riotgames.com/en/artedu/visual-effects).
- Test: Fırtına Tokmağı (saf), Sonsuz Ayaz (donma), Cüce Kısa Çekiç ve donmayla beraber Kısa Çekiç, donma bitişini aşan yerel Taş Devi Yer Sarsıntısı, bağışık, ölüm ve hedef yok. İki takım, normal/düşük, 740/800×360: **32 eşli vaka / 3.040 motor adımı**. Eski/yeni birim HP/konum, donma/stun/zırh açığı bitişi, özel yıldızın ve buzun çizim izi bire bir. [Karşılaştırma](COMPARE.json), [gerçek kareler](PROOF.webp). Fiziksel Android/FPS, ağ ve tam maç ayrı.
- RED: son adayın test kopyasında buz kapısı kaldırılınca, donmuş hedefe 9 fazladan yüzey çizildi; doğrulama exit 1. [RED](RED.log). Geri dönüş için yalnız bu son çizim yamasını zincirden çıkar. `bash run.sh exact-badge.html out`.
- Sırada: ateş/zehir. Önce gerçekten aktif ve birbirine karışan iki hal; mekanik süre ve şifa korunacak.
