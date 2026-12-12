# Astra RC1.3 — 3.60.325 kabul kayıtları

Resmî kaynak `0994046d329baa2f7fc1700b9155242adbe82290`. Sunucu dosyaları `7d3f131` ile aynı. Yerel çıktılar [resmî manifest](../../../yayin/rc1/RC1-MANIFEST.json) ve [QA kaydı](rc13-account-candidate.json) ile SHA-256 düzeyinde eşleşiyor.

- İstemci `f1fa8c4006581d935d6a198e6a17c32cb737d44a9908788c74eae742a7f5c0f5`
- Hakem `054266195f8c9fe2c5ddad47a5fb082dc8b0f9be459631a831be7d543dd64b36`

[325 maç kaydı](rc13-host-match.log) aynı çıktılarda daha önce alınmıştır. Yeni savaş çalıştırılmadı. Yerel hesap koruması testleri gerçek Google oturumu kanıtı sağlamaz. QA girişinde kullanıcı doğrulaması, bulut kaydı ve yeniden girişte ilerleme kontrolü açık.

## RC1.3 hesap korumalı aday c0f1cee

Paket f1fa8c40 ve hakem 05426619. Önceki test, istemci kopmayı gözledikten 22 saniye sonra bot sayısını okuyordu. Bu yöntem iletim ve zamanlayıcı gecikmesini ayıramadı. İlk koşuda bir bot kaydı görülünce erken devralma kabulü durduruldu. Yeni ölçüm yerel sunucudaki WebSocket kapanışı ile SQLite tetikleyicisindeki ilk bot kaydını karşılaştırır. Test döneminde üretim şeması değişmez.

İlk kayıt 25105 ms. Üçüncü koltuk döndü. Dört ayrı Chromium istemcisinde kazanan B. PostgreSQL maç sonucu ve dört koltuğun sırası eşleşti. Kimlikler yerel test girdileri. Google girişi bu maçın parçası değildi.

## Arşiv — RC1.2, 3.60.324

`four.log` ve `host-match.log` yalnızca eski sürüme aittir. 325 kabulünde sayılmaz.

2a8a376 + c2ee12c birleşik 11 kaynak, paket a02d7bb962c263f5c4e71d76149d4f9615b18883c9b6456adbfb0552570f409f.
Node 24, Chromium, native_rc.cjs ve kolosus/native.test.cjs. Dört ayrı tarayıcı sayfası ve hakem, yerel WebSocket, otomatik komutlar ve hızlandırılmış motor adımları. 3. koltuk yeniden bağlandı. Dört sonuç A, ikinci SQLite kaydı uygulanmadı. Fiziksel cihaz, gerçek hesap ve canlı ağ kabulü açık.

## Sunucu saatiyle ikinci maç

`host-match.cjs` gerçek yerel kuyruk, host, Chromium hakemi, dört ayrı Chromium sayfası, WebSocket ve SQLite ile çalışır. Yerel hesap kimlikleri ve başlangıç desteleri test girdisidir. RPC bağdaştırıcısı doğrudan tek kullanımlık PostgreSQL üzerinde afp_four_result çağırır. Harici kimlik ya da ağ kabulü sağlamaz.

Depo kökünden NODE_PATH (pg, ws, playwright), CHROMIUM, AFP_FOUR_HTML (hakem) ve AFP_PACKAGE_HTML (istemci) ayarlandıktan sonra çalıştırın.

```sh
yayin/rc1/fresh-pg.sh bash -ec 'node --test yayin/rc1/server-db-chain.cjs && node sunucu/qa/rc12/host-match.cjs'
```

İkinci maçta dört oyuncu da komut gönderdi. Üçüncü koltuk ayrıldıktan 22 saniye sonra bot kaydı yoktu. 30 saniye sonunda iki bot adımı vardı. Oyuncu aynı koltuğa döndü ve beş saniye boyunca yeni bot adımı kaydedilmedi. Dört istemci beraberlik bildirdi. PostgreSQL sonucuyla koltuk sırası eşleşti.
