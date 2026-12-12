# RC1.2 Astra yerel kabul kanıtı

2a8a376 + c2ee12c birleşik 11 kaynak, paket a02d7bb962c263f5c4e71d76149d4f9615b18883c9b6456adbfb0552570f409f.
Node 24, Chromium, native_rc.cjs ve kolosus/native.test.cjs. Dört ayrı tarayıcı sayfası ve hakem, yerel WebSocket, otomatik komutlar ve hızlandırılmış motor adımları. 3. koltuk yeniden bağlandı. Dört sonuç A, ikinci SQLite kaydı uygulanmadı. Fiziksel cihaz, gerçek hesap ve canlı ağ kabulü açık.

## Sunucu saatiyle ikinci maç

`host-match.cjs` gerçek yerel kuyruk, host, Chromium hakemi, dört ayrı Chromium sayfası, WebSocket ve SQLite ile çalışır. Yerel hesap kimlikleri ve başlangıç desteleri test girdisidir. RPC bağdaştırıcısı doğrudan tek kullanımlık PostgreSQL üzerinde afp_four_result çağırır. Harici kimlik ya da ağ kabulü sağlamaz.

Depo kökünden NODE_PATH (pg, ws, playwright), CHROMIUM, AFP_FOUR_HTML (hakem) ve AFP_PACKAGE_HTML (istemci) ayarlandıktan sonra çalıştırın.

```sh
yayin/rc1/fresh-pg.sh bash -ec 'node --test yayin/rc1/server-db-chain.cjs && node sunucu/qa/rc12/host-match.cjs'
```

İkinci maçta dört oyuncu da komut gönderdi. Üçüncü koltuk ayrıldıktan 22 saniye sonra bot kaydı yoktu. 30 saniye sonunda iki bot adımı vardı. Oyuncu aynı koltuğa döndü ve beş saniye boyunca yeni bot adımı kaydedilmedi. Dört istemci beraberlik bildirdi. PostgreSQL sonucuyla koltuk sırası eşleşti.
