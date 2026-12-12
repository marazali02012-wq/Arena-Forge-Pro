# Dot RC1.2 (3.60.324) izole tarifleri → RC1.3 birleşik derleme

Kaynak: Dot'un özel Drive paketleri `Arena-Forge-Pro-RC12-9-izole-yama-ve-QA.zip` (SHA-256 `151f13ed…94d5`) ve
`Arena-RC12-M24-M54-kontrollu-gorsel-test.zip` (`a7463359…5fb9`, Dot'un M24 kaydıyla aynı). Paketlerde HTML/atlas/AAB yok; buraya yalnız
üreteç betikleri kopyalandı (`generators/`). `extract.py` her üretecin değişiklik listesini 3.60.324 son HTML'sine (`40c5bc00…`) uygular ve
Dot'un kaydettiği aday SHA-256'sını **birebir** verdiğini doğrular: M22, M24, M31, M33, M36, M44, M47, M52, M54, M59 (10/10).
Sonuç `dot-rc12-edits.json` (hex; çapa sayısı dahil) `yayin/rc1/dot_rc13.py` tarafından derleme zincirinde uygulanır.

M28 ve M32 için Dot'un 324 sürümü doğrulandı ama kodu pakette yok; eski 79f029f tarifleri farklı çıktı verdiği için RC1.3'e alınmadı.
