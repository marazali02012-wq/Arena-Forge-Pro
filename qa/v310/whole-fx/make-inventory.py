import json
from pathlib import Path
d=json.loads(Path('whole-fx-registry.json').read_text())
assert len(d['cards'])==59 and sum(len(h['spells']) for h in d['heroes'])==25
M=['# Arena Forge Pro · Oyunun tamamı için görsel efekt envanteri','','Kaynak: gerçek Chromium kayıtları. 59 aktif kart, 5 kahramanın 25 büyüsü ve 10 ana arena görsel anahtarı. Bu sayılar kaynak keşfidir; hepsi maç testinden geçmiş değildir. Test dalı; fiziksel Android, Play ve canlı ayrı.','','## Kapsam','','| Aile | Kapsam ve durum |','|---|---|',
'| Kartlar | Her kartta doğma, normal saldırı/atış, isabet, hasar tepkisi ve özel hazırlık/temas/toparlanma. Ölüm: 59 ayrı mezar taşı, iki taraf yerel doğrulama. Aşağıdaki 59 satır ayrı kabul ister. |',
'| Büyüler | Hazırlık uyarısı, yol/mermi, alan çizimi, temas, kalıcı iz ve yedek çizici; seviye varyantları. 25 ayrı satır aşağıda. |',
'| Ortak durumlar | Emici kalkan, bağışıklık, yavaşlatma, güçlendirme, büyüme, zayıflatma, donma, sersemleme, kök, ateş/zehir, şifa, engelleme, yansıtma, diken, kaçınma; her biri ayrı okunmalı. Sonsuz Ayaz birim donması yerel Chromium testinde doğrulandı; raid/kök ve diğer aşamalar ayrı. |',
'| Vuruş ve görsel yığılma | Kritik, element teması, beyaz flaş, hasar sayılarının yüzleri örtmesi; etkinin tarafı ve şiddeti. Yoğun savaş açık. |',
'| Bosslar | Kolosus, Örümcek Kraliçe, lonca bossu, sefer/kule bossları: giriş, hedef uyarısı, saldırı alanı, faz ve ölüm. Açık. |',
'| Portallar | İki takımda giriş halkası, portal kalkanı, hasar, onarım, yıkılma, normal ve yedek çizim. Birim kalkanından ayrı, açık. |',
'| Saha ve çevre | Her arena, parçacık, ışık, geçit ve arka plan; ekran sınırı ve büyü alanları. 10 görsel anahtar kayıtta; Echo ve mod özel yolları dahil denetim açık. |',
'| Oyun modları | Arena, Bayrak, Yankı, Kolosus (solo/2v2), Doruk Kulesi, Hikâye Seferi, Gökyüzü, Son Kahraman Ayakta, Lonca Bossu, etkinlik ve eğitim. Tam maç ve alt mod koşumları açık. |',
'| Ekran geri bildirimi | Kart koyma, büyü hedefleme, sayaç/uzatma, zafer/yenilgi, ödül/bildirim ve maç dışı görsel geri bildirim. Giriş ve HUD yerleşimi korunur. |',
'| Düşük cihaz | Görsel fallback, düşük güçte yoğun maç ve kare süresi. Fiziksel Android açık. |','',
'Kabul kapısı: iki taraf, 3 koridor ve küçük ekran gerektikçe; gerçek kareler, doğru zaman/mesafe, değişmeyen oyun hasarı/ödülü, ters kaynak denetimi ve uzak commit. Başarılı mevcut VFX korunur; kullanılmayan yedek kod aktif sorun sayılmaz.','','## 59 aktif minyon','','| Minyon | Özel hareket | Atlas girdisi | Yerel kapsam |','|---|---|---:|---|']
for c in d['cards']:
 st={'af37_kilicli_asker':'Yan Yana FBX, normal çelik, sahaya giriş ve mezar taşı yerel testte geçti; fiziksel cihaz ve çevrim içi açık','af37_agir_zirhli':'Çelik Siper, normal temas, mavi kalkan ve mezar taşı yerel testte geçti; kullanıcı kararıyla orijinal giriş parlaması','af37_orman_okcu':'Donduran Ok ve sıcak tonlu normal ok yerel doğrulandı; orijinal giriş ve isabet korunur'}.get(c['id'],'Oynanış örneği bekliyor')
 M.append(f"| {c['name']} | {c['ability'] or 'Özel rota incelenecek'} | {len(c['sheets'])} | {st} |")
M.extend(['','## 25 aktif büyü','','| Kahraman | Büyü | Çizim | Yerel kapsam |','|---|---|---|---|'])
for h in d['heroes']:
 for sp in h['spells']:
  st={'no_seal':'Lv1/4/7 birim donması iki tarafta geçti; hazırlık/alan/raid ayrı açık','no_blink':'Lv4 yavaşlatma göstergesi geçti; diğer aşamalar açık','ru_spirit':'Güçlendirme göstergesi geçti; diğer aşamalar açık','al_dark':'Büyüme ve güçlendirme göstergesi geçti; diğer aşamalar açık','va_wind':'Ortak emici kalkan iki alıcıda yerel testte doğrulandı; portal ayrı'}.get(sp['id'],'Oynanış örneği bekliyor')
  M.append(f"| {h['name']} | {sp.get('name',sp['id'])} | {sp.get('visual','—')} | {st} |")
M.extend(['','## Çalışma zamanı kayıtları','',f"- Ana arena anahtarları ({len(d['stages'])}): "+', '.join(d['stages'])+'.',f"- Minyon efekt kayıtları: {len(d['cue'])} hazırlık/durum ve {len(d['minionEffects'])} çizici anahtarı. Boş bırakılan eski efektler JSON içinde noop olarak işaretli. Bunlar kart sayısı değildir.", "- Çizici aileleri: "+', '.join(d['spellRuntime'])+'.','- whole-fx-registry.json gerçek çalıştırılan kaynaktan; inventory.cjs ağsız yerel Chromium denetiminden.'])
Path('FX_ENVANTER.md').write_text('\n'.join(M)+'\n')
print(len(d['cards']),sum(len(h['spells']) for h in d['heroes']),len(d['stages']))
