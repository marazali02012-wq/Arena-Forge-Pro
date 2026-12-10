# Arena Forge Pro — Kalıcı uzak görsel denetim yolu

10.12.2026. GitHub Actions uzak tarayıcı ve PNG aktarımı DOĞRULANDI. Güncel oyun savaşı HENÜZ ÇALIŞTIRILMADI.

## Her yeni oturumda kullanılacak yöntem
- Önce AGENTS, yetkili şartname, R1.2 rehberi, güncel HEAD ve kaynak SHA kontrolü. Yerel yönetici kısıtlaması kaldırılmaya veya atlatılmaya çalışılmaz; yetkili ayrı çalışma ortamı kullanılır.
- [Tarayıcı ön kontrol workflow'u](../../.github/workflows/arena-visual-browser-preflight.yml), exact commit cda3da7ebced8b5c25392157623d166dccbb61a4. Yalnız recovery/v317-full-audit dalında ve workflow dosyası değişikliğinde push tetikleme; dispatch tanımlı fakat bağlayıcıda doğrudan dispatch aracı yok. Normal commitlerde gereksiz CI tetiklenmez. İlk sorgu boşsa aynı commit'in push run kaydı tekrar sorgulanır.
- [Run 48619720967](https://github.com/marazali02012-wq/Arena-Forge-Pro/actions/runs/48619720967), job 149414357061 completed/success; gerçek uzak Chromium 159.0.8154.6, Playwright, Node22. Artifact 16437764956, ZIP 5401 bayt SHA256 8fd1a8fa337c800c510283ddb6a605caecc96a48aecc9d55241325dafee403d0, GitHub digest eş, CRC temiz. PNG 800x360, piksel(10,10) RGBA 25,79,119,255. Görüntü açıldı ve gözle incelendi. result.json açıkça sentetik ön kontrol olarak işaretli; oyun savaşı değildir.
- [Kalıcı özel Drive kanıt ve kullanım kaydı](https://drive.google.com/file/d/11ZaDTGAK_HrC8qlbdafhchmsP7r8NHPA/view), 13502 bayt SHA256 624747a5f6b1bd8e433fbe1cdb6b42f1cd27911eac78995158ed9196a10a8dc6. Yükleme başarılı, uzak hash yeniden ölçülmedi. GitHub artifact 3 gün saklanır; Drive kanıtı korunur.

## Gerçek savaş için açık adım
- Faz28 HTML SHA256 c6d1b0db05a27bb5708ed4a031a57b2329aa3764f269d197eafea76148106e2c, birleşik G05–G08 aday d413d237e402b7567c3390716b25d78325555582e3688f238a2665d23ffa4447. İki yerel dosya hash'i tekrar doğrulandı. Oyun girdileri sahibine özel; bu depo public. Tam HTML, özel çizimler, erişim tokenları ve özel savaş görüntüleri public CI'a aktarılmayacak. Yetkili özel Work/Dot veya kullanıcı onaylı özel CI ortamında dosya girişi gerekir; bu adım henüz kurulmadı.
- İlk gerçek savaş M01/G01/G02: iki takım, üç koridor, 740/800x360, 40ms tick, aynı seed ve başlangıç; kaynak SHA, HP, konum, isabet, ölüm, PNG dizisi/video; önce/sonra mekanik ve görsel kıyas. Eski V310 test/v310-sword-battle.cjs commit 4ab6ea5a2780b8ccc9a3e25ebb2283393419bebc yalnız referans; Faz28 uyumunu doğrula. Kullanıcının reddettiği efektler ve genel temas kararı korunur.
- Çıktı arşivi indirilip gerçekten açılmadan görsel onay yok. Tam maç, gerçek cihaz, WebGL ve yayın kabulü ayrı. Ana dal, canlı, Play, özel varlıklar ve ortak HTML değişmedi. Uzun ana liste ve R1.2 bu oturumda tamamen yeniden okunmadı; güncel blob karşılaştırıldı.
