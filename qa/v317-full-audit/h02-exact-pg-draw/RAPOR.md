# H02 · 1v1 uzatma ve beraberlik kaydı

Exact 1v1 yerel aday SHA256 `39812a75e3e29872d3347bebea28284954babbf9a4c046c988e06e6e165c5895`. Uzatma yaması kaynakta zaten var; tekrar uygulanmadı. 7/7 uzatma saati ve 5/5 değişmeyen sonuç kuralı.

İki Chromium (740×360, 800×360), eşit portal 39.819 ve doğal süre 180 + 30 saniye, toplam 211,58 s (sonuç beklemesi dahil). İki ekranda UZ 00:29 / 00:17 / 00:04 aynı. İki profil 100 kupada kaldı; bir PostgreSQL (PGlite) işlemi, iki sıfır değişimli beraberlik satırı, istemci başına bir makbuz. Tarayıcı hatası yok. [Oyun kareleri](BERABERLIK.webp), [ölçümler](SONUC.json).

Görsel RED: Sonucun başlığı iki ölçüde de panel tarafından kesiliyor; oyun sonucu doğru. Başlık düzeltmesi ayrı yerel adayda test ediliyor; burada bu görsel kapı açık. Canlı hesap, telefon, yayın kapsam dışı.

Tekrar: önceki [yerel PG altyapısı](../h02-pg-match/RAPOR.md) ile burada verify.py'yi fixed adlı test klasöründe çalıştır; collect.py bu klasörün üstünde kanıtları toplar.
