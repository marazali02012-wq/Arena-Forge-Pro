from pathlib import Path
import json
a=json.loads(Path('SUMMARY.json').read_text())
s=['# Arena Forge Pro V310 — 9 mod motor regresyonu','',
'## Sürüm ve yöntem','',
'- Oyun: 25 büyü efektli exact `55cf8b17b781efd28482733824c9b6643f05343c`, SHA256 `98790543609267e94e9042f894effc8a4407f9ad64eb30e660453581eed84b9b`. Bu commit yalnız QA ekler; oyun HTML’ini değiştirmez. Ürün dalı `e19bc23033c7a80d22f2b4ec084283a6674b4b91`.',
'- Ayrı Chromium konuk profili, izinli 20. seviye test destesi, yerel bot ve yerli kart/büyü komutları. Uzak ağ engelli; native motorun zamanı izole sürücü ile adımlatıldı ve bitiş/hasar/ödül elle yazılmadı. Ara çizim bazı adımlarda atlandı, gerçek görüntüler native canvas’tan. Süre oyun saati; cihaz FPS ölçümü değil. Hikâye anlatı önsözü atlandı; savaş başlatıcısı native. Arena ve Bayrak maç kuyruğu yerine yerli bot yolu.',
'- 9 mod × 800×360 normal + 740×360 düşük grafik = **18 doğal yerel bitiş**. 17 zafer ve 1 doğal yenilgi, her koşulda yalnız tek sonuç; motor ve sayfa hatası 0. 740×360 Gizli Bölge yenilgisinde −10 kupa, kademe ilerlemesi ve zafer sandığı yok. Sonuçtan sonra yeni profil rehberinin verdiği ayrı sandık, motorun yenilgi sonucunda açtığı sandık sayılmadı: terminalde 0→0, bir sonraki UI örneğinde rehber sandığı 1. Mevcut motorun katılım/seviye/kupa yolu kredi hesabına müdahale edilmedi. Profil, ödül ve ilerleme kontrol edildi. Bayrak portal HP sıfırında erken bitmedi. Yankı, üç geçişte portal canını ve mevcut dostları korudu.',
'- RED: başlatıcı/yanlış mod, erken terminal, çift kayıt, ödül ve kupa yanlışlığına karşı test koşulları. Gizli Bölge ön koşulu ilk denemede fixture’ın yanlış kapsamlı çağrısı nedeniyle başlamadı; yalnız QA profil hazırlığı değiştirilip native kilit ve maç doğrulandı. Gökyüzü düşük ayarda ilk koşu, denetim aracı çizim hazır işaretini beklemeden ölçtüğü için geçersiz sayıldı; yalnız denetim aracında yerli çizim hazır işareti beklenerek tekrar koşuldu. Oyun koduna dokunulmadı.',
'',
'| Mod | Normal maç | Düşük maç | İlerleme / sonuç |',
'|---|---:|---:|---|']
for k,r in a.items():
 n,l=r['normal'],r['low']
 s.append(f"| {n['name']} | {n['time']:.2f} sn ({'zafer' if n['win'] else 'yenilgi'}) | {l['time']:.2f} sn ({'zafer' if l['win'] else 'yenilgi'}) | {n['note']} |")
s+=['','[Normal sonuç ekranları](NORMAL.webp) • [Düşük sonuç ekranları](LOW.webp) • [Sayısal sonuçlar](SUMMARY.json). Ham izler `traces/` altında.','',
'Kapsam dışı: fiziksel Android/FPS, gerçek hesap/canlı WSS/Supabase, 2’ye 2 Kolosus, her modun bütün seviyeleri, bütün kayıp senaryoları ve Play Store yayını. Test profilleri gerçek oyuncu kaydı değildir.']
Path('REPORT.md').write_text('\n'.join(s)+'\n')
