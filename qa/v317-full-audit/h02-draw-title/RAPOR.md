# Beraberlik başlığı · doğal maçın görsel doğrulaması

Aday SHA256 `8ab9a46be3ffccbc6dfd37722615e394261fc040514dbc74e58a2369b30ae7bd`. Kaynak [bağlantı adayı](../h02-exact-reconnect/RAPOR.md), ek yalnız mobil beraberlik başlığının font ve harf aralığı. [Önce](../h02-exact-pg-draw/BERABERLIK.webp): başlık panelde kesiliyordu. [Sonra](SONRA.webp): iki doğal maç sonucu karesinde başlık tam okunuyor; başlık önde ve sol/sağ boşluklar sırasıyla 26,22 px (740) ve 20,88 px (800). Giriş perdesi yok.

Gerçek süre 211,63 s, iki istemcide beraberlik, 39.819/39.819, kupa 100/100, bir yerel PostgreSQL işlemi, iki sıfır değişim makbuzu, sayfa hatası yok. [Ham ölçüm](SONUC.json). CSS dışı oyun ve kupa kodu değişmedi. Yerel Chromium ve tek maç; fiziksel cihaz, canlı ve AAB kabulü değil.

Tekrar: `python result-title.py 39812.html title.html`; mevcut PGlite testinde `QA_VARIANT=fixed` ile verify.py çalıştır. Geri dönüş: CSS adımını çıkar.
