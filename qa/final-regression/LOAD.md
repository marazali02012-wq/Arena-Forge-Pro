# Aşırı yük denetimi, canlı cihaz değil

Kesin V313 c4d99ca... ve aday fe31047... tarayıcıda aynı 24 birimli kontrollü yakınlaşmada denendi. Yazılımsal Canvas, WebGL kapalı, 2x işlemci yavaşlatma, 740x360. İki boş açılış, iki karşılıklı 24 birim örneği. Eski ve yeni her iki yoğun koşuda da 33,4 ms kare bütçesini aştı. Eski kare aralığı p95 1066,6 / 1566,7 ms, aday 1050 / 1133,3 ms; örnek az (9–14 kare) ve bu laboratuvar zorlaması, gerçek telefon FPS ölçümü değil. Çökme ya da çizim hatası yok; bu sonuçtan kasma çözüldü denemez. Müşteri/gerçek hesap/canlı eşleşmeye dokunulmadı.

İlk koşuda az kare üretildiği için istatistik örnek kapısı önce durdu; ham hata korunuyor. Son ölçümde zaman penceresi uzatıldı ve 30 FPS altı değer ayrı işaretlendi. Perf-attribution.cjs sadece QA içindir; filtre ve gölgeyi ayrı ayrı izole ederek maliyeti ölçer, oyun içinden efekt kapatmaz.
