# M46 Zehirci: hedefe bağlı şişe efekti, 24 eşli Canvas deneyi

Taban `9ae3938651170def15fc214fa08dd09d7f7a988e780e1ec13195cb3698a71de9`. Mevcut izole tarif `5a0bddca923041fe8dfe6b7701e285f5b395015c`, +425 bayt; aday `6f59625486e72d0c1992d3d7723ed7594c11e8ed1ef9a338867eba02a7724afc`. Önceki tarifin ters dönüşü korunuyor; bu commit oyun değişikliği değil.

- 740×360 ve 800×360, iki takım, üç koridor, yakın dostla/yakın dost olmadan: 24 eş. Gerçek Chromium Canvas ve oyun isabeti; dizilmiş birimler ve kontrollü doğrudan özel temas. Doğal maç kabulü değil.
- 12/12 yakın dost koşulunda stok şişe dostun üstüne çizildi. Adayda 12/12 gerçek zehirlenen rakibe çizildi (merkez farkı 5,59–6,05 CSS px). 12/12 yakın dost olmayan kontrolün tam Canvas PNG hash'i birebir aynı.
- 24/24 eşte tek kurban UID102 65→54, 2,7 DPS ve 3 sn süre; saldıran UID101, dostun 50 HP’si değişmedi. Çizim, simülasyon adımı ve sayfa hatası 0. Eşleme JSON üzerinden bağımsız yeniden hesaplandı; PNG bayt hash'i ve CRC, iki temsilî önce/sonra kesiti gözle doğrulandı.
- R1 disk dolana kadar 18 geçerli eş bıraktı (740 iki takım ve 800 dost). R2 yalnız 800 rakip için kalan altı eşi tamamladı; tam görüntü hash'i RAM’de, diskte küçük kesitler. R1'in kalan eşsiz/yarım görüntüleri sayılmadı.
- 740 doğal Sefer 3 ayrı `f488b7a` kaydında: üç gerçek zehir ancak uygun rakip-dost yakınlığı oluşmadı. Bu 24 test, kalabalık doğal maç, fiziksel Android veya ortak aday kabulü değildir. M43 ile eş kaynak değişiklik noktaları nedeniyle ortak aday tekrar doğrulanmadan birleştirilmez.
- Sahibiyle sınırlı ZIP: 3.621.120 bayt, SHA-256 `0779b472a9c9483fe916192112238f066094b64c8623986834b225e81db7773a`. Ana dal, canlı ve Play değişmedi.
