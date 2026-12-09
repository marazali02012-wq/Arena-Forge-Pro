# H10 · Yanma hasarının kaynağı ve boss iyileşmesi

İzole V317 dövüşünde önceki ölçümde kime ait olduğu çıkmayan hasar tekrar üretildi. 740 ve 800 açılımında 11 ve 8 puan, süreli hasar çağrısından kaynaksız geldi. İzlenen V317 Ruul yanması süreli etkiyi oluştururken saldıranın kimliğini kayda geçirmiyordu. Ayrıca ilk 740 tekrarında boss iyileşti; bu yüzden 336 başlangıç canı, toplam uygulanmış hasarın üst sınırı değildir.

Yalnız denetim kodunda, gerçekten yeni oluşan Ruul etkisiyle onu uygulayan koltuk ilişkilendirildi. Aynı etkiyi yenilemek önceki sahibini değiştirmez; kaynağı bilinmeyen başka etki hâlâ kaynaksız kalır. Hasara verilen yerel motor seçenekleri, yanma olasılığı, süre ve hasar değeri değiştirilmedi. Boss canındaki gerçek artış ayrı izlendi. Son kontrol: toplam hasar = ilk can + gerçek iyileşme - son can.

- 740×360/800×360: gerçek motor ve dört kart girişi, toplam 336 hasar; takıma yazılamayan 0. 740'ta 7, 800'de 12 gerçek Ruul yanma puanı doğru koltuğa yazıldı. İki rastgele dövüşün A/B toplamları farklıdır; kazanan atanmamıştır.
- Ayrı 740 kontrolünde gerçek motor iyileştirme çağrısıyla 20 can geri verildi. 336 + 20 = 356 gerçek hasarın tamamı hesaplandı, kaynaksız hasar 0. Bu 20 can yapay test girdisidir, doğal iyileşme iddiası değildir.
- Önceki 740 tanı koşusu toplamın 336'yı aştığını gösterdi ve eski mutabakat şartında durdu. FIRST-740-RED.log ve BASE-800.log saklandı. Düzeltmenin yalnız kontrollü Orman Okçusu dövüşünde doğrulandığı not edildi.
- Canlı, Play, 1v1, takım galibiyeti ve ödül değişmedi. Geri dönüş: yalnız bu QA klasörünü kaldır.

Test: `node check.cjs`; `QA_WS_MODULE=<ws-mutlak-yol> CHROME=<chromium> python browser.py <tam-v317-html> <çıktı> 740` ve 800. Pozitif iyileşme kontrolü için `QA_HEAL=1`; gerçek motor iyileştirme çağrısı yalnız QA koşusunda kullanılır.
