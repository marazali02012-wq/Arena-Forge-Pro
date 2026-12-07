# Arena Forge Pro V311 · Savaş ekranı okunurluğu

- Dal: `experiment/v311-combat-readability`. Taban: `f7d1349064aace9691d88c3817ca45bb2f03f23a`.
- Referans: [Nordeus'un yayımladığı Heroic: Magic Duel savaş kesiti](https://engineering.nordeus.com/heroic-magic-duel-deep-rl/). Otuz saniyeden sıralı 20 kare incelendi. Efekt geçince birimler ve koridorlar yeniden okunaklı; kart yerleşiminde ilgili alan kısa süre vurgulanıyor. Bizim Kule ve Yankı kayıtlarında sayılar birimlerin üstünde üst üste yığılıyor.
- Değişiklik: `apply.py` kalabalık sahnede ekranda aynı anda en fazla 7 (düşük ayarda 5) sayı gösterir. Yakın kümelerde eski ve küçük sayılar elenir, büyük/yeni olaylar öncelik alır. Durum etiketleri korunur; gerçek hasar, iyileştirme ve beceriler değişmez. Hikâye boss duyurusu mevcut “bossu yen **veya** rakip portalını yık” kuralıyla eşleşir.
- [180 maçlık taban denetimi](https://github.com/marazali02012-wq/Arena-Forge-Pro/actions/runs/47733943667): 9 modda 20'şer tam motor maçı; her mod 10 normal + 10 düşük ayar. 180 kısa kayıttan üç sıralı kare çıkarıldı; dokuz temas tablosu yeniden üretildi. Tam kayıtların her saniyesinin elle izlendiği anlamına gelmez.
- Yama sonrası: Kule, Gökyüzü ve Yankı aynı test tohumu ve kart seviyesiyle normal/düşük ayarda önce/sonra çalıştı: 6 karşılaştırma, 12 tamamlanmış koşu. Sonuç, portal canları, komut dizisi ve kaydedilen ilerleme eşleşti (Yankı'nın duvar saatine bağlı kimliği hariç). Kontrollü kalabalık kesitte 16 sayı → 1, durum etiketi ve 17 olay korundu; sakin kesitte 3 → 3. Hikâye adayı bir ek maçta oyunu tamamladı.
- Görsel: [Kule, aynı oyun anı: önce/sonra](tower-before-after.jpg). Android cihaz testi, APK/AAB üretimi, ana dala birleştirme ve Play yayını yapılmadı. Bir sonraki görsel kontrol: kalabalık birlik dizilimi ve büyü hedef göstergesinin efekt başlamadan okunabilirliği.

## Tekrar çalıştırma

[180 maç iş akışındaki](../../../.github/workflows/v311-180-matches.yml) “Reconstruct exact isolated candidate” adımı, giriş olan `candidate.html` dosyasını üretir (`e8fb3e42…`). Aşağıdaki komutları bu dizinden, Playwright ve Chromium kurulu ortamda çalıştır:

```sh
base=/tmp/afp-candidate/candidate.html
new=/tmp/afp-candidate/readability.html
python3 apply.py "$base" "$new"
echo "578fe00ea5c89c52a969d9122fbcd68e8bcdf9f08ce187b3ccbdd94ab275881e  $new" | sha256sum -c
export B=/path/to/chromium
node test.cjs "$base" before tower:51150:14 sky:51150:14 echo:51150:14
node test.cjs "$new" after tower:51150:14 sky:51150:14 echo:51150:14
LOW=1 WIDTH=740 node test.cjs "$base" before-low tower:51150:14 sky:51150:14 echo:51150:14
LOW=1 WIDTH=740 node test.cjs "$new" after-low tower:51150:14 sky:51150:14 echo:51150:14
python3 verify.py before after before-low after-low
```
