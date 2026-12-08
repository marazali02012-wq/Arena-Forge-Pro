# H02 · Kupa SQL işlevi yerel PostgreSQL

B02'nin kaynak Git blob'u `a766e53cb2e832a9bc0cfce3b3dfc1d200868ff8`; önceki [aday üreticisi](../b02-trophy-atomic/build.py) ile aynı yama çıkarıldı. [PGlite](https://pglite.dev/docs/) 0.6.3 üzerinden gömülü PostgreSQL'de gerçek SQL çalıştı. Deneme rolleri ve yerel bellek veritabanı kullanıldı; Supabase, gerçek kullanıcı veya canlı ekonomi erişimi yok.

1. Normal sonuç gerçek SQL'de 100→125 ve 100→80; iki işlem satırı.
2. Aynı sonucu tekrar istemek yeni işlem yazmadı.
3. Beraberliğin iki kaydı var, kupa farkı 0 ve iki bakiye 100.
4. Mevcut 45 saniye SQL alt sınırına göre 44 saniyelik deneme reddedildi. Son defterde dört satır var.

[Çıktı](SONUC.json). Bu, tarayıcı + WebSocket akışının gerçek veritabanına bağlandığı test, eşzamanlı yük veya fiziksel cihaz testi değildir. Özel SQL dosyası bu projeye eklenmedi. Aynı kaynak `stock.sql`, aday `settlement.sql` ve PGlite 0.6.3 ile `node settlement-smoke.mjs`.
