# Arena Forge · M01–M59 eski FBX/efekt serisi ve V316/V317

Kullanıcının işaret ettiği iş, son M01 GIF/2.5D denemesinden ayrı. `experiment/v310-simple-fx-cleanup` dalının 228d032538938460a4bc9d321f2f8081afe55c32 ağacında M01–M59 numaralarının 59/59'unda kayıt veya yama var. Bunlar 59 tam gövde FBX seti değildir. Örneğin M03 yay kolu ve ok çıkışı, M30 özel atışta bilek, M56 tokmak, M58 çene, M59 zincir başlangıcı. Normal yürüyüş, normal saldırı, darbe veya ölüm bazı kayıtlarda bilinçli olarak aynen bırakıldı.
 
- [M03 yay](https://github.com/marazali02012-wq/Arena-Forge-Pro/blob/228d032538938460a4bc9d321f2f8081afe55c32/qa/v310/m03-fbx-bow/REPORT.md)
- [M30 Ateş Elementali](https://github.com/marazali02012-wq/Arena-Forge-Pro/blob/dd9a46fd334d2a8fb28fa9512117568e20f84c4d/qa/v310/m30-fbx-fire/REPORT.md)
- [M59 Zincir Kıran](https://github.com/marazali02012-wq/Arena-Forge-Pro/blob/8df4cd148c5dbfdddfddc3c496e9313dad103a32/qa/v310/m59-fbx-chain-hook/REPORT.md)
- [V311 2B ortak kol çizimi](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/8302461a0d743c7b467b5048dc0f5e2d2c20a289) ayrı iş: 35 ortak kol, 1 özel pilot, 23 mevcut atlas olarak raporlandı; bu işte yeni FBX yoktu. V316 ve V317 kendi `afBatchDraw2D` çizicilerini içeriyor; bu kanıt eski V311 yamasının birebir taşındığı iddiası değil.

Doğrulama: Eski yamalardan okunmuş, 10 farklı karta ait 19 özgün hareket/bağlantı simgesi hem eldeki V316 AAB'nin içinden okunan birebir HTML'de hem V317 adayında 0 kez geçti. Kapsam: M01, M03, M09, M15, M30, M35, M48, M56, M58 ve M59. Bu, örneklenen deney kodlarının o adaylara aynen taşınmadığını gösterir; aynı benzer görselin başka yolla uygulanmadığını veya geri kalan 49 kartı ayrı ayrı doğrulamaz. Play'deki kullanıcının kurulu sürümü okunmadı. Fiziksel cihaz, doğal maç ve kaynak aktarımı bu denetimin kapsamında değil.

Tekrar: `python check.py V316.aab V317.html`. Oyun dosyaları, canlı ve Play değişmedi; birleşim/geri dönüş yapılmadı. Geri kazanım istenirse tüm V310 dalını karıştırmak yerine kartın ana hareketi ile özel efektini ayırıp mevcut V317 üzerinde küçük yamalar ve önce/sonra savaş örneğiyle ilerle.
