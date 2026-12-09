# Kolosus 2v2 · Dört koltuk için izole doğrulama

- Sunucu denetimi: 17 dal, 14 farklı SHA doğrulamalı sunucu kaynak blob'u. Gerçek kuyruk ayrıştırma yolu 140/140 ölçüm: 28 Kolosus isteği reddedildi, diğer dört PvP modunda 56 dört kişilik istek reddedildi, 56 iki kişilik istek kimlik doğrulaması sınırına ulaştı. Canlı erişim yok. Kopyalanacak çalışan bir 2v2 dalı bulunmadı.
- `node check.cjs` ile izole model: 576 katılım/hazırlanma sırası; dört benzersiz oyuncu, iki takıma iki kişi, dördü hazır olmadan maç açılmaması, kopan kişinin aynı koltuğa dönmesi, eski bağlantı neslinin kullanılmaması ve lobide hazır durumunun sıfırlanması. Eski PvP sunucusu çağrılmaz veya değiştirilmez.
- Bu yalnız oda durum sözleşmesi, çalışan 2v2 oyunu değil. Bağlantı kimliği güvenilir taşıma katmanından gelmeli; oda zaman aşımı, dört istemci bağlama, maç motoru, ortak boss, sonuç/ödül ve cihaz testleri açık. Sunucuya dağıtılmadı; Play değişmedi.
