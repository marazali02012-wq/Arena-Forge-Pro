# 327 ücretsiz sunucu provası · 13 Aralık 2026

**Geçiş kapalı.** Sunucu tabanı 6be25e5, istemci 94a8747f, hakem 35ebb6a9. Yerel Linux, Node 24.22.3, Playwright 1.62.1. AGENTS, aktif liste, R1.2 ve 0756b665 takip kaydı kontrol edildi. Ayrı kesin şartname bulunamadı. Minyon ve görseller kapsam dışı. Hile önleme ve sunucu kararı değişmedi.

## Tek maç bellek ölçümleri

| Çalıştırma | 1v1 Chromium | 1v1 toplam | 2v2 Chromium | 2v2 toplam |
|---|---:|---:|---:|---:|
| Tam hakem |1065.0|1560.7|1322.5|1579.7|
| Önceden görselleri küçültülmüş deney |442.2|608.1|455.6|625.1|
| Aynı deney, Playwright Headless Shell 151.0.7922.34 |417.5|561.0|435.8|601.9|

MiB, yaklaşık 120 ms arayla Linux PSS örneklemesi. Chromium sütunu Node alt süreçlerini, toplam sütunu ayrıca ana Node sürecini içerir. Ayrı tepe değerleri toplanmaz. Yerel tek koşu, gerçek Render cgroup ölçümü veya yük garantisi değildir. QA tarayıcısı Playwright varsayılan sandbox ayarını kullanır. Canlı sandbox ayarı değiştirilmedi. Tek hakem bile 512 MiB üstünde. Diğer servisler, iki eşzamanlı maç ve yeniden başlatma ek maliyet getirir. Bu sonuçlar tüm olası ücretsiz mimarileri elemez.

Görseller yalnız çevrimdışı deneyde küçültüldü. 1039 görüntü URL'si değişti. Tam ve deneysel 2v2 koşularında kabul edilen kart sayıları ve durum özetleri ayrıştı. Aynı tohumla belirli aralıklarda eldeki ilk oynanabilir kart denenir. Bu uyarlamalı yük birebir sabit komut tekrarı değildir. Ayrışmanın tek sebebi görseller olarak gösterilemez. Deney canlı sunucuya bağlanmadı. İlk Arena denemesinde ikinci tarafın koordinatı iki kez çevrilmişti. Son tabloda iki tarafın da oynadığı düzeltilmiş koşu var.

## PostgreSQL

Yalnız izole QA için, mevcut result.sql sonrasında kolosus/pg327.sql. AFP_JOURNAL=postgres, AFP_FOUR_MAX=1, AFP_FOUR_DB tanımsız. SQLite yolu varsayılan kalır. Canlıda SQLite hakem seçeneği etkin bulunmadı. Var olan bir diskten satır aktarımı yapılmadı.

Tek etkin Kolosus odası. Kimliği doğrulanmış sunucu dışında RPC kapalı, tablo RLS ve rol kısıtlı. İlk kurulum, koltuk sırası ve tohum sabit. Boş adımlar sayaç ve son durum özetiyle temsil edilir. Kabul edilmiş hamle ve bot girişleri ayrıca saklanır. Yeni süreç ilk durumdan oynatır ve son özeti doğrular. Çakışan yazıcı eski sıra numarasıyla ilerleyemez. Kanonik sonuç ve aktif kaydın silinmesi tek işlem. Sıralamasız Kolosus mevcut ödül ve kupa kuralını korur. Yeni ödül dağıtımı yok. Eski SQLite dosyasıyla aynı anda açmayın.

Her adım kalıcı onay bekler. 100 ms başına bir adım hedefinde maç başına yaklaşık 10 RPC/sn artı hamleler gerekir. Gecikme, ağ kotası, WAL ve uzun maçlarda tam yeniden oynatma süresi canlıda kabul edilmedi. 36000 günlük girdisi üst sınırı ve 60 saniye başlatma süresi aşılırsa otomatik devam garantisi yok. Operasyon sırasında hata halinde yeni oda açmayı durdurun, aktif satırı silmeyin. Bekleyen sonuçları mutabık kılmadan SQLite'a dönmeyin.

İzole PostgreSQL 19, doğrudan pg test adaptörü ve gerçek Chromium. 4 farklı oyuncuyla süreç çıkışı, farklı sırada dönüş, aynı koltuklar ve önceki kabul edilen komut doğrulandı. Negatif testler yetki, sahte durum özeti, eski yazıcı, koltuk değişimi, geçersiz karar, eşzamanlı iki sonuç ve biten oda kimliğinin tekrar kullanılması. SQLite sunucu regresyonu geçti. Gerçek Supabase ağ gecikmesi ve uyku sırasında oturum yenileme açık.

## Tekrarlanabilir komutlar

Depo kökünde özel AFP_FOUR_HTML tam hakeme, CHROMIUM çalıştırılabilir dosyaya, NODE_PATH sabitlenmiş Playwright ve pg/ws modüllerine, PGB özel PostgreSQL bin klasörüne işaret eder. psutil gereklidir.

```sh
d=sunucu/qa/free327
export AFP_PACKED_DIR="$(mktemp -d)/packed"
node "$d/build.cjs" "$AFP_PACKED_DIR"
for m in arena four; do
  python3 "$d/memory.py" "$m" full
  python3 "$d/memory.py" "$m" packed
done
# Headless Shell ölçümünde CHROMIUM değişir ve yalnız packed koşulur.
bash yayin/rc1/fresh-pg.sh node --test sunucu/kolosus/{pg327,disconnect,session,queue,gateway}.test.cjs
bash yayin/rc1/fresh-pg.sh node --test sunucu/kolosus/pg-restart.test.cjs
# RENDER_SRC temiz sunucu, AFP_PACKAGE_HTML tam istemci
node --test sunucu/qa/render.test.cjs
```

## Canlı engeller

- 327 istemcisi nativeDuel göndermiyor. Önceki 1v1 tarayıcı testi duel/browser-pair.cjs içinde rc1/client.cjs yamasını uyguluyor. Yamalı yönetilen akışta kopuş abort ile biter. 1v1 süreç kurtarma açık. Tam istemciye geçiş, kayıt ve ödül koruması ayrıca kabul edilmeden yeni paket veya sunucu geçişi yapılmamalı.
- Korumalı veritabanı kopyasında 16 kayıt ve tek profil eşleşti. Bağımsız tam yedek, roller ve ayrı geri yükleme eksik. Eski kayıt istemcileri açıkken cloud.sql yazma yetkisini keser. Canlı migration veya dağıtım uygulanmadı. Geri alma gerekmiyor.
- 327 paketlerine dokunulmadı. yayin/rc1/sign-327.sh mevcut yükleme sertifikası ve özgün AAB hash'ini denetler. Anahtar yokken imzasız kaynak korunur. Play Console kodu, gerçek anahtar ve son yayın onayı açık.
