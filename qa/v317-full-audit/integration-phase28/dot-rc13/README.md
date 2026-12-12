# Dot RC1.3 (3.60.325) teslimleri → RC1.3 güncel derleme

Kaynak: Dot'un özel Drive paketleri `Arena-M28-M32-RC13-Nihai-Claude-Devir.zip` ve `Arena-M38-M39-M40-325F-Birlesik-Kaynak.zip`
(HTML/atlas yok; yalnız tarif betikleri `generators/`). Dot'un kendi araçları 325 son HTML'sinde (`f1fa8c40…`) Dot'un kaydettiği
adayları birebir verdi: M28+M32 `1de35c88…`, M38+M39+M40 `d513e802…`. `hunks.py` bu adaylardan benzersiz, tersinir değişiklik
listesi çıkarır (`dot-rc13-edits.json`, SHA-256 `61518d243acac038154df0fb50b6f0ecf25529d989e9dfd8a58107cfec21c087`); `yayin/rc1/dot_rc13.py` derlemede uygular.
