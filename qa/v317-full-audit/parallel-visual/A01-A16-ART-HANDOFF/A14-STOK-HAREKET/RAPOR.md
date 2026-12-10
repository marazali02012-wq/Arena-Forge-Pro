# A14 İskelet Kalkanlı — stok referansı

Kesin V320 `585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777`; `af37_iskelet_kalkanli`. Kaynak sağ yönlü biped bash rig: sol kısa kılıç, sağ kalkan. 740×360 ve 800×360, iki takım yönü, üç koridor, dört durum: 48 Canvas2D kontrollü koşu / 4.104 adet 16 ms adım, artı dört yakın mesafe emilim koşusu / 440 adım. Doğal maç, WebGL, gerçek Android değil.

- Kalkan ve eğik yürüyüşün yönü iki tarafta doğru. Arena zeminine yakın kahve/gri renk ve 38.32–41.51 px gövde ölçeğinde, kalkan konturu seçiliyor ama tutan el ve kısa kılıç üst üste binip kolay okunmuyor. Kalkanı büyütüp kafatasını örtme; el ile kalkan sapı ayrımını kontrastla koru. Yürüyüşte renderer pivotu şerit zeminiyle tam eşleşti; tek tek ayakların kaymadığını kanıtlamaz.
- Normal 12/12, iki vuruş -45’er, ilk t012 gerçek görüntüde. Kemik Duvarı 12/12 t032 gerçek 33 emilim (150 HP); yakın menzilde 4/4 t053 gelen 23 bütünüyle emildi, kalkan 10, HP 150. Mavi kalkan t033'te görünür, ayrı gövde/ekipman kimliği korunur. Kalabalık kardeş senaryosu ve kalkan tam tükenişi yok.
- 12/12 lethal t012'de stok mezar görünür, sonraki izde 68 örnek sabit pozisyon. Stok ömür alanı 2.45 s; fixture sonuna kadar var, tam yok oluş test edilmedi. 740 dost ve 800 rakip t018/t060 levhaları gerçek mezarı gösterir. Görsel kaynaklar, recovery ve canlı sürüm değiştirilmedi.

İlk fixture denemesinde yalnız test kancasının yerel değişkeni yanlıştı; stok hata sayılmadı. Düzeltilmiş kanca aynı SHA ile yeniden çalıştırıldı. [Özel kanıt](https://drive.google.com/file/d/15H7exEvCQGa3aG-d6sHGCzhzZ45duTfv/view), boyut 468.722 bayt, SHA256 `b189a261736245874a1442a658c146f7804ccc327b0bbf3435fe745db3dc5247`; taşıma ve erişim geri okundu.
