# A08 Zincir Kıran · kanca ucunu mevcut el yuvasına bağlama

Exact V320: `585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777`. Ayrı QA adayı: `6061af3cd11b921ed8d946fb2e95cd32b07fbb89590981a71f54fbe333ee0e31`. Görsel kaynak pikselleri, çizim ve gövde pozu değişmedi.

- Köken: Hook simülasyon başlangıcı gövde merkezinde; mevcut FBX tabanlı etki ucu elde başlamayı bekliyor. İlk iki yerel uçuş karesinde kanca geri dönük çizilebiliyordu. İlk aday tersliği düzeltse de önce/sonra gerçek pikselde kanca gövdenin merkezine yakındı; aday reddedildi.
- Son aday mevcut sprite çizicisinin çıkardığı `muzzleX/Y` (stok el/alet ucu) ile mevcut KayKit eğrisinin küçük yerel hareketini birleştiriyor. Aynı koordinat hem zincir ucu hem değişmemiş kanca rasterına uygulanıyor. İlk uçuş yarısından sonra stok fizik konumu çiziliyor. Sadece geçerli yerel cast'lere uygulanır; ağdan gelen sahiplenilmemiş efekt eski renderer yolunda kalır. Başka kartlar, FBX eğrisi, hasar, menzil, çekiş, hedef, hız ve temas değişmedi.
- Tekrar: `python apply-a08.py EXACT-V320.html candidate-v2.html`; `CHROMIUM=/path/to/chromium python verify.py EXACT-V320.html baseline`; adayda `STRICT_FORWARD=1` ekleyerek `candidate-v2.html v2-final`; `python compare.py baseline v2-final`.
- Bu yerel Chromium görsel aday; fiziksel Android ve gerçek online uçtan uca test kapsam dışı. Yeni çizim, A01–A16 sanat kabulü veya yayın değildir. Geri dönüş: exact V320 kullan ve bu ayrı yama adımını atla.

Doğrulama: iki yön × üç koridor × iki ekran (740×360 / 800×360) × üç senaryo, 36/36, 3.024 eş motor adımı. Ters başlangıç 72→0; 12 başarılı çekiş sonrası yalnız doğru hedefe 27 HP; 12 gerçek kesilme ve 12 gerçek boşa atışta 0 HP/yalancı isabet yok. Aynı çizim ucu ve kanca konumu kare kare eş; gerçek karşılaştırma seçkisi V2-KANIT.webp.
