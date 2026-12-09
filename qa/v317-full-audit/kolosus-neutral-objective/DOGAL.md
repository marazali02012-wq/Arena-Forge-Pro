# Kolosus · tarafsız boss yamasıyla doğal iyileşme denetimi

[Kesirli kontrollü RED→GREEN](RAPOR.md) sonrasında aynı yama ve exact 591a4bb8… V317, [eski karıştırma/enerji sürücüsü](../kolosus-natural-sweep/make.py) ile tekrarlandı. İki koşuda el değiştirilmedi, iyileşme/hasar enjekte edilmedi; 4 bağımsız tarayıcıyı test pilotu oynattı. Her iki takım da Yer Sarsıntısı hasarı aldı, her dört koltuk geçerli kart oynadı ve hasar baştan sona ortak boss canıyla uzlaştı.

| Örnek | Kabul edilen kart | Boss canı ve iyileşme | Hasar / sonuç |
|---|---:|---|---|
| 740×360 · 317 | 11 | 336 → 0, iyileşme yok | 336, tek sonuç |
| 800×360 · 811 | 13 | 336 → 0, savaş kendiliğinden 3 × 8 can verdi | 360, tek sonuç |

İki koşuda 0 sayfa hatası, can yazım izinde solo portal eşleme yok. [Gerçek motor ve dört istemci kaydı](DOGAL-SONUC.json). 10,71 ve 16,96 oyun saniyeli yerel QA; dört insan, canlı, kazanan takım, hesap ödülü, 3 koridora yayılan uzun maç veya fiziksel Android kabulü değildir. Kesirli iyileşme yalnız diğer kontrollü koşuda tetiklendi.

Tekrar: önce QA klasörü kopyasına iki yamayı uygulayıp `python kolosus-natural-sweep/make.py`; ardından Chromium ve ws yolu ile `python kolosus-natural-sweep/browser.py <exact-html> <çıktı> 740 317` ve `800 811`. Hazır oyun kaynakları ve yayın dalı dosyaları yerinde değişmedi.
