# G03 — 9 birimli, üç koridorlu örtüşme kontrolü

Exact V320 Canvas, 740×360 ve 800×360, her iki takım için dev yönü. Bir Taş Devi, iki Zincir Kıran ve altı Kılıçlı Asker aynı anda motor tarafından işlendi. Dört senaryo × 85 sabit 40ms adım, 340 kare. Üç takip edilen aktörün çizimi her karede arka atlas → orta dev rig → ön atlas; aynı dünya X yakınlığında da sıra doğru (en yakın 0,00436 saha birimi). Dev 87,17616 CSS px; küçültme yok. Gözle kontrol edilen dört karede öndeki atlas okunuyor, arkadaki atlas doğal olarak kısmen örtülüyor. Başlangıç aktörleri kontrollü koyuldu; bu kayıt doğal tam maç, daha yüksek kalabalık, WebGL veya fiziksel cihaz testi değil.

Eski exact V320’de görülen Zincir Kancası yazısı ayrı G12 görsel kapsamıdır; bu çalışma HUD/yazıları veya fizik kurallarını değiştirmedi. Ürün yaması yok.

`CHROMIUM=... python g03-crowd-verify.py v320.html g03-crowd`; `python g03-crowd-compare.py g03-crowd`.
[Gözden geçirilen özel Drive görseli](https://drive.google.com/file/d/1SleJXXRRwqyv647qLWOMAjVgepieeI_f/view), SHA256 `c8e600bb581078498e9746ed8ce7d34ef2f99317e4fd15cfaf924fb908f280a9`.
