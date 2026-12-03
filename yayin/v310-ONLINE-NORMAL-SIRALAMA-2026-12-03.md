# V310 03B · Doğal maç bitişi, ödül ve sıralama

- Test edilen aktif commit `fa60020cb378f38699b1f954e0fe144844b57572`; HTML SHA256 `ce47a76e0072c4e6e3da95fd60b3636607c74f9e6e5897273af2376a766ebf09`. Bu aşama yalnız rapordur, oyun kodu değişmedi.
- **Normal yerel Arena maçı:** gerçek WSS kaynak commit'i `6be25e5bbb3471ef68896626e134787d7fda77de`, iki ayrı Chromium profili, izole hesap/kupa adaptörü. Oyun iki tarafta ortak oda ile başladı; altı portal göstergesi 39819. 11 geçerli kart hamlesi (7/4), pes etmeden yaklaşık 35,52 saniyede devrilen portal ile tamamlandı. İki tarafta aynı bitiş saati, biri `ZAFER!`, diğeri `ÜSSÜN DÜŞTÜ`; bir sunucu kupa işlemi ve bir sonuç/istemci. Test adaptörünün bildirdiği kupalar 125/80. Sonuç ekranlarında normal ödüller iki tarafın sonucuna uygun göründü. Sayfa ve savaş motoru hatası yok.
- **Sıralama (ayrı izole test):** aktif daldaki `sunucu/supabase/v309_trophy_leaderboard.sql` gerçek yerel PostgreSQL motorunda (PGlite 0.6.1) yürütüldü. Beş kontrol: kupa ve seviye sırası, eşit sıranın paylaşılması, yasaklı profilin dışlanması, ilk sayfanın dışında kendi sırasını görme ve güncelleme. Aynı uygulama sıralama ekranı bu yerel SQL'den iki gerçek sorgu yaptı: 80 kupada 4/4, sonra izole test verisinde 145 kupada 1/4. Bu, canlı sıralama değişikliği veya test maçının canlı sıralamaya yansıması değildir.
- Görsel: `ArenaForge_Normal_Mac_Siralama_Denetimi.jpg` (ChatGPT eki).
- **Açık:** canlı WSS, gerçek Supabase hesabı ve fiziksel iki Android cihaz onayı yapılmadı; sunucu ve Play Store değiştirilmedi. Sırada 04: dokuz moddan ilk açık tam maç.

- Görsel SHA256: `7d053c83f7962bca4b7bb05b3a1b08433c8a94f11aa7742019bd5c0eb4a6970e`.
