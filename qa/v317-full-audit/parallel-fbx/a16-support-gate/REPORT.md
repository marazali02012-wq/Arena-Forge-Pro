# A16 Orman Ruhu – Taze Filiz hedef ve şifa doğrulaması

Kesin mevcut geliştirme 0685df29a213725cb26119a350a96996b7fbd88c83ba122a91f3dd05784b6b29; fiziksel cihaz değil 2D yerel Chromium, ağ kapalı. 740×360 / 800×360, iki takım, üç koridor, dört hedef seçimi senaryosu; 48/48, 8.448 adım. Kaynak, minyon görselleri, canlı ve Play değiştirilmedi.

| Senaryo | 12 vakanın sonucu |
| --- | --- |
| Düşük can oranı | 200/500 dost +100 aldı. 95/150 dost, mutlak canı daha düşük olsa da doğru biçimde seçilmedi. |
| Hedef hazırlıkta başka şeride geçti | Hazırlık 702, gerçek atış 703; 95/150 dost +28, ayrılan ilk hedefe sıfır. |
| Hedef atışa geçtikten sonra başka şeride geçti | Önceden bağlanan hedef geçersiz; kimse şifa ya da sarmaşık şifa durumu almadı. |
| Uygun dost yok (%75/sınır ve üzeri) | Yetenek başlatılmadı, hiç şifa yok. |

Yan şerit, menzil dışı ve düşman her koşulda şifa almadı. 39.819 portal canı, kaynak canı, mevcut Orman Ruhu 2D sahnesi aynı. Testi oyun içi görünür yeşil/mavi iyileşme işaretiyle iki yön örneğinde gözle de kontrol ettim; yeni görsel kabulü veya doğal maç/telefon iddiası değil. Şifa sayıları bu kontrollü can değerindeki gerçekten ölçülen sonuçlardır; genel yüzdeyi yeniden tanımlamaz.

İlk deneme oyun tarayıcısı açılmadan test dosyasının yanlış okunan adı nedeniyle durdu (fixture.js bulunmadı). Yalnız test dosyası adı düzeltilip aynen mevcut sıkı beklenen sonuçlarla 48 vaka koşuldu. Başarısız doğrulama gizlenmedi. Tekrar: run.py EXACT.html FULL_SHA DIRECTORY; verify_support.py DIRECTORY/trace.json FULL_SHA.
