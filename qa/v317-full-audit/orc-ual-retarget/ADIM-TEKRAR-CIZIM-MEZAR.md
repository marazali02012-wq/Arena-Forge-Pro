# Ork ve bronz muhafız: yeniden çizimde adım ve mezar geçişi

V317 exact HTML SHA256 `591a4bb8d0caa207abd48b1bb4871dca928bd3b1e6a84d6ac919286e48b94b7b`. Yalnız iki yerel deneme atlasının tarayıcı bağlayıcısı. Yayına veya ana dala oyun kaynağı, atlas ve ağırlık eklenmedi.

## Kök neden ve geri alınabilir değişiklik

`qaGuardianDraw` aynı oyun anında ikinci kez çağrıldığında ilk çizim `p.last` değerini zaten yazmıştı. İkinci çizim `delta=0` okuyup hareket sürmesine rağmen yürüyüşü duruşla değiştiriyordu. Çözüm: çizim başına değil, simülasyon anı veya pozisyon değiştiğinde hareket durumunu güncellemek. Geri dönüş yalnız bu iki satırın kaldırılıp eski seçimin dönüşüdür.

```diff
- p.last=u.x;p.d+=delta;p.t=elapsed;
+ if(delta>.01||elapsed!==p.t)p.moving=delta>.01;
+ p.last=u.x;p.d+=delta;p.t=elapsed;
- ... :delta>.01?'walk':'idle';
+ ... :p.moving?'walk':'idle';
```

## Sonuç

- RED: iki model, 740×360 ve 800×360, dost orta koridor. 304/304 yürüyüş pozu, koordinat ve oyun saati aynı tutulup tekrar çizilince duruşa dönüyordu.
- GREEN: iki model × iki ölçü × üç durum (dost orta, rakip üst, dost alt) = 12 kontrollü Chromium koşusu. 912 tekrar çizimde hiçbir adım duruşa sıçramadı. Her koşuda duruş/yürüyüş/vuruş pozu/darbe alma görüldü.
- Ölüm için 146. adımda test hedefi 1 cana indirildi; yok oluşu gerçek düşman darbesi yaptı. 181. adımda doğru takım/koridorda bir mezar çizildi, minyon aktif listeden çıktı; 241 son görünen adım ve süre bitiminde mezar yok. Önce/sonra konum, HP, saldırı gücü ve mezar verisi 260 adım boyunca aynı. İlk mezar ve iki modelin yürüyüş ekranları gözle denetlendi. 0 oyun/çizim hatası.
- Bu ölüm senaryosunda çıkan saldırı animasyonu rakibin HP kaybı olarak ayrıca doğrulanmaz; düşman emilimi ve erken planlı ölüm nedeniyle saldırı HP testi ayrı. Fiziksel cihaz, kalabalık doğal maç, kalan 57 minyon ve görsel üretim kabulü kapsam dışı.

## Ayrı saldırı regresyonu

Suni can düşürme yokken 2 model × 740/800, dost orta: dört koşu da başarılı. Her birinde referansla aynı 19 HP kaybı, tam 1 gerçek saldırı anı ve tam 1 ek isabet çizimi; isabet anındaki saldırı pozu doğru aralıkta. Konum, HP, güç ve sonuç izi referansla aynı. Bu doğrulama doğal tam maç veya karşılıklı her kart testi değildir.
