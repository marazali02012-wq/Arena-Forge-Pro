# H10 · Dört koltukta ortak Kolosus canı: izole motor adayı

Eski izole oda sözleşmesi kullanıldı, mevcut 1v1 sunucusu veya oyun HTML'i değiştirilmedi. Yeni maç durumu oda gerçekten dört hazır koltuktayken açılır. Sunucu simülasyonunun geçerli vuruşları bir ortak boss canında sırayla birleşir. Eksik/geçersiz bir kare durumu kısmen değiştirmez; can sıfıra düşünce tek bitiş anı oluşur. Takım skorlaması ve oyuncuya ödül burada yok, yayın dengesi seçilmedi.

- Node: dört hazır koltuk, 2+2, tek can, tüm kareyi doğrulama, kopan oyuncunun aynı koltuğu ve canı koruması, sıfırdan sonra ikinci sonuç veya değişim yok, ayrı örnekler ayrı kalır. Mevcut oda 576 sıra kontrolü tekrar geçti.
- Yalnız 127.0.0.1 üzerinde 4 bağımsız WebSocket test istemcisi: dördüncü hazır olana kadar bekledi; hepsi aynı 100→67→0 canı gördü. B takımındaki 2. koltuk yeniden bağlanıp güncel 67'yi aldı. Hasar komutu sokete açılmadı; QA simülasyonu kareyi verdi. Test kimlikleri üretim girişi değildir.

Kullanım: `node check.cjs`; kurulu test ws paketiyle `QA_WS_MODULE=<yerel-ws-paketi> node loopback.cjs`. Bu tam oynanabilir dört oyunculu Kolosus, gerçek cihaza veya canlıya bağlama değildir. Sırada: bu akışa gerçek oyun eylemlerinin/ortak boss animasyonunun bağlanması, takım sonucu kurallarının doğrulanması ve tek ödül. Geri dönüş: yalnız bu klasör; ana, oyun, Play ve canlı etkilenmez.
