# V317 B07 · Doruk 10 maç bellek gözlemi (800×360)

Çevrimdışı Chromium, normal yazılım Canvas yolu; aynı renderer. 9 zafer ve 1 mağlubiyet, 10 gerçek sonuç ekranı, 9 gerçek Tekrar Oyna ve son ekranda gerçek Devam. Mağlubiyette kat ilerlemedi. Sayfa hatası 0. Saldırı atlası her tekrar girişinde ve son menüde 0 bayt.

İlk ve son maç sonuç anında renderer PSS 763,52 → 856,43 MiB (+92,91 MiB); Devam sonrası ilk menü ölçümü 851,50 MiB. Sayım JS heap/GPU toplamı veya fiziksel cihaz ölçümü değildir. Tek koşu sızıntı kanıtı değildir; B07 açık. Önceki farklı aday/yükle kesin tasarruf karşılaştırması yapılmaz.

Çıkış kodu 1: test koşucusu hatalı olarak 10 zafer zorunlu tutuyordu; doğal mağlubiyet nedeniyle 15/60 sn menü verisi diske yazılmadı. Ham geçerli sonuç/ilk menü ölçümleri korunuyor ve koşu tam geçiş sayılmıyor. Yeni koşucu zafer/mağlubiyet başına doğru kat değişimini ve sürekliliği doğruluyor, kabulden önce ham zaman serisini kaydediyor. Oyun kaynağı ve dengesi bu QA işleminde değişmedi.
