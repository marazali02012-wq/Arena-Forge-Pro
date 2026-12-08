# H02 · Tam WebSocket sunucusunda sonuç sırasında bağlantı dönüşü

Güncel V317 kalite adayından bağımsız yerel sunucu kapısı. Özel kaynak commit 6be25e5bbb3471ef68896626e134787d7fda77de, Git blob 324d891a17a559e8013bcda0c88279010cd46fa1; Node 24 ve kilit dosyasındaki ws 8.23.0. İlk npm kurulumu önbellek yazma yolunda başarısız; yazılabilir /tmp önbelleğiyle temiz kilitli kurulum başarılı. Özel tam sunucu kodu bu depoya eklenmedi.

İki mevcut B02 yaması tam kaynağa art arda uygulandı, ters fark birebir ve Node sözdizimi doğrulandı. Stok SHA256 7c1235002d3f86339da5fcf2363f001e6369da692e6c1991f612555c3efd77e1; aday da5b0381bff5d96b44f5728d2d949c651ed50fd2eda07f6161109818f1654c9d. Testte listen loopback'e sabitlenir; iki bağımsız WebSocket, mevcut Bayrak sonuç fixture'ı, yerel sahte kimlik/SQL adaptörü. Bu, doğal oynanmış maç, gerçek kullanıcı, Supabase kaydı veya fiziksel cihaz değildir.

- Stok RED: ikinci koltuk kopar, ilk koltuk sonuç gönderir, 8,4 sn sonra (8 sn sonuç beklemesi geçer ancak 25 sn dönüş hakkı açıkken) aynı hesap dönmek ister. Dönüş reddedildi: rejoin_not_available.
- Aday GREEN: aynı hesap aynı koltuğa döndü; önce sonuç yoktu, ikinci rapordan sonra A zafer/B mağlubiyet. Bir kupa saklama çağrısı; fixture makbuzları +25/-20. Sonuçtan sonra ikinci dönüş ve yeniden gönderimde aynı sonuç kimliği, ikinci kupa çağrısı yok.
- Yalnız yerel taşıma kapısı kapandı. Gerçek V317 istemciyle doğal maç, gerçek SQL/ödül ve fiziksel cihaz kabulü açık. Ana dal, canlı sunucu ve Play değiştirilmedi.

Tekrar: özel sunucu kaynağının aynı sürümü ve kilitli bağımlılıklarla, patch dosyalarını yanına koy, B02 race builder ve grace patch ile candidate-server.js oluştur. Bu klasördeki extend-test.py, özel deponun test/e2e_trophy_authority.test.js dosyasından aynı test klasöründe late-reconnect.test.js üretir. Komut E2E_AUTH=1 AFP_QA_VARIANT=stock|candidate node --test test/late-reconnect.test.js; stok çıkış 1, aday 0. Geri dönüş: iki yama uygulanmaz.
