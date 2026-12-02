# V310 yerel aday — geri kazanım

Bu klasör tam oyunun yerine geçmez. A09 test ZIP'inin içindeki exact index.html gereklidir (SHA256 ddb99cee5ffecf2f055e905355726407b238847750194fa1f926265b7a686fd3). Bu baz 10 yeni arenayı zaten içerir. v310-recovery-delta.gz gerçek 44 byte splice farkıdır; v310-restore.py SHA256 doğrulamasıyla son aday HTML'yi birebir üretir. Yerelde geri üretim ve cmp PASS.

`python v310-restore.py ArenaForgePro_V310_A09_Saha_Hizasi_TEST.zip restored.html`

Son HTML SHA256 e36a3a2f0f3ef1cd61ee77fb4e55a0458fdb5247f5bc44881b366cec51a03be2.
Son ZIP ArenaForgePro_V310_Tum_Modlar_Saha_Yakin_TEST.zip, 47137545 bayt, SHA256 17de38044270ed8c480a4deedbe545b101c146c5f02403211eda530744268da4.
ZIP CRC doğrulandı. Tam HTML, ZIP ve görsellerin bağımsız yüklemesi henüz yapılmadı; yerel git DNS hatası. Bu kayıt ve delta yayın/Android kaynaklarına uygulanmaz. Main/Play değişmez.

330 geometri, 2970 çıpa, 15 mod seçimi, 1062 portal hasarı, 112 inline JS kontrolü geçmişti. Tam gerçek cihaz maçları/online/ödüller açık.
