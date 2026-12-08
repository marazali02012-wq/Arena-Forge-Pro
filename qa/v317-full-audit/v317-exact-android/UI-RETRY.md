# V317 misafir testi · Android erişilebilirlik örneklemesi

- [48116447464](https://github.com/marazali02012-wq/Arena-Forge-Pro/actions/runs/48116447464) derleme, emülatör başlatma, APK kurma ve Activity başlatma geçti. İlk UI dökümü Android test köprüsünde “null root node” verdi, XML oluşmadı ve test erken durdu. Misafir düğmesine henüz basılmadı; oyun çökmesi veya misafir arızası olarak sınıflandırılmadı.
- Düzeltme test kodunda: her örnekte yerel ve uzak eski XML silinir, alınamayan veya boş XML sınırlı sürede yeniden denenir. Giriş, misafir ve yeniden başlatma aynı güvenli okuyucuyu kullanır. Sonuç bulunmazsa test başarısız kalır; sahte başarı verilmez. Test paketi/Play dışında hiçbir ayar değişmedi.

