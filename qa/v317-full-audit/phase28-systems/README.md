# Faz 28 sistem denetimi — Sefer tekrar ekranı
- Kaynak commit: `0a96060e5b0e71154d6b59b8fd9bb3dffce12a8b`; exact HTML SHA256 `d47d0712bc03cea9b444bca08b0cf5f73362c9354a095b83a5c0df52d84bb39b`.
- Sunum adayı SHA256: `c46a15b7dc1571164b363bd5fbb7a45de2f96ced59ca45d32f0965dac6d1d92b`. Ana dal, ortak işaretçi, Play ve canlı servis değişmedi. Oyun HTML’i ve görseller GitHub’a eklenmedi.
- Kök neden: bitişte `battle-ended` eklenirken `battle-live` kalır. Tekrar, `battle-ended`i kaldırır. AFQV’nin eski gözlemcisi yalnız `battle-live`i izlediğinden ikinci maçın başlangıç cüzdan kopyasını almaz. Sonuç ekranı iki maçın farkını gösterir. Düzeltme yalnız gözlemcide aktifliği `battle-live && !battle-ended` yapar; ödül, kayıt ve savaş motoru değişmez.
- Kaynak tabanlı RED/GREEN: eski +322 kredi / +135 TP / +165 sezon XP; aday +282 / +100 / +120. Menüden yeni giriş ve ardından tekrar; AFK mağlubiyette sıfır ve sonraki ödül senaryoları geçti. Bu test gerçek oyun maçı değildir.
- Tekrar uygulanmayan doğrulanmış düzeltmeler: haftalık ve başarı talebi kayıt reddinde makbuz ile bakiye birlikte geri döner; kaynak testinde 4 temel vaka ve iki sıra (haftalık→başarı, başarı→haftalık) geçti. Türkiye saatinde hafta ve ISO yıl geçişi 2/2 geçti. Sandık eski açılış katmanı temizliğinin `afpDismissReveal` bağlantısı kaynakta mevcut; burada yeni sandık maçıyla çalıştırılmadı.
- R1.2: TRACE-DEBUG, FRAME-AUDIT, RED-TEST ve REGRESSION-GATE; ekonomi formülü/üretim verisi değiştirilmedi. Fiziksel Android, canlı ve yayın onayı kapsam dışı. Önceki `parallel/v317-systems` kanıtı: `4eb418d82dbfe84d287f68e139ad88994f8e22b2`.
- Geri dönüş: `python apply.py ADAY.html GERI.html --reverse`. `cmp` exact Faz 28 kaynağına birebir döndüğünü doğruladı. Aday uygulama: `python apply.py TABAN.html ADAY.html`; farklı SHA veya mevcut hedef dosya reddedilir.

## Yerel Chromium 142: 740×360 ve 800×360 gerçek maçlar

Yerel misafir test profili seviye 20 kartlarla hazırlandı, ilk giriş eğitimi test bayrağıyla atlandı ve rastgele sayı üretimi seed 317 ile başlatıldı. Sağlık, bitiş, kayıt, ödül veya oyun saati enjekte edilmedi. Bir gerçek kart, sıfır büyü ile doğal yenilgi, görünür **Tekrar Dene** düğmesiyle aynı aşamaya geçiş, gerçek kart sürüklemeleriyle doğal Sefer 1 zaferi. Farklı gerçek zamanlı savaş süreleri ve hamle ayrıntıları kayıtta; iddia eş savaş süresi değil, aynı ödeme koşulunda kazanılan ödül ve kaydın eşliğidir.

| Boyut | Gerçek zafer ödemesi (kredi / TP / sezon XP) | Taban zafer ekranı | Aday ekranı | Sandık zafer karosu |
|---|---|---|---|---|
| 740×360 | +282 / +100 / +120 | +322 / +135 / +165 | +282 / +100 / +120 | +2 → +1 |
| 800×360 | +282 / +100 / +120 | +322 / +135 / +165 | +282 / +100 / +120 | +2 → +1 |

- Her koşuda yenilgi +40 kredi / +35 TP / +45 sezon XP ve hikâye ganimeti yok; akut sorun ödemede değil, sonraki maçın ekranındaydı.
- 740 gerçek sandık sayısı taban ve adayda 0→1→1→2, kayıp ve zafer birer farklı sandık kimliği ödüyor; iki yeniden açılışta kimlikler korunuyor. 800'de sandık yalnız görünür karo olarak ölçüldü.
- Cüzdan 250→290→290→572; zaferde tek H1, +2 Ruul parçası, tek Hikâye Sayfası, tek zafer/tek mağlubiyet ve Aşama 2. Dört koşunun her birinde iki yeniden açılışta kayıt korundu ve pageerror sıfır. Önce/sonra gerçek PNG'ler gözle kontrol edildi, sonuç yazıları okunuyor ve düğme düzeni korunuyor.
- 800 ilk testinin sürücüsü `verify-native-800-observed.py`. Geliştirilmiş `verify-native.py` gerçek sandık envanteri ve kalıcılık kontrolü ekler. `bash run-pair.sh` ilgili iki exact SHA kapısı ile çalıştırır; `CHROME` yerel Chromium yürütülebilir dosyasını gösterir.
- Bu, tarayıcı QA'sında doğrulanmış izole sunum adayıdır; ortak oyun veya fiziksel Android/yayın onayı değildir.
