# V317 Arena 1v1 · Uzun bağlantı kesintisi

Aday HTML SHA256 `56fc91b8d440702c63b22076376bf91df7a243ccd5f9402e74e405e84d2af886`, iki ayrı 740×360 ve 800×360 Chromium istemcisi, yerel gerçek WebSocket ve test hesapları. Sunucu adayı SHA256 `6bcada581d0643832da9baee62bd5eabd19d635daf9576f8753b4cb1b47ba23a`. Gerçek sunucu/telefon değil.

- Maç başladıktan sonra 2. koltukta bağlantı kesildi, yeniden bağlanma denemelerine yerel testte izin verilmedi. Yaklaşık 9,5 sn sonra iki ekran da aynı aktif maçta, bot ve sonuç yok. 1. koltukta “RAKİP BAĞLANIYOR” görüldü.
- Sunucu 25,10 sn sonra hükmen sonuç verdi. Bağlı istemcide “HÜKMEN ZAFER” ve ek ödül yok, kopan istemcide “SONUÇ DOĞRULANAMADI” ve sıfır kupa/kredi/TP görüldü. İkisinde de 100 kupa ve 250 kredi değişmedi; yeni ödül/maç makbuzu veya test ödeme çağrısı yok. Kopan istemcinin kaydına zafer ya da mağlubiyet yazılmadı. Bağlantı açıldıktan sonraki 4 sn içinde ikinci maç veya bot başlamadı. Sayfa hatası yok.
- Görsel takip: aktif maçın yeniden bağlanma penceresinde yanlış “ARAMAYI İPTAL ET” düğmesi ve arama adımları görülüyor. Bu testte düğmeye basılmadı, davranışı henüz doğrulanmadı. Hükmen sonuçta kupa/ödülsüz mevcut kural değiştirilmedi.
- Önceki [kısa kopma](MOTOR-ISTEMCI-DONUS.md) ve [normal maç süresinin bitmesi](../h02-timeout/RAPOR.md) farklı senaryolar. Tam sayfa kapatma, canlı sunucu, Android ve Play açık. Oyun kaynakları değiştirilmedi.

[Yerel doğrulama](verify-reconnect-expired.py), mevcut H02 sunucusu ve `CHROMIUM` ile çalışır.
