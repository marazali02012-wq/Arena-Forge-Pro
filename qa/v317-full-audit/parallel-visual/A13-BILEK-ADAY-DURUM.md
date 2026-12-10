# A13 bilek adayları — ortak kaynak değişmedi

1. `4da4056e…` faz adayı: poz vuruşta öne geldi ama 22–25 CSS px/tick kılıç sıçraması; [RED kanıt](A13-FAZ-ADAYI-RED.md).
2. `e0c5b0f09db2722218c19cc7527b8e20898ddd4fc3d5ef71a6727d2b9d16387a` salt arşiv bilek yönü, gerçek 8 Canvas vaka ve 1.520 adım. Kabza/ayak/hasar aynı, ancak 8 gerçek vuruşta tip −5,559 CSS px geride. **RED, reddedildi**. Boyanmış kılıcın K.items=0 olduğu bu kayıt için ortak K.itemAxis yönü yalnız [R.f,0] temsilcisi; gerçek bıçak vektörü o değil.
3. Son ayrı aday `e269f9288318ef7e182265e46fa66126b5d6000b9c7d4f3376c108d61180fc7a` (temel exact `6126d7f6fd8ab65e4aff34c9d8a9db792c734f34588bd4aac4bf7c7dde8af930`). Aynı arşiv normal a[3], gerçek [71,125]−[88,167] bıçak vektörü, aynı el pivotu. Tek bölüm tersine alınır, exact SHA yerel olarak doğrulandı. Ancak gerçek koşu, otomatik izin incelemesi zaman aşımı ile oluşturulmadı; ölçüm dizini yok. Yeniden deneme veya izin aşma yapılmadı. **Kabul yok; son aday ölçülmedi ve birleştirilmedi.** 

Yeniden üretim yalnız izinli sonraki testte: `a13-wrist-pending/apply-a13-archived-blade-axis.py`; `gate-wrist.py` ham izde 8 gerçek isabette yön, 1.520 mekanik/elde/kabzada/başta ve ayakta eşitlik, yürüyüş ve ani bıçak sıçramasını denetler. Mevcut açık stok ayrışma kaydı [güncel A13 testi](A13-A09-GORSEL-KANIT.md); fiziksel Android / doğal maç / özel ölüm durumuna yeni kabul yok.
