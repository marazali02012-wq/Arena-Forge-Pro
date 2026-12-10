# G14 — Yaşayan boss çift gölgesi (Kule Kadim Dev)

Taban: ortak `c5c6bc98499926379536bb054fef7d755637fdf150f8ad5eae96e6d9accafd49` (97412f1). İzole aday `7af3d6b6c7827cdc376848c60d96088a0bda6966a728d968ac4a11a02f37af4b`. Üretim veya ortak dal değiştirilmedi.

- RED: Kule kat 5 gerçek Canvas Kadim Dev, 740×360 ve 800×360. Yaşayan boss için aynı karede ortak zemin tekstür gölgesi (0,46) ve ayrı boss elipsi (0,55) çiziliyordu. Merkezlerin dikey farkı yalnızca 0,58 CSS px; komşu asker ve diğer koridor biriminin bağımsız gölgeleri bu iki çağrıya dahil değil. Önceki minyon gölgesi ve G10 kalkan farklı kapsam.
- GREEN: Sadece o karede ortak zemin gölgesi gerçekten çizilmiş boss için ikincil canlı elips atlandı. Boss 2→1, sahne toplamı 4→3. Ortak geçit QA ile kapalıysa ayrı elips kalıyor (1→1). Normal birimlerin gölge çizimleri, ölçek ve konumlar birebir. Düşen boss gölgesi ve yaşamı, aura, çizim/vuruş animasyonu değişmedi. Ayak çevresindeki gerçek kare kırpımında karaltı açıldı; mevcut yumuşak zemin gölgesi duruyor.
- 96 eşli kontrollü gerçek savaş adımı, normal/özel darbeler, isabetler ve 130→0 gerçek ölüm aynı; ölüm sonrası ayrı gölge çizim komutları da eş. Sadece bu karşılaşma ve bu iki çözünürlük; fiziksel Android, hız artışı, WebGL ve diğer bosslar kabul edilmedi.

`python g14-boss-current-patch.py canonical.html candidate.html`; iki kaynakta `node g14-boss.cjs [HTML] [OUT]`; `python g14-boss-compare.py [RED] [GREEN]`. Geri dönüşte yalnız bu yama adımını çıkar.
[Özel Drive 6 gerçek örnek kare](https://drive.google.com/file/d/1lc7qbLidGSX_MrHt9R1Rrb8KhoaP64ul/view) SHA256 `1da88c33283eb56c32e7fbf08507a536e86120fc02054f1dcade831744811dc0` geri okundu.
