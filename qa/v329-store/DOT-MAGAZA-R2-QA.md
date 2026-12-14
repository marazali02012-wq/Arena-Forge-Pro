# V329 mağaza R2 — paket içeriklerinin okunurluğu

Referans: [Heroic arayüz sanat yönetmeninin mağaza ve teklif çalışması](https://dreamaze.artstation.com/projects/lVmZYe), [Supercell Pass Royale ürün içeriği](https://store.supercell.com/clashroyale/product/pass-royale/2acabf79). Yalnız hiyerarşi örneği alındı; dış varlık, fiyat veya satın alma mekanizması taşınmadı.

R1 HTML SHA-256: `3a82ab142234f4a8ffa2f0d2e04675a456493862ae5143373c930595aebabfe3`  
R2 HTML SHA-256: `f524b8d9a128a21011d29ff443dc554e67988cf3a39c276c54a7dd6556b7bf9b`

- Dört pakette kredi ve minyon parçası ayrı grup, beş rün sınıfı ad ve miktarla okunur etiket. Premium 5.000 kredilik oyun içi seçenek TL önizlemesinden görsel olarak ayrı.
- Yalnız mağaza kartı içerik yerleşimi değişti. Tutarlar, SKU, rün miktarı, satın alma/ödül davranışı, simgeler ve iki kapalı satış bayrağı byte/işlev denetiminde korundu.
- Eski aday yeni düzen testi RED, R2 GREEN. Fiyat 16/16, satış kapısı/oyun içi kredi 17/17. Gerçek yerel Chromium 740×360 ve 800×360: beş düğme doğru etiketli ve kapalı; ilk sıradaki ilk düğme y311,13 altında bitiyor (panel sınırı y334); kaydırma 0→322→0, sayfa hatası yok.
- Fiziksel Android ve gerçek ödeme denenmedi. V328 Alpha, Play, canlı servisler, ekonomi ve satış ayarları değiştirilmedi.
- Geri alma: R1 hash'li HTML'ye dön. Özel oyun kaynakları, ekranlar ve geri-alınabilir yama yerel adayda saklandı, public depoya eklenmedi.
