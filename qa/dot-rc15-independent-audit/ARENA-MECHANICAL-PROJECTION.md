# Stok RC1.5 Arena sabit hamle · mekanik eşleştirme

Exact 35ebb6a9 hakem (Arena derlenmiş SHA bc59d58f), Chrome Headless Shell 142 + Duet d29cb9f5 Node VM gerçek adapter, seed 4321. Tek normal 1v1 maç. Chromium'un kabul ettiği 25 geçerli hamle aynı sırada VM'e verildi (sabit tape SHA `f2ceb78a6cfec851d2c6f4a5bb00caf4ca414f33cb8fcb39ea664dcbe4f07a44`).

- 569 örneğin hepsinde gözlenen portal HP, canlı birim UID/takım/tür/koridor/konum/HP/maxHP ve görünümdeki hedef UID eşleşti (sayısal tolerans 1e−9). En çok 15 birim; 427 adımda hedef mevcut. İkisi de 568. adım/56,8 saniyede koltuk 1 galibiyeti.
- Tam snapshot/RNG eşleşmedi: adım 84'te 16/10 çağrı; mekanik alanların bu tek koşuda eşleşmesi tüm motor veya 2v2 eşdeğerliği değildir. Ağ görünümü en çok 60 canlı birim ve mevcut hedef UID alanını kapsar; gizli motor durumu veya ayrı hasar olaylarını onaylamaz.
- [Claude b7a0d559](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/b7a0d559) ayrı 2v2 senaryosu ilk adımda ayrıştı, Kabul edilen hamle sayıları da farklı. Canlı/Render/telefon/yayın yok, kaynak değişmedi.
