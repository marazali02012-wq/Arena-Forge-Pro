# M43 adayında WebGL kaybı ve dönüş / 740×360 ve 800×360

**Yazılımsal SwiftShader laboratuvarında her iki boyutta 21/21 kontrol geçti.** Varsayılan WebGL açılışı, fiziksel cihaz, FPS, gerçek maç veya yayın onayı değil.

- Aday SHA-256 `9ae3938651170def15fc214fa08dd09d7f7a988e780e1ec13195cb3698a71de9`. Üç M43 düzenlemesinin tersinde unpruned `bb5644046840fb34c8e6b80e56da323f2a600efae54ccd616020b8229d93eef9` birebir. İki mevcut üretim WebGL koruması eşleşti. Bellekte 16 tersine çevrilebilir QA gözlemi; gözlemler çıkarıldığında aday birebir. Sunulan laboratuvar baytları `6ab07194b34c9c1f29dbd77c0c593f18b973acbded0aedf6cda9ed0efbf6f593`; HTTP akışı ve tarayıcı yanıt başlığı doğrulandı.
- Sabit yerel Sancak laboratuvar sahnesi; yazılımsal bağlamı yalnız test açtı. Her boyutta önce gerçek WebGL piksel birleşimi, sonra bir gerçek `webglcontextlost` ve bir `webglcontextrestored` olayı. Kaybın ilk karesinde üç iskeletli karakter Canvas üzerinden görünür, A06 atlası görünmeyi sürdürür. Geri yüklemeden sonra gerçek WebGL pikselleri yeniden görünür. Sayfa hatası yok.
- Her boyutta 23 orijinal PNG SHA-256 doğrulandı. Özel azaltılmış kanıt arşivi 8.973.672 bayt, CRC 11/11, SHA-256 `5d0e4d6cec75647b7d69ef601a9826ad2fa7d12961a57e177011f3f0986db11a`; altı örnek kare, iki tam sayısal rapor ve koşucu bütünlük kaydı. Tarayıcı kapatıldı. Depoya yalnız QA metni eklendi.
