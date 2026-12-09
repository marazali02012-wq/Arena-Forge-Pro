# V317 · Çevrim içi ikinci oyuncuda otomatik kart çekme

**Kök neden:** cycleBattleCard her iki koltukta teslim edilen kart için yerel çekim kuyruğuna bir zaman ekliyordu. Ev sahibi kuyruğu normal motor adımlarında işliyordu. İkinci koltuk motor adımı çalıştırmaz; sunucudan yönlendirilen ev sahibi zamanını ve sahnesini çizer. Anlık durum uygulaması yerel çekim kuyruğunu tüketmediği için el ilk kartlar bitene kadar küçüldü; 5 karttan sonra yelpaze boş kalabiliyordu. Üç tam maçın görsellerinde bu gözlendi. Bayrak/portal sonucu oluşsa bile bu, maçın adil olduğu anlamına gelmez.

**Düzeltme:** Mevcut zamanlanmış oyuncu çekimi tek fonksiyona ayrıldı. Ev sahibinde önceki akış aynen çalışır. İkinci koltuğun geçerli anlık durumu kabul edilip gerçek oyun saati güncellendikten sonra yalnız **kendi** sırası dolan çekimi işler. Bekleyen öğe bir kez çıkarılır; enerji harcaması, zaman, temel çekme gecikmesi, kart döngüsü, karşı takım/bot, hasar ve ödül kodu değişmedi. Canlıya yama uygulanmadı.

Aday girdi: 062050b4000508e7c4c70ec2810befee77bd2f858d78136fafa43d203092700a. Çıktı: 30fca53e5116e1d2bc4aa911f847cad3ccbbb41f37d1b0cb2729fbff2cfe8c2d.
- RED: tek doğal kart oynandı. 9. saniyede ev sahibi 5'e döndü, ikinci oyuncu 4'te kaldı; süresi geçmiş kuyruk hâlâ bekliyordu.
- GREEN: Karanlık Geçit, Sancak Hâkimiyeti, Gizli Bölge; 740×360 ve 800×360 bağımsız yerel tarayıcılar. İki koltuk 5→4→5, birer çekim, tek ıskarta ve tek eksilen çekme destesi. [Durum verisi](EL-SONUC.json) / [önce–sonra](EL.webp).
- Yeniden üretim: python apply.py ORIJINAL_ADAY.html ONARILMIS_ADAY.html; mkdir -p red green green-flag green-secret; bash run.sh dark 27865 ORIJINAL_ADAY.html red (beklenen başarısızlık); bash run.sh dark 27865 ONARILMIS_ADAY.html green; bash run.sh flag 27864 ONARILMIS_ADAY.html green-flag; bash run.sh secret 27866 ONARILMIS_ADAY.html green-secret; python collect.py.
- Geri dönüş: önceki HTML sabit; yamayı uygulamamak yeterli. Fiziksel Android, gerçek hesap ve canlı test bu çalışmada yok.

Tam maç tekrarı: Onarılmış HTML ile Karanlık Geçit orta koridorda tamamlandı. İki koltuk ilk 5 kartın ötesinde sürükledi; iki istemcide tek, tutarlı sonuç. Ayrıntılar [TAM-MAC.json](TAM-MAC.json). Sancak ve Gizli Bölge için yamalı tam maç tekrarı açık; 5→4→5 onarımı üçünde de yeşil.
