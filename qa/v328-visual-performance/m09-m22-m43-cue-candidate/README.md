# M09, M22, M43 — V328 kaynak adayı
 
Exact `9e3423c1fe6e7d1419cdcd753ca012184bdeacae5e7d26db2e35c49c937814a6` → `93470ce581ebbd1d78420dcb3594f9d2d5d5b83040805cab0d59e3d4e97ea115` (121584826 bayt, +398). Dört tekil ve çakışmasız düzenleme; ayrı aday pinleri kontrol edildi, düzenlenen JavaScript tam blok sözdizimi önce/sonra geçti, geri alma bayt düzeyinde aynı. `compose.cjs` stdin ile exact kaynak alır; `--emit` özel adayı stdout'a verir. Üretim HTML'si, özel görsel veya APK eklenmedi.
 
- M09: sersemleme yıldızı, hedef M58 tarafından yakalanmışken gövdesiz görünüyordu. Gerçek kaynak yakalama/bırakma işlevlerinin izole çalıştırıldığı 36 eşleşmede 24 yanlış yıldız kümesi yok; açık hedef ve erken/süresi geçmiş bırakma doğru. Hasar, sersemleme süresi ve diğer efektler korunur.
- M22: buz kubbesi yakalanan minyonun gizli gövdesi olmadan kalıyordu. 48 kaynak vakası, 36 gizli kubbe bastırıldı; erken bırakmada 12/12 geçerli görünüm geri geliyor, bitmiş kubbe dönmüyor. Can, emilim ve sürelerin kaynak izleri değişmedi.
- M43: çizim öncesi kuyruğu dolu gösteren ama süresi geçmiş efektler normal vuruş görseline engeldi. Sadece Işık Şifacısı'nın ilgili yerel temas yolu expired kayıtları temizler. 384 karşılaştırmada 144 kayıp giderildi, 240 kontrol aynı; canlı efekt ve kuyruk sınırı korunur.
 
Ayrı test kodu kontrollü Canvas taklidi ve meşru yerel oyun durumları kullanır; M09 için exact kaynaktan çıkarılan `v328-next-m09/snippets.txt` ve `dizzy.js` yerel fixture'ları gerekir. Birleşik HTML doğal maç ve fiziksel C55 kabulü yapılmadı; oyun kuralı, ağ, Play ve R4 değişmedi.
