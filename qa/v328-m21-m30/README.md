# V328 · Ajan 3 · M21–M30 görsel denetim araçları

- `sweep.cjs`, `probe.js`, `order.txt`: `qa/m59-sweep` taramasının kopyası. Tek fark: tarayıcı yolu `AFP_CHROME`
  ortam değişkeninden okunur (bulut makinede başsız Chrome 159, kullanıcı onayı 14.12.2026 01:44).
  `NODE_PATH=... AFP_CHROME=... [ZOOM=1] node sweep.cjs HTML ÇIKIŞ M28 800|740`
- `mechdiff.py ÖNCE.json SONRA.json`: savaş satırlarında durum, x, HP, zaman, olay sayıları ve ölüm anı farkı (0 olmalı).
- Yamalar R4 `c4170a64…` girişine uygulanır; özel HTML ve aday HTML'ler depoya girmez.
- Kanıtlar: `/mnt/project-files/v328/evidence/M21-M30/` (önce/sonra GIF, anahtar kareler, deri ısı haritası, sahne).

| Minyon | Sonuç |
|---|---|
| M28 Lav Golemi | `m28_lav_skin.py`, ayrıntı `M28_SONUC.md` |
| M23 Kehribar Şövalye | `m23_kehribar_olcek.py`, ayrıntı `M23_SONUC.md` |
