# V317 · M01 hangi hareketi oynatıyor?

Oyun tabanı e503781c828b236be5813c1a806e2449c366bb71, HTML SHA256 94775b0a6c0761c29b3c69c92c6bd3624984ae724abac1a9c48945320ab9302f.

## Ayrım
- Arşivdeki yerel Blender örnekleme kaydı, 65 kemikli FBX'ten `Walk_Loop` (41), `Sword_Attack_Standing` (47), `Hit_Chest` (11) gibi kliplerin örneklendiğini gösteriyor. Bu, oyunda bu kliplerin oynatıldığı anlamına gelmiyor. Bu oturumda kaynak FBX yeniden içe aktarılmadı.
- Kullanıcının talebiyle yeni parçalı M01/GIF ve havada vuruş prototipleri [3e943c7](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/3e943c7a4914bbe3aa21b548bf6299800c5e6445) ile kaldırılmış. Yeniden açılmadılar.
- Güncel `drawHero`: M01 için özel GIF/atlas kaydı yok. Yerleşik `AF321.pose` kendi yürüyüş ve saldırı pozlarını çıkarıyor. WebGL dalı bu ağı doğrudan çizer. Canvas dalında bazı normal saldırı karelerinde oyunun kendi M01 ağından önceden çıkarılmış mevcut kare dizisi çiziliyor; bu FBX prototipinin atlası değil. Bu dal ve kayıt kaynak kodundan ayrıştırıldı; bu çalışmada gerçek cihaz WebGL denenmedi.

## Kontrollü tarayıcı denetimi
Misafir → yerel Arena motoru → iki takımdan M01, orta koridor. İki ekran boyutunda (740×360 ve 800×360) aynı sabit başlangıç, 104 motor adımı; geçici test düzeneği kontrollü rakip koyuyor. Test gözlemi çizim yolunu kaydediyor; uygulamadaki koşul/ağ modu zorlanmadı. Gerçek motorun yürüyüş ve isabeti, hedef can değişimi, mevcut 2D çizim yolları, M01 atlas yokluğu ve FBX/GLB ağ isteği olmaması ölçüldü. Internet/harici istekler bloklandı. Sayılar SONUC.json'da. Fiziksel Android, Play'deki kurulum ve doğal maç bu denetim kapsamında değil.

## Yeni bir aday istenirse
En düşük riskli yol, veriyi FBX'ten dışarı alıp ekipman, omuz, dirsek, el ve zemin temasını mevcut çizime uyarlamak; animasyonu gerçek oyun adımı ve hasar anıyla eşleştirmek. Mevcut 2D kimliği korunur. Mobilde doğrudan FBX yüklemeye gerek yok. Önce tek minyon ve yerel savaşta yan yana video; hız/hasar/menzil veya Play değişmez. İptal edilen prototipi izinsiz kullanma.

Tekrar: `CHROMIUM=... python audit.py TAM_ADAY.html fixture.js out`. Denetim kaynak HTML'i diskte değiştirmez; geri alınacak oyun yaması yok.
