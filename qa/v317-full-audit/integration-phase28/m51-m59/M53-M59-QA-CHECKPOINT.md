# M53 ve M59 QA kontrol noktası

Bu commit sadece denetim kaydıdır. Oyun kaynağı, özel görseller ve yayın dalı değişmedi.

## M53 — Kırağı Dokuyucusu (`afn_kiragi_dokuyucusu`)

- İncelenen aday: 110.614.080 baytlık sıkıştırılmış `f37c504f4733d335ab184c1e402f270c23a20219838debbd1017c8d340ec3d09`. Tam SHA-256 akışta doğrulandı. Bu, eski 116 MB aday veya M59 adayı değildir.
- Gerçek JS işlevleri ve sentetik Canvas/konum gözlemcisiyle 24 kaynak vakası: iki takım × üç koridor × dört durum. Altı geçerli aynı-koridor vakasında gerçek kök ve düğüm doğru hedefte; kristal halka, yakındaki ilk canlı birime bağlanıp merkez ve ölçek değiştirdi. Örnek: kök hedefi x=.550 / 35 px, yanlış komşu x=.558 / 64 px.
- Altı hedef-etkiden-önce-koridor-değiştirir negatif kontrolünde kök, düğüm ve halka çıkmadı. Zorlanmış oyuncu/etki sonrası hedef koridor değişimleri yalnızca sentetik tanıktır; doğal erişim kanıtı yok.
- Kaynak vaka çıktısı SHA-256: `eddf084a7654908cf99400e448bfa1c2d13924900b59061463aaa60e45907f57`. Sonraki gerçek maç kapısı: tek isabetle kök hedefi UID, yakın komşu ve kristal halka merkezini aynı karede yakalamak. Uygulama yaması veya görsel kabul yok.

## M59 — Zincir Kıran (`afn_zincir_kiran`, görsel işi A08)

- İncelenen ayrı aday: 111.308.885 baytlık `2234ff3ce4821c62260205527e561da9a9ea3612b20d03ddce9328f69bd742d4`. Tam SHA-256 doğrulandı; aday byte-exact yerel servisle sunuldu. 800×360 Chromium, Sefer 6 doğal BOT akışı amaçlandı.
- **Teknik engel:** Tek sınırlı deneme 6,387 saniye duvar süresinde yükleme sırasında renderer çökmesiyle durdu (çıkış 1). Açılış, oyuncu hamlesi, çizim breakpoint'i, zincir, sonuç veya ödül kanıtı yok. Ölçüm cgroup veya renderer bellek veremedi; bellek/yama/oyun arızası teşhisi konmadı. Chromium kapandı.
- Sonuç SHA-256: `59bbfab538d1109e1052caa7b5832fef1bd63b67d424955e3c866da73aef1874`; teşhis günlüğü: `952cf41b7cd90f30becc750525ce44402f65399eb38a82bb9dbc02bc2e491088`. Önce ortamın açılış kararlılığını iyi bilinen aynı boyutlu kontrolle ayır; zincirin elde birleşimini 800 doğal savaşta tamamlanmış sayma.

M51–M59 tam görsel matris kabulü bu kayıtta yok. Canlı oyun, fiziksel Android, birleştirme veya Google Play onayı değildir.
