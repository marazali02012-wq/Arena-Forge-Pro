# B07 · Sandık metni değişiklik koruması kabul edilmedi

- Eski updateChestUI işlevi saf Node koşusunda değişmeyen metinleri yeniden yazar. Kontrollü sekiz güncellemede eski sürüm 24 yazım yaptı; aday 8 yazım. Değişen yuva, sayaç, hazır durumu ve yan tick korunuyor.
- Ancak gerçek V317 HTML'nin mevcut Sandık Odası yolunda (740×360 ve 800×360, menü → savaş → menü → Sandıklar) eski ve aday ayrı ayrı **0 aynı değer yazımı**, 2 gerekli değişim gösterdi. Dört çalışmada tarayıcı hatası yok. Gerçek dört karede düzen ve yuvalar aynı.
- Sonuç RED: bugün kullanılan yolda fayda ölçülmedi. Bu yama V317 adayına alınmadı; RAM/FPS kazanımı veya ekonomi düzeltmesi olarak sunulmaz. Sıradaki adım gerçek menü/savaşta tekrarlanan metinleri çağrı yerine göre ölçmek.
