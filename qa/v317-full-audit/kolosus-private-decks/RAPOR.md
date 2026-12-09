# H10 · Dört deste ayrı kart kimliğiyle çalışıyor

Önceki yerel Kolosus denemesinde el ve enerji ayrıydı fakat kart numarası tek ortak haritadan okunuyordu. Koltuk durumuna ayrı kart haritası bağlandı; motor hamleyi işlerken yalnız o koltuğun haritasını kullanır ve sonunda yerel ekranın önceki haritası geri yüklenir. Kontrol için V317'deki aynı 12 kart havuzu dört farklı sırada dizildi; kartlar uydurulmadı veya değerleri değiştirilmedi. Gerçek hesaplar ve farklı kaydedilmiş deste bileşimleri bu testin konusu değil.

740×360/800×360: dört ayrı tarayıcıda Kart 1 seçildi. 1. koltuk Kılıçlı Asker, 2. Orman Okçusu, 3. Cüce Savaşçı, 4. Dövüş Ustası çıkardı. Gerçek motorun birim türü, sahibi, koridoru ve yerleşim tarafı doğrulandı. Bu kartların dördünde de oyundaki gerçek bedel 2 ve yalnız ilgili koltukta düşüldü. Her deste 12 kart, açılış eli 5; başka koltuğun kartı kaybolmadı. Tekrar ve yeniden bağlanma geçti, sayfa hatası 0. Görselde gerçek saha sonucu var; denetim ekranında kart adı değil test numarası kullanılır.

Canlı, Android/Play, 1v1 ve üretim HTML'i değişmedi. Tam doğal 2v2, gerçek hesap desteleri, kazanan kuralı ve ödül açık. Geri dönüş: yalnız bu QA klasörünü kaldır. Test: `node check.cjs`; `QA_WS_MODULE=<ws-mutlak-yol> CHROME=<chromium> python browser.py <tam-v317-html> <çıktı> 740` ve 800.
