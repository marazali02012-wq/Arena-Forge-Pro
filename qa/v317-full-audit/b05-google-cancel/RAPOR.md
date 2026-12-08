# V317 B05 | Android Google giriş penceresi geri dönmezse

- Dal: recovery/v317-full-audit. İşlem öncesi dal başı: 8e01780ceaf072c296016ffca7f4904fc20f8cb0.
- Kök neden: Android dış tarayıcıyı açınca form kilitleniyordu; kullanıcı pencereyi dönüş bağlantısı oluşmadan kapatırsa Android onResume oyuna OAuth tamamlanma bildirimi vermiyordu. Canlı hesap kullanılmadı.
- Değişiklik: Android köprüsü dış tarayıcıyı açtığını bildirirse giriş ekranında **Google girişini iptal et** görünür. İptal, henüz işlenmeyen bekleyen denemeyi kaldırıp formu açar. Daha eski bir dönüş bağlantısı yeni denemeyi silmez. Hesap, canlı ayar ve Play değişmedi.
- Alternatifler: Android onResume ile otomatik iptal normal dönüşte yarış oluşturabilir; süre aşımı kullanıcıya gereksiz bekleme yükler. Açık iptal düğmesi daha dar değişikliktir.
- Kaynak: build.py, mevcut B04 aday HTML içindeki AFQA_ENTRY_V36067 ve AFP_GOOGLE_PKCE_V360162 betiklerinde benzersiz yedi dönüşüm. Ters yönde yeniden uygulama önceki dosyayı bayt bayt verir. İki betik Node sözdizimi kontrolünü geçti.
- Önce SHA256: e36c50b0072e2c0b94e6e6b8bc9df9641db2336c2aed5db17d8ee756909ce092.
- Sonra SHA256: 7897faa621ea22cabbeb1c8410ca0650a975fefd79616cad02ee1e02afaa47d0.
- Test: gerçek istemci betiklerinin çalıştığı izole Chromium ve benzetilmiş Android köprüsü. Önce 2/2 genişlikte kilit oluştu; sonra 2/2 genişlikte düğmeye basınca Google ve Misafir yeniden etkinleşti, geç gelen eski yanıt yeni denemeyi bozmadı. Başlangıç 7/7, dönüş 4/4. Ayrıntılar result.json.
- Görsel denetim: 800-before.webp; 740 ve 800 piksel için pending ve cancelled kareleri. 740×360 ve 800×360'da iptal düğmesi sağ sütunda, gizlilik düğmesi ve diğer kontrollerle çakışmıyor. Bunlar test ortamı ekran görüntüleri.
- Geri dönüş: bu commit'i revert et ve önceki SHA256 ile adayı yeniden kur.
- Açık: gerçek Android tarayıcı dönüşü/Google hesabı, canlı profil ve kayıt senkronizasyonu. Sırada yerel misafir/hesap kayıt yalıtımı denetimi. AAB yayınlanmadı.
