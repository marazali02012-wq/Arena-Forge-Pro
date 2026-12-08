# B07 · RSS düşüşü raster baytlarıyla aynı şey değil

- Exact V317, 800×360, üç Yankı oturumu sonrası ayrıntılı disiplinli iki Chromium dökümü. Önce ve sonra kayıtları zaman sırası ve CDP kimliğiyle eşleştirildi; iki döküm dışında önceki örnekler dahil edilmedi.
- Yapay bellek baskısından sonra işleyici RSS 628,25→486,73 MiB (−141,52). Ancak cc/image_memory 130,633→130,633 MiB aynı; cc/tile_memory yalnız 0,75 MiB azaldı, partition_alloc yaklaşık 5,355 MiB azaldı. Alt satırlar üst kayıtlarla toplanmaz.
- Sonuç: önceki raster büyümesi ayrı bir bulgu; bu 141,52 MiB'yi raster görsellerin silinmesi açıklamıyor. RSS fiziksel sayfaları ile Chromium tahsis boyutları ayrı. Sonraki kontrollü test aynı basınç adımında Linux işleyici PSS_Anon/PSS_Shmem ve global dinleyicileri ayırır. Bu, oyun içi düzeltme ya da Android testi değildir.
- Ham iz (~514 MiB) depoya eklenmedi; özet, kaynak ve analiz yeniden üretilebilir. Oyun görselleri ve kodu değişmedi.
