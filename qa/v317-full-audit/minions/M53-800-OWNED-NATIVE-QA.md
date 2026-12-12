# M53 Kırağı Dokuyucusu — 800×360 yerel maç kaydı

**Durum: TEST BEKLİYOR (kısmi gerçek maç kanıtı).** Bu commit yalnız QA kaydıdır; oyun yaması veya entegrasyon değildir.

- Aday HTML SHA-256: `f37c504f4733d335ab184c1e402f270c23a20219838debbd1017c8d340ec3d09` (110.614.080 bayt, kompakt atlas).
- Yeni, çevrimdışı misafir test profiline yalnız 135 test etkinlik mührü tanımlandı; kazanılmış bakiye değildir. Yerel mağaza arayüzündeki 9 işlemin her biri 15 mühür ve 3 doğru parça olarak kayda yazıldı. Son işlem M53'ü açtı; mühür 0, oyun kredisi değişmedi. Gerçek hesap veya ödeme kullanılmadı. Sahiplik ve 12 kartlık deste değişikliği stok arayüzden doğrulandı.
- Sefer 1: 37,348 saniyede doğal zafer (rakip portalları yıkıldı), 8 kabul edilen oyuncu kartı ve 5 BOT kartı. M53 oyuncu tarafından bir kez oynatıldı. JS, çizim ve simülasyon adım hatası yok. RNG, gerçek maç durumu, ekonomi ve motor değiştirilmedi.
- M53 kaynak izinde 3 gerçek düşman köklemesi ve 8 Canvas halka örneği. 8/8 merkez beklenen noktayla aynı. 6/8 örnek doğru aktöre ve beklenen boyuta bağlı. Son iki örnekte aktör seçilmedi; merkez aynı kaldı, halka çizim boyutu gözlemde 8,1648 px küçüldü. Bu yalnız geri dönüş yolu gözlemidir; tek başına hata hükmü değildir.
- Yanlış komşu aktöre bağlanma 0/8: aranan çakışma bu maçta yeniden oluşmadı. Yalıtılmış kaynak testi bu maçın yerine geçmez. Karşı takım, diğer koridorlar, 740×360, cihaz ve tam görsel kabul açık. Ürün yaması birleştirilmedi.

Özel kaynak ve ekranlar depoda yok. 5 girdili QA kanıt ZIP'i: 1.432.840 bayt, CRC temiz, SHA-256 `44afb15baa0992706a768009920139da103777db1ef28fa062490a0ff93279fb`.
