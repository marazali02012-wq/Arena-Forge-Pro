# Yaylı CI: gerçek çıkış karesindeki zemin

47747139494 / Arena: ilk Arbaletçi okunda ekran y farkı 2 px, ikinci okta 0 px; bitişteki ekran y farkı 0 px. 12 eşte de hasar ve zamanı eşit. Hatalı kıyas çıkış anını maçın son ekran konumuna göre düzeltmeye çalışıyordu. Artık her okun çıktığı karede o birimin gerçek zemin referansı ölçülüyor ve yere göre atış noktası aynı katı toleransla karşılaştırılıyor. Kare 7, 2.5 CSS px silah ucu sınırı, çıkış/varış/hasar koşulları korunuyor. Oyun HTML veya varlık değişmedi. CI yeniden çalıştırılıyor.
