# P0 dokuz yama · exact kaynak ve ilk oyun kanıtı

Başlangıç: Git `6337026eb12f6d9a9464bce14c4f6d1e4b1bbc28` ve kanonik özel Faz 28 HTML. Bu bağımsız dal önceki küçük UI birleşimiyle karıştırılmadı. Önce exact sekiz-yama SHA `a0ebe7da927b7ad358116b6f4578a3f4b0cf4da50bdd8539b38d85d53eca352d`, sonra HEAD hesap oturumu sunum yaması; son 87.515.930 bayt / `79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73`. Uzak Git blob kimlikleri, her ara giriş ve bayt birebir ters çevrim `manifest.json` ile doğrulanır. M01 V3 deneme HTML'i dahil değil. Kaynak/oyun HTML'i bu dalda yayımlanmaz.

- **Sefer:** 740 ve 800 yerel Chromium, gerçek maç girişi/hamle/sonuç, tek kartla aktif mağlubiyet, aynı aşamaya Tekrar Dene ve doğal zafer. Görünen +282 kredi / +100 TP / +120 Sezon XP kayıtla eş. Sıfır sayfa hatası ve iki açılışta tek ödül. 740'da kayıp/zafer arasında sandık kimlikleri de kaydedildi; 800 testinde o ölçüm yok.
- **Yankı, kısmi:** 800'de gerçek ilk dalga temizlendi, normal düğmeyle 2/4'e geçildi. 740/800 örneklemede örtü dört köşeyi tuttu; başlangıç ve devamda portal canı aynı. Tam dört dalga/sonuç veya yeni ödül onayı değil.
- Diğer modlar ve gerçek 2v2 ayrı. **Dokuz mod onayı değil.** Fiziksel Android, canlı, ana dal, ortak oyun işaretçisi ve Play değişmedi.

Kaynak: `python compose.py KANONIK_FAZ28.html` salt okunur; `--output ADAY.html` ayrı, yeni exact dosya üretir. Yerel tarayıcı için `PYTHONPATH=.` ve `CHROME`/ `CHROMIUM` mevcut kullanıcı testi yürütücüsüne işaret etmelidir. HTML veya varlık dosyası Git'e eklenmedi. Kanıt paketi kaynak, küçük JSON, PNG ve logları içerir.
