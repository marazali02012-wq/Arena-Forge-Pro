# V310 05D · Etkinlik ödülü, kayıt ve tek ödeme

- Taban `0bca220b36346506ce385228a52f293c929fa15a`, kaynak SHA256 `6a332cbc917ef35b994dc7736591d7fbf1ed7305389d9dbba372b30cdf6746ca`; aday `a7b255b92b5cbe92b54bb7213f8061074b0a5d784581ba4a834dc1ad1e26efbf`.
- **Kök neden:** Etkinlik görevindeki gerçek AL düğmesi, profil kaydı reddedilse de +5 mühür ekliyor ve ALINDI gösteriyordu. Önce/sonra ekranında aynı izole kayıt hatasıyla eski sürüm yanlış başarı gösterdi; aday 0 mühür bıraktı, tekrar deneme uyarısı verdi ve AL düğmesini açık tuttu. Yalnız bu ödül işleminin başarısız kaydı geri alındı.
- **Regresyon:** 800×360 ve 740×360 gerçek yerel Chromium. Tamamlanmamış hedefe ödeme yok; başarılı tekrar denemesi +5, diğer görev +10, yinelenen alım 0. Hatalı mağaza kaydı 0 harcama; başarılı satın alma 10 mühür karşılığı 150 kredi; kalan 5 mühür ikinci satın almaya yetmedi ve yeniden yüklemede saklandı.
- **Haftalık Sezon Etkinliği:** İlk hafta kontrollü profilinde erken bonus/gelecek hafta/rütbe engellendi; hatalı kayıt geri alındı. Üç hedef ve bonus yalnız bir kez ödedi: +150 kredi, +20 etkinlik mührü, doğru minyona +3 parça ve bir Basit Sandık. Sayfa hatası 0.
- Kanıt, gerçek ekran ve kayıt çıktısı; maç sayıları test profiline hazırlanmıştır. Canlı hizmet, Android cihaz ve ödüllü reklam bu testin kapsamında değildir.

- Görsel eki SHA256: `735988eefba64f6376ba8ebcd2f134e426f1c7edde006f868efc32a7942ac956`.
