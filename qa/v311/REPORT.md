# Arena Forge Pro V311 görsel acil düzeltme

- Kaynak, V310 adayının doğrulanmış oyunu: `98790543609267e94e9042f894effc8a4407f9ad64eb30e660453581eed84b9b`. V311 paket HTML SHA-256: `0b60e2b63dbcc4a20df49a461c2c8c3936ce7c026856249c8e6d0aae94b68adf`.
- Kök neden: ölen birlikler eski ceset çizicisine gidiyordu. Normal minyonlar artık öldükleri yerde kimliğe göre işaretli, takıma göre farklı mezar taşı alıyor. Boss/komutan çizimi ayrı kalır. Gerçek ölüm olayları, hasar ve sayaçlar değişmedi. 59 karakterin tamamı tek tek görsel kabulden geçmedi.
- Hasar tepkisi: parlama, tepki süresi ve isabet atlası ölçeği azaltıldı. Üst üste binen hasar çizgisi kaldırıldı; büyü/koruma ve gerçek hasar mantığı korunuyor.
- Kararma: arena resmi gecikince zaten boyanan opak yedek saha gizleniyordu. Görünür yedek ve eşzamanlı ilk çizim; resim hazır olduğunda normal saha devralıyor.
- Performans: 31 birimlik kontrollü Chromium yükünde eşzamanlı temel darbe efektleri 30 → 6 (normal kalite; düşük kalite üst sınır 3). Bu sonuç FPS ya da fiziksel cihaz takılma garantisi değildir.
- Chromium 158: 8 eşli gerçek motor senaryosu (iki takım, üç koridor, 740 ve 800 px); 16 ölümcül vuruşun zaman/HP izi V310 ile aynı. Taş çizimi, zamanında temizlenmesi ve betik hatasızlığı doğrulandı. Geç yükleme kontrolünde V310 tuval görünmez/opak arka plan, V311 tuval görünür/opak arka plan. Maç başlangıcı kontrollü; doğal maç/online değil.
- [İki takımın savaş ekranından mezar taşları](graves.jpg), geçiş anından sonraki karelerin kırpımı. Görsel denetim: mavi/kırmızı taş ayrı seçiliyor; iki takım için üs, saldırı ve mevcut HUD korunuyor.
- [V311 derlemesi](https://github.com/marazali02012-wq/Arena-Forge-Pro/actions/runs/47730128917). İlk deneme üçüncü taraf SDK kurulumunda başarısız; sonraki koşu hatalı üretilmiş YAML nedeniyle iş başlatmadı. SDK önceki doğrulanmış betiğe döndürüldü, YAML ve çalıştırılan shell blokları yerelde ayrıştırıldı. Play veya canlı sisteme yazılmadı.
