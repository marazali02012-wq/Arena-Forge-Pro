# V310 05A · Sandık sayaçları ve tek ödeme

- Kaynak: `ffcc150e85f242cf0cffea78fefbe1e790d92691`; HTML SHA256 `fe67872f174a1ecb8dbb3404728f77b6e0f0575c0ad418c93663d6ac397b004c`. Oyun koduna değişiklik yok.
- Yerel Chromium 800×360 ve 740×360. Her grupta boş profil ve ilgili kupa sınırı; başlangıçta Kupa Yolu bakiyesi ayrı kesinleştirildi. İki sandık, gerçek zafer-sandığı fonksiyonundan eklendi. Önceki tam maçlarda doğal sandık kazanımı ayrı gözlendi.
- **Basit:** 30 dk, 75 kredi, 1 kart açımı. **Usta:** 2 saat, 175 kredi, 2 kart açımı. **Delüks:** 6 saat, 350 kredi, 3 kart açımı.
- Gerçek ekranda süre başlatıldı. İlk sayaç açıkken ikinci sayaç başlamadı; erken açma ödül vermedi. İlk süre yeniden yüklemede korundu. Süre geçişi izole Chromium saatiyle örneklendi; gerçek bekleme değildir. Gerçek butonla açınca bir ödül ödemesi, bir açım sayısı ve günlük görev artışı oldu. İkinci sayaç ardından başladı. Yeniden yükleme krediyi, boşalan yuvayı ve kalan sayacı korudu. Yerel sayfa hatası yok.
- Tekrar: kurulu Node/Playwright ve Chromium ile sırasıyla `node qa/v310/chest-flow.cjs v310-source/index.html chest small 800`, aynı komutun `chest-battle battle 740` ve `chest-epic epic 800` parametreleriyle varyantları; sonra `node qa/v310/chest-flow-proof.cjs`. Laboratuvar Chromium yolu `/tmp/chromium`.
- Ödüllü reklam, gerçek Android ve canlı hizmetler bu testte yok. APK/AAB, Play Store, ana dal ve canlı sunucu değiştirilmedi.

- Görsel: `ArenaForge_Sandik_Sure_ve_Odul.jpg` (ChatGPT eki). SHA256: `9032fcaec7433964611a2da122bafd40aa3d34d20a29ea97d50a8544099ca1c4`.
