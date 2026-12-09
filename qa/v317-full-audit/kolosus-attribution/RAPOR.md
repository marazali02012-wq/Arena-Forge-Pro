# H10 · Kolosus hasarının takım/koltuk kanıtı

V317'de iki farklı eski kural bulundu. Taş Kolosus solo PvE'de boss yenilince tek oyuncu kademesi ve ilgili PvE ödülü ilerler. Kristal Kolos Sınavı 1v1 bileşeninde merkez kontrol puanı 100'e ulaşınca, süre dolarsa yüksek puanlı taraf kazanır; kristalin sıfırlanması tek başına maç sonu değildir ve bu akışta ödül bastırılır. İncelenen sunucuda Kolosus kuyruğu kapalı. Yeni dört koltuklu, tek gerçek boss'lu karşılaşmanın kazananı bu kurallardan hiçbiriyle otomatik belirlenmedi.

Yalnız yerel denetimde gerçek V317 motorunun `af264CombatEvent('damaged', ...)` olayına ölçüm eklendi. Tam uygulanmış boss HP kaybı normal ve ikincil vuruşlardan alınır; bilinen oyuncu birimi kendi koltuk/takımına, kaynağı verilmeyen etki ayrı haneye yazılır. Ham saldırı değeri, istemci beyanı ve varsayılan kaynak kullanılmaz. Kaynağı bilinmeyen değer iki takım arasında dağıtılmaz.

740×360 ve 800×360 koşularında dört ekran kart oynadı, boss canı gerçek motor vuruşlarıyla 336'dan 0'a indi, takım ve kaynaksız toplam iki koşuda da 336'ya eşitlendi. Sonuç bir kez geldi ve yeniden bağlanma geçti. Kaynaksız etki mevcut; bütün özel yetenekleri bir takıma yazabildiğimizi iddia etmiyoruz. Hakem kuralı, sonucu kazanan takıma işleme, kupa ve ödül uygulanmadı. Ana HTML, canlı, Play ve 1v1 değişmedi. Geri dönüş: bu QA klasörünü kaldır.

Kaynak kontrol noktaları: V317 SHA256 1f422eaca8033a59f7fcd5c8632d0110d4acd091fde3580c7fb80e6aa5353dd2; `newColossusState`, `colossusStep`, `resolveMatchTimeout`, `__AFPColossusRaidReadV36074`; yerel sunucu incelemesi önceki H10 yayın tablosunda. `node check.cjs`; `QA_WS_MODULE=<ws-mutlak-yol> CHROME=<chromium> python browser.py <tam-v317-html> <çıktı> 740` ve 800.
