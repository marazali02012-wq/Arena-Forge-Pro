# V317 B06 | Arkadaşlık kalkınca özel mesaj ekranı temizleniyor

- Dal: recovery/v317-full-audit; başlangıç a9b518e605821c23529eda9f4d49f5d2271fe250.
- Kök neden: arkadaş listesi yenileniyordu ancak listede artık olmayan açık alıcı (dmWith), mesajları ve yazma alanı eski durumda kalıyordu. 740×360 ve 800×360'da eski adayın yazma alanı açık kaldı; RED logları ekte.
- Yeni bir yöntem yazılmadı: onarim-v310/patch-social-dm-selection.py içindeki arşivlenmiş düzeltme güncel V317 adayıyla birleştirildi. Beş benzersiz değişiklik ters uygulanınca önceki HTML eksiksiz dönüyor. Sadece sosyal istemci betiği değişti; Node sözdizimi kontrolü geçti.
- Önce SHA256: 7897faa621ea22cabbeb1c8410ca0650a975fefd79616cad02ee1e02afaa47d0. Sonra: fcc98a7e5134d8525cf8a0696497c68dc5b2eb91b48cc797ed9a2328b39c708a.
- 12/12 + 12/12: Chromium iki ayrı oturumda, normal davet/kabul, DM, genel sohbet, kesinti ve yeniden deneme korundu. Reddetme iki listeden düştü; arkadaş kaldırılınca açık alıcı ile taslak temizlendi, gönderme durdu. Engelleme listesi güncellendi ve mevcut genel mesaj kaldırıldı, engel kaldırılabildi.
- Görsel denetim: before/after ve before-800/after-800 görselleri gerçek adayın sosyal panelini gösteriyor (yalıtılmış ve benzetilmiş sunucu verisi). Düzen aynı, kaldırılan alıcının mesajları ve etkin gönder düğmesi artık yok.
- Sunucu denetimi: bu dalda listelenen iki SQL dosyası kupa/sıralama kapsamına ait. Arayüzün atıf yaptığı AFP_SOSYAL_KURULUM.sql aktif Git ağacında yok; bu, canlıda fonksiyonların olup olmadığını kanıtlamaz. Canlı RPC ve gerçek Android kabulü ayrı açık. Play, canlı ve ana dal değişmedi.
- Geri dönüş: bu adayı kullanmamak ve başlangıç SHA256'lı adaya dönmek. Sıradaki bağımsız iş B01 savaş motorunda 7 enerjili dev geçişi, hasar tepkisi ve adım kayması.
