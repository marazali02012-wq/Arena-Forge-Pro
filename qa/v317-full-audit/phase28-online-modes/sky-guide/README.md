# Gökyüzü Adaları · Faz 28 rehber metni adayı
Stok kaynak SHA-256 `d47d0712bc03cea9b444bca08b0cf5f73362c9354a095b83a5c0df52d84bb39b` → aday `4e8cafa816ce7e49b669c9ebf019a65e85eb73ecfa8e1adee29e581ad2c6d5e7`.

Yalnız iki açıklama çıpası, +460 bayt. Ada rehberinde +65 artık **genel maç ödülüne ek ada bonusu** olarak yazılıyor. Bonus ada seviyesinden hesaplanır; +2 Gök Kristali ve her 5. ada için ek miktar mevcut oyun tanımından okunur. 1 / 2 / 5 / 10 / 9999 seviyesinde 65 / 70 / 85 / 110 / 50055 gösterimi, salt metin kaynağı denetiminde doğrulandı. Kompakt giriş kartı, diğer mod rehberleri, ödül kodu, oyun motoru ve kayıt biçimi aynen kaldı. Geri dönüş: iki metin değişikliğini hiç uygulama; stok kaynak korunuyor.

740×360 ve 800×360 Chromium'da iki doğal Ada 1 zaferi. Aday sırasıyla 47,92/40,30 sn ve 13/11 gerçek kart. İki koşuda da +265 kredi, +2 Gök Kristali, +1 sandık; Ada 1→2, kupa değişmedi. Her profil iki yeniden açılışta tek ada geçmişi ve tek ödül kaydı taşıdı. Rehber içeriği ve Kapat düğmesi iki ekrana sığdı; yatay taşma ve JS hatası yok. Bunlar doğal maçlar, aynı tick sırasını zorlayan motor eşliği testi değildir. 5. ada ve fiziksel Android bu çalışmada oynanmadı.

Tekrar: `python verify_sky_guide_source.py STOCK.html`, ardından `SKY_GUIDE_CANDIDATE=1 python verify_sky.py STOCK.html KANIT-DIZINI 740` ve 800. Runner stock dosyayı doğrular ve yalnız loopback'te akış üzerinde yamar. Oyun HTML'si Git/Drive kanıt paketine dahil edilmedi. Ortak işaretçi, canlı ve Play değişmedi.

Özel kanıt ZIP SHA-256 `52b36d464ba0eb1a78bed5e496bbb649bf6445f2ec039a99c16c550cc62ed5a5`; 1.089.118 bayt, CRC ve yalnız sahip izinli Drive geri okuması doğrulandı.
