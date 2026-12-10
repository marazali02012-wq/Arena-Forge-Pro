# A05 Sıçrayan Koçbaşı · eski FBX bağlantısı, gerçek V320 stock QA

Exact V320: `585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777`. Mevcut Bull FBX'ten çizilmiş atlas. Yeni çizim veya runtime değişikliği yok.

- 36/36 kontrollü Chromium motor senaryosu; 740×360 ve 800×360, iki takım, üç koridor, 3.024 adım. 24 normal isabetin hepsi mevcut 8 sütun atlasa bağlı hücre 9. 12 özel inişin her biri gerçek hedefe 34 HP (test koşulu) ve aynı adım hücre 42. Havada 30–41 aralığı kullanıldı. Hazırlığı kesilen 12 özelde sıçrama/iniş/hasar yok.
- İlk gözlem kancası atlas çizicisindeki erken dönüşten sonra kaldığından geçerli görüntüleri kaçırdı. Kancayı yalnız testte öne alıp koşumu tekrar geçirdim; oyun kaynağına dokunulmadı.
- İki çözünürlükte gerçek oyun kareleri: sıçrama ve temas seçiliyor; eski sanatın düşük çözünürlük/pürüz ve yakın rakip örtüşmesi sürüyor. Sanat kabulü değildir. Fiziksel Android, yeni çizim, doğal tam maç ve online doğrulanmadı.

Tekrar: `CHROMIUM=/path/to/chromium python verify.py exact-v320.html before`. Kaynak geri alınacak bir değişiklik yok; sadece test değişikliği.
