# H10 · Eski PvE komutanı dört koltukta kendi kendine büyü atmasın

Dört koltuk için yerel kart botu önceden ayrılmıştı. Ancak eski PvE komutan adımı ayrı çalışıyor ve oyuncu onayı olmadan büyü çağırıyordu. Kontrollü 800×360 RED'de hiçbir koltuk komutu yokken komutan Yeşil Şifa attı, birimin canı 44,80 → 70,4256 oldu. Çağrı, yerel AI fonksiyonunun içinde gerçek büyü çağrısı olarak loglandı.

Yalnız işaretli, yerel dört koltuk boss oturumunda bu eski otomatik komutan adımı durduruldu. Eski PvE sihir olay döngüsü değil, sadece kendi kendine karar/komut verme adımı kapandı. 740×360 ve 800×360'ta aynı fırsatta sıfır otomatik büyü, can 44,80. Sonra açıkça çağrılan aynı motor büyüsü iki çözünürlükte kabul edildi ve hedefi iyileştirdi. Bu, dört oyuncu arayüzünde büyü komutunun tamamlandığı anlamına gelmez. Normal solo Kolosus kontrolünde komutan aynı eskisi gibi otomatik şifa attı.

Kapsam: kart ve boss'un kendi saldırı zincirleri korunur; eski PvE taş takviyeleri, canlı dört oyuncunun ayrı büyü kontrolleri, yayın ve fiziksel kabul ayrı. Ana oyun HTML, üretim ve ödül değişmedi. Geri dönüş: bu yerel QA katmanını kullanmadan kolosus-support-target adayına dön.

Tam maç izlemesi: önceki 800×360 adayında 4 otomatik Alayna büyüsü (2 al_dark, 2 al_clone). Yeni aday 740×360 ve 800×360 tam maçlarında 0 otomatik büyü, iki takımda da boss sarsıntısı, hesaplanan can 0 ve tek nötr sonuç.
