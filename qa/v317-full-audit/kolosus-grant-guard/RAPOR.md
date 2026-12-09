# H10 · Kolosus test dağıtımı tekrar yazılmıyor

Gerçek V317 yerel bitiş akışının 740×360 kanıtı, geçici SQLite dosyasına test sonucu olarak alındı. Ödül muhasebesi yerine yalnız seçilen sahte koltuklara birer denetim işareti konuldu. Koltuk 1 ve 3 yalnız test verisidir; oyunda kimin kazanacağı, kaç ödül alacağı veya kaybedene ne olacağı bu kodda tanımlanmadı. Hesap kimliği, kupa, miktar, bakiye ve gerçek ödeme yok.

- 12 bağımsız süreç aynı test dağıtımını istedi; yalnız biri yazdı, seçilmeyen 2 ve 4'e hiçbir kayıt düşmedi.
- Bitiş kaydı yokken, yanlış bitiş kimliğiyle veya aynı maç için farklı koltuk listesiyle ikinci dağıtım engellendi. Aynı liste farklı sırayla gelirse tekrar sayıldı.
- İki satır hazırlanıp işlem tamamlanmadan süreç durdurulunca 0 satır kaldı. İşlem tamamlanıp cevap gönderilmeden kesildiğinde tekrar çalıştırma eski sonucu okudu; yeni satır eklemedi.
- 3 test maçı, 6 işaret, gerçek ödül 0. SQLite bütünlük kontrolü geçti.

Bu, ileride yetkili sonuçtan türetilecek dağıtımın bir kez yazılabilmesi için QA adımıdır. Kazanan kuralı, gerçek ödül, çevrimiçi sunucu ve üretim veritabanı entegrasyonu açık. Canlı, 1v1 ve Play değişmedi. Geri dönüş: bu QA klasörünü kaldır. Test: `python check.py`; veritabanı test sonunda silinir.
