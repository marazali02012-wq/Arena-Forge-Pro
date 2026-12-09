# İlk eğitim savaşı: kart gelmeden zaman işliyor

Android RED: [48254907797](https://github.com/marazali02012-wq/Arena-Forge-Pro/actions/runs/48254907797), 740×360 ve 800×360, kart atılmadan süre zaferi ve ekranda ödül. Bu RED’de kalıcı ödül denenmedi.

Kök neden: afFtueStartBattle rakip ortak portalını kısıyor; ana tick ilk karttan önce de ilerliyor; resolveMatchTimeout kalan ortak canı normal azami cana oranlayınca oyuncu daha yüksek sayılıyor. Ölçüm: 39.819 ve 10.186. Portal değerini eşitlemek eğitim temposunu bozar; genel süre skoru değişikliği diğer modlara taşar. Aday yalnız ilk eğitimde, gerçek kart sayısı 0 iken savaş simülasyonunu başlatmaz; kart seçimi/yerleştirme ve çizim açık. İlk başarılı karttan sonraki süre, portal canı, denge, ödül ve diğer modlar korunur. Yayın değişikliği değil.

Yerelde önceki V317 tabanından alınan gerçek tick başında RED ve adayda 5/5 izole kontrol. CI güncel kart görseli tabanında aynı RED/GREEN kontrolünü yeniden alır; sonra iki Android ölçüsünde 12 sn gerçek kullanıcı girdisi olmadan aynı süre ve sayaç, dokunmatik kart sürükleme, ilerleyen süre, doğal zafer, ödül ve zorla kapatıp açma sonrası kayıt. Görsellere CI sonunda bakılacak. Geri dönüş: bu aday yamasını derlemeden çıkar, kart-görseli kabul SHA’sına dön. AAB, ana dal, fiziksel cihaz ve Play yok.
