# Faz 28 dokuz yamalı aday · P0 yerel Sancak Hâkimiyeti
Entegrasyon başı `6337026eb12f6d9a9464bce14c4f6d1e4b1bbc28`; immutable HTML SHA-256 `79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73`. Önceki stock d47d… Sancak ve dokuz yamalı Kupa ayrı; bu koşuya sayılmadı. Oyun HTML'sine test kodu enjekte edilmedi. WebSocket tamamen loopback; 3.60.106 yerel fixture SHA `6bcada581d0643832da9baee62bd5eabd19d635daf9576f8753b4cb1b47ba23a`, sentetik hesaplar/SQL kupa adaptörü. Canlı sunucu, gerçek hesap veya gerçek kupa servisi yok.

- 740×360 ve 800×360 ayrı Chromium istemcileriyle bir normal **Sancak tam maçı**, aynı oda ve iki koltuk, bot yok. Üç koridorda gerçek kart komutları, 16 ve 15 sürükleme denemesi. Kontrollü kopuş bu koşuda yok; Kupa kopuş testi tekrarlanmadı.
- İki portal 0 iken maç devam etti. **66,09 sn**, doğal bayrak skoru 69,60 (koltuk 1) – 90,03 (koltuk 2); iki istemcide tek kazanan koltuk 2, bir kayıp, bir zafer. 0 sayfa hatası. Mock kupa kazanan 100→125 ve kaybeden 100→80; bir mock RPC, profil başına tek maç makbuzu. İki yeniden açılışta aynı. +435 ve +115 kredi yerel kayıtta ve animasyon sonrası sonuç ekranında eş, gerçek sunucu ödeme onayı değil.
- NETCODE-SYNC / DESYNC-FINGERPRINT: Aynı otorite sıra numarası olan 607/607 aktarılmış snapshot eş; bayrak sahipliği/skor, portal HP, oyun saati ve birim konum/HP özetleri karşılaştırıldı. Bu tel aktarım tutarlılığıdır, iki bağımsız simülasyon veya güvenlik doğrulaması değil.
- Gerçek ekranlarda 740×360 kayıp ve 800×360 zafer, iki kupa değeri ve ödül satırları gözle denetlendi.

Kapsam: tek yerel 1v1 Sancak akışı. Fiziksel cihaz, canlı internet, gerçek 2v2, gerçek kupa servisi ve farklı bayrak limitleri doğrulanmadı. Ortak kaynak, Play, canlı ve oyun kuralları değişmedi. Geri alma yok.

Tekrar: aynı yerel fixture ve dosya yollarıyla `bash run_sancak_local.sh KANIT_DIZINI`. Başlatıcı yalnız loopback adresine izin verir. Paket oyun HTML'si içermez.

Özel ZIP SHA-256 `7999417bab3bae052a88c107252034bbabba90781cc2539bce012701bb7fa294`; 1.764.464 bayt, CRC ve sahip izinli Drive geri okuması eş. Görseller ve gerçek oyun HTML’si Git dışındadır.
