# V328 — R4 büyü, efekt, çizim denetimi (kaynak + mevcut atlas)
Taban SHA-256 c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743, 121575617 B. Exact yerel R4, 116 script. HTML ve oyun kaynakları değiştirilmedi.
## 25 güncel büyü
AF332_SPELLS ilk tanımları yetkili son ad/değer değildir: AF334_DEF ve af334Install bunları değiştirir; AF334_ORDER komutanın beşli listesini seçer. 25/25 ID mevcut komutan listesinde, 25/25 AFX afnew_ID şeridi ve AF332_SPELL_ART (256×256) ikonu var. Bunlar kaynak erişilebilirliği, gerçek maçta kullanım kanıtı değildir. Birçok AFV310 özel çizim yolu fallback şeridinin önüne geçebilir. Tüm ikonlar ve atlaslardan 4 seçilmiş kare görsel olarak incelendi; puan, canlı mod veya animasyon kabulü verilmedi.
| ID | Güncel ad | VFX türü | Görsel kontrol önceliği (sadece ham atlas) |
|---|---|---|---|
| ru_lava | Kızıl Kuyruk | meteor | meteor/zemin uyumu |
| ru_spirit | Kor Yemini | buff | fire_ring ile aynı piksel; dost güçlendirme |
| ru_wall | Kül Çemberi | zone | alan sınırı ve süre |
| ru_wave | Alev Geri Tepmesi | wave | 8 karenin 6'sı kenara temas; geri tepme hizası |
| ru_ash | Can Külleşmesi | curse | mor işaret, gerçek soul burn, impact erken dönüşü |
| va_bolt | Fırtına Tokmağı | bolt | altın tokmak ikonu/ham şerit farklı; özel çizim önceliği |
| va_storm | Rüzgâr Siperi | shield | kalkan alıcısı/itme |
| va_chain | Gök Yarığı | wave | tokmak gidiş/dönüş ve AFV310ChainDraw |
| va_wind | Gök Zırhı | shield | doğru dost alıcı |
| va_cyclone | Fırtına Siperi | shield | portal kalkanı; AFV310CycloneDraw |
| te_circle | Yeşil Şifa | heal | gerçek şifa alıcısı |
| te_thorns | Dallanan Şimşek | chain | ham yeşil şerit çok ince; zincir çizimi ayrı |
| te_bond | Kök Bereketi | buff | gold_runes ile aynı piksel; harcama makbuzu |
| te_roots | Kök Çekimi | vortex | AFV310PullDraw, gerçek çekilen hedef |
| te_fury | Kök Sarsıntısı | stone | quake_wave ile aynı piksel; AFV310QuakePulse |
| no_slow | Ayaz Soluğu | ice | buz hareket yönü |
| no_shield | Kırağı İğneleri | ice | AFX.spear/NeedleContact ile gerçek isabet |
| no_blink | Buz Çatlağı | ice | zemin/çatlak |
| no_rewind | Kış Barikatı | ice | ham kalp/kalkan formu ikonla benzer; gerçek barikat AFV310WallAdd |
| no_seal | Sonsuz Ayaz | ice | gerçek dondurma hedefi |
| al_clone | Gölge Dikilitaşı | stone | ham taş figür vs dikilitaş ikon; AFV310ObeliskNote |
| al_dark | Gölgeli Kudret | grow | grow_aura ile aynı yeşil piksel, mor ikonla kimlik farkı; AFV310MightNote |
| al_blades | Gece Kanadı | wave | kartal yönü ve gerçek isabet |
| al_drain | Karanlık Boynuz | stone | boynuz/koşu yönü, AFV310HornRecord |
| al_death | Karanlık Yankı | summon | gerçek ruh kopyası/çağrı |
## Atlas envanteri
- AFX 66 anahtar = 41 genel + 25 büyü. 62 farklı piksel payload; 4 alias. 528 kare otomatik boyut ve alfa kontrolü; boş kare 0. 66/66 şerit boyutları beklenen fw*n × fh ile eşit. 21 şeritte en az bir alfa sınır teması var, tek başına kırpılma kusuru değildir.
- 41 genel: slash_arc, slash_arc_red, heavy_impact, spear_thrust, dagger_stab, claw_marks, punch_shock, sparks_light, portal_hit_blue, portal_hit_red, quake_wave, fire_explosion, fire_ring, meteor, crystal_burst, ice_ground, electric_sparks, shadow_wave, curse_mark, leaves_burst, heal_glow, grow_aura, gold_runes, arcane_burst, holy_hammer, shield_bubble, vortex, summon_circle, summon_circle_spirit, summon_circle_red, death_dissolve, death_dissolve_necro, fireball, ice_bolt, shadow_orb, energy_orb_arcane, cast_ruul, cast_valen, cast_terrin, cast_noella, cast_alayna.
- AF285_FXLIB 16: fx_dome12, fx_storm_bind, fx_earth_burst, fx_holy_light, fx_poison_flask, fx_fire_shield, fx_ice_slash, fx_shadow_strike, fx_chains, fx_vines12, fx_302_ice, fx_302_forge, fx_302_ram, fx_302_earth, fx_302_hook, fx_frost_heal. 16/16 çözüldü. Bunların yanı sıra ayrı boss/minyon/imza/özel AFV310 efekt çizimleri, Canvas prosedürel çizimler ve parçacıklar vardır; 82 tüm oyun efektlerinin kesin sayısı değildir.
- Görsel öncelik: al_dark/grow_aura düz yeşil ok ve kapsül; tema farkı. te_thorns ince çizgi; va_bolt/va_chain/va_cyclone, no_rewind, al_clone gibi ham atlaslarda ikon/etki kimliği farklı veya çok küçük. Önce gerçek aktif/fallback yolu ve savaş karesi; yedek artı veya ikonu körlemesine yeniden çizme. Genel darbe efektlerinde ince/küçük kıvılcım; portal kırmızı/mavi ayrımı korunmalı.
## Kullanılmayan adaylar — silme yok
- holy_hammer: afxAssets JSON dışındaki tam sözcük referansı 0. 11118 B kodlanmamış görsel. Dinamik çağrı ve gerçek maç kapsamı açık. Kullanılmıyor adayı.
- fx_dome12 (48742 B), fx_chains (56076 B): yalnız AF285_FXLIB tanımı, başka tam sözcük referansı 0. Ancak AF285_LIBKEYS=Object.keys(AF285_FXLIB) ve af285LibEmit sayısal sıra + ölçek kullanıyor; AF285_VFX.lib aynı sırayı okuyor. Sıra/protokol değişmesi riski: hiçbir anahtar kaldırılmadı. Eski secondarySpell fonksiyonunun tek isim geçişi tanımıdır, HERO_SPELLS hâlâ başka yerlerde kullanılıyor; bütün eski tablo silinmez.
## Performans ve çizim kaynakları
- AFX sheet(key) cache'i anahtara göre; alias src() tarafından tam kaynak string'e çözülür, sonra aynı kaynak için iki Image nesnesi yaratılabilir. Aynı 4 atlas: quake_wave↔afnew_te_fury; fire_ring↔afnew_ru_spirit; grow_aura↔afnew_al_dark; gold_runes↔afnew_te_bond. Alias meta dur/loop/blend/ground farklı; metadata birleşmemeli.
- Ayrı aday: afx-alias-cache.cjs (1dd86e4d), afx-alias-cache.test.cjs (3419efe2). Exact R4 pin, ters diff eşit; çıktı SHA-256 1f247497a46e620471fbd96c8422efbaa4f2dc5de76e0c0ac5b338028204abe3. Actual AFX source + mock Image 40/40, 4 çift × iki sıra × 5 yükleme/hata durumunda 2→1 Image, ayrı meta/başarı/hata korunur; yanlış giriş reddi. Bu aday browser decode/RSS/FPS ölçümü değildir. Her atlas 768×96 RGBA, teorik dört fazla tam decode tamponu 1179648 B (~1.125 MiB); tarayıcı mevcutta decode cache paylaşabilir, gerçek tasarruf bilinmiyor. Aday oyunla birleştirilmedi.
- AFX.draw aktif/pending filter ve unit scan, af285Draw aura/etiket/efekt döngüsü, af327DrawFx özel katmanlar, drawParticles çizimle beraber life ilerletir, drawShots benzer. Kare başına maliyet profili açık; oyun mekaniği/ömrü değiştirilmedi. Mevcut cap ve low-power dalları korunur.
- Tüm HTML literal data:image/*;base64 URI: 1039 geçiş, 895 farklı URI, 144 tekrarlı geçiş, toplam URI metni 115453899 B, birebir tekrarların teorik metin fazlası 42640 B (çoğu küçük placeholder); bu sayım görsellerin kullanım ispatı değildir. Büyük af_new_minions.js 45239566 B ve afp_motor.js 46334906 B script blokları. Minyon portre/atlas/FBX/alternatif skin ve boss görseli ayrımı henüz runtime kapsamı bekliyor; sırf tekrar diye dosya silinmedi.
- Native tarayıcı ve gerçek Android testleri, bütün dokuz modda effect key kullanım sayacı, GPU/RAM, görsel kare sekansı, kullanılmayanın kesin kabulü, yeniden çizimler açık. Ürün, canlı ve Play değişmedi.
