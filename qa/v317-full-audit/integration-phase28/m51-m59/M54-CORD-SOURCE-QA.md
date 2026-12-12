# M54 Kırık Kuklacı — ip uygunluğu kaynak denetimi

İncelenen kaynak: eski A09 sürümü `3a0e1b150a166fd39b2d395ad2244480c2a2ff431bc8a94b723c862875e5ed6c`. Bu, güncel sıkıştırılmış aday değildir. Burada yalnız kaynak deneyi var, ürün kodu veya özel varlık değişikliği yok.

- Motor bir çekiş adımı işledikten sonra aynı karede gerçek yutma işlevi hedefi tutsak durumuna alabilir. Eski ip çizicisi, hedefin uygunluğunu yeniden denetlemediği için çekiş bir sonraki adımda temizlenene kadar bir kare daha ip çizdi (iki takım × üç koridor, 6/6).
- 60 eşleştirilmiş kaynak vakasında, yalnız aktif ip çiziminde var olan uygunluk kontrolünü ve mevcut çekiş bitiş eşitliğini birlikte kullanmak 42 hatalı çizimin tümünü engelledi. Yanlış koridor ve ölü hedef eski davranışta zaten gizleniyordu; bu kontroller korundu.
- Son çekişten hemen önceki geçerli ip 6/6 korundu. Son konum, çekiş bitişi ve tek seferlik bitiş olayı 6/6 aynı kaldı. 60/60 çekiş sonrası mekanik durum eşleşti. Tamamlanmış işaretin ayrı uygunluk yolu korunmalıdır; aktif çekiş filtresi o işarete uygulanmadı.
- Ham vaka çıktısı SHA-256: `209e1454b4d63f9bec30d1c3a8d124e739268306640221297f0e6da967c61e83`.

Karar: Görüntüye özgü küçük öneri kaynak düzeyinde olumlu. Güncel aday ve gerçek maçta aynı-kare gözlemi henüz yok; gerçek savaş, görsel kabul ve yayın onayı sayılmaz.
