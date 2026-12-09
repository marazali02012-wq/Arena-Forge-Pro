# H10 · Yerel 2v2 sonucu solo ödül yolundan ayrıldı

Oyunun dört koltuklu yerel motor adayı, ortak boss düştüğünde tek kişilik Kolosus bitişini de çalıştırıyordu. Kontrollü RED: solo Zafer açıldı; yerel test profili 250 → 450 kredi, 0 → 1 zafer ve 1 → 2 Kolosus kademesine geçti. Sadece ekranı gizlemek ödül ve kayıt hatasını bırakırdı. Ayrıca ilk önlemden sonra solo hasar sarmalayıcısının yazdığı 'win-pending' ölçümde görüldü.

Düzeltme yalnız işaretlenmiş izole 4-koltuk boss durumunu kapsar. Tek kişilik hasar sonucunun ilerleme yazımı, portalı sıfırlayan bitiş ve eski ödül perdesi bu bağlamda atlanır. Can 0 olduğunda motor durur; host yalnız doğrulanmış yerel sonuç alındığında 'Kolosus yenildi' gösterir. SQLite kayıt sayısı 1; kayıt öncesi sonuç görünmez, eksik makbuz reddedilir, aynı sonuç tekrar geldiğinde tek mesaj kalır. Portala, hasara ve ekonomiye yeni değer verilmedi.

Kontrollü normal solo mod Zafer + ödül + kademe davranışını korudu. Gerçek kazanan kuralı ve canlı ödül henüz kararlaştırılmadı. Bu izole QA sonucu; ana oyun HTML, canlı servis, Play veya fiziksel Android değişmedi. Geri dönüş: bu QA katmanını kullanmadan kolosus-poison-owner adayını yeniden üret. Bekleme ve sonuç ekranları ayrı görsel olarak saklandı.
