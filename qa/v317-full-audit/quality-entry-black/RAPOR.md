# Q05: Arena girişindeki kararma ölçümü

Yerel, ağdan yalıtılmış Chromium. Misafir → Arena → Savaş → Savaşa Başla → eşleşme süresi → mevcut bot savaşı. Gerçek düğmelere basıldı; motor doğrudan çağrılmadı. Canlı rakip ve gerçek Android testi değil.

- 740×360: 17 örnek kare, %95 karanlık eşiğini aşan kare 0; en büyük örnek aralığı 367 ms.
- 800×360: 16 örnek kare, %95 karanlık eşiğini aşan kare 0; en büyük örnek aralığı 456 ms.
- Kuyruk kalkışı ve savaş HUD'ı iki ölçüde tarayıcıda aynı milisaniyede kayda geçti. Saha ve doku hazır; görünür sayaç. [Geçiş kareleri](GECIS.webp) · [Ölçümler](result.json).
- Karanlık ölçütü: küçültülmüş ekranın en az %95'inde her RGB kanalı ≤28. Örnekler arasında tek bir ara kare kaçabilir. Bu koşullarda bir saniyelik tam kararma görülmedi; fiziksel Android, canlı eşleşme ve diğer modlar açık. Oyunun kaynak, süre ve yerleşimi değiştirilmedi.
- Ön deneme, deste ekranındaki ikinci başlatma düğmesi olmadan maça ulaşmadı. Ağ almaçlı WebSocket denemesi tık geri bildiriminde takıldı; doğrulanan koşuda yerel dış ağ engeli ve gerçek düğme merkezi kullanıldı.
- Kaynak SHA256 `54025e57e5bb647e29f7d74cfe2e37bba028cfa68120193c437afae3aac438e4`. Tekrar: `CHROME=/path/to/chromium python verify.py V317.html safe entry`.
