# Faz 24: ayrı adaylar, ortak sürüme alınmadı

| Kapsam | A10 ortak girdi | Bağımsız hazırlanan SHA256 | Boyut |
|---|---|---|---:|
| Eski Sky/Flag durumunun Sefer tekrarına sızması | `3e2aed20a61e7880b29fc126fbcddd3564f0d23cc95be18b99d441dfc7fb749c` | `9d635e082656b0492e4b5ce394fe8e695b53ae11c01520406441d3d647fee666` | 86452235 |
| Haftalık/başarım ödülü reddedilen kayıtta geri alma | aynı girdi | `9d5b1200de447cedd9725236e86288cfd8c67b8e3a1a3ee1415609240a430b54` | 86452331 |

- Her aday tam stok V320 + mevcut özel A01 deltası + faz 23 zinciri üzerinden ayrı yeniden kuruldu, sahibinin bağımsız adayıyla `cmp` eşit, kendi geri dönüşüyle 3e2 `cmp` eşit. Stok V320 `585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777`. Kullanılan mevcut ortak builder `6f07423b9a7acbe69252ba73f00938a00dfe9d19`.
- Replay üç aktif mod/son mod karşılaştırması; 3e2 girişinde ilgili aralıklar [59216556,59216606), [59249929,59249983), [59251461,59251563). Haftalık/başarım iki farklı ödül fonksiyonu; aralıklar [58336954,58337141), [58337395,58337585). Metin aralıkları ayrık; iki uygulama sırası yalnız bellekte aynı sonucu verdi, birleşik aday dosyası ya da ortak güncelleme yok.
- Her değişiklik ancak kendi gerçek oyun kapsamı geçince, güncel ortak sürüme sırayla alınabilir. Birinin kabulü diğerinin testinin veya canlı ortam/Android/Play kabulünün yerine geçmez. Yürütülen bu aşama kaynak ve geri dönüş doğrulaması, yeni tarayıcı testi değildir.
