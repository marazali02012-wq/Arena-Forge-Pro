# G08 — Kadim Dev Kule 5. kat, özel ölüm geçişi

Exact V320 `585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777`. Yerel Chromium Canvas, 740×360 ve 800×360. Gerçek Kule 5. kat açılışı, tek Kadim Dev. Bu kontrollü geç aşamadır, doğal tam maç değil; son vuruş için birim konumu ve gücü testte hazırlanır ancak vuruşu motor kendi normal tick'i ile yapar. İlk koşu menzil dışı olduğundan son vuruş yoktu ve kabul edilmedi.

- Her boyutta önce 4 normal + 1 özel gerçek boss vuruşu; sonra tek normal oyuncu vuruşu gerçek boss canını 130→0 düşürüyor. Menzil 0,066, ölçülen fark 0,0561 saha birimi. 
- Ölüm karesinde yaşayan boss kadrodan ve yaşayan gövde çiziminden çıktı, geri gelmedi. Bir adet `boss.ancient_giant` düşüş rig'i oluşturuldu. Bosslar tasarım gereği minyon mezarı kullanmıyor; bu davranış değişmedi.
- Normal 50ms çizim adımlarıyla ölüm kaydı 1,55 sn sonra temizlendi; ardından 14 kayıt boyunca yeniden oluşmadı. Kule maçı devam etti; sahte zafer/ikinci boss yok. Ölen Kadim Dev'in yerinde daha sonra görülen diğer yaratık farklı bir sonraki dalga birimidir. 10 gerçek sahne kesiti gözle denetlendi. Ürün kodu değişmedi. Bu kayıt diğer bosslar, çevrimiçi 2v2, WebGL veya fiziksel cihaz kabulü değildir.

`node g08-boss.cjs v320.html g08-boss-out`, ardından `python g08-boss-compare.py g08-boss-out/results.json`. 
[Özel Drive ölüm geçişi](https://drive.google.com/file/d/1rlAj9-XG6yEJCPNhxeilRjkZRyxMUQJR/view) SHA256 `167a0e234865f05eaf1a9184de13c852ed4fcb6a6e00095e18ada1fc5328caf9` geri okundu.
