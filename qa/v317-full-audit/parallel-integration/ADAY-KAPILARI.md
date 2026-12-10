# Paralel adaylar ve birleştirme sırası

Recovery başı: `b0144415adf69278b848d01d0df298be2d93bc3d` (G12 takip ve QA kaydı, üretim HTML'i değişmedi). Hangi testin hangi exact kaynak üzerinde yapıldığı ayrı tutulur; açık hata başka dalda alınan sonuçla kapatılmaz.

| Ajan | Doğrulanmış ayrı kayıt | Karar |
|---|---|---|
| Savaş G01/G02 | `b47be46694ae2df8d7bca3cbfe2bc446d2e3fcff` | G01 örtüşmesi exact V320'de yeniden üretildi. Tam aday kanıtı ve birleşik test bekleniyor. G02 açık. |
| 59 / FBX | `eaf2f885f5ab0f3faccff3fa2ce1aa8471d283bd` | M08 mevcut özel toparlanma karesi, M07 ayrı exact zinciri üzerinde. Git JSON'unda 6 grubun her birinde 12 vaka; 9.792 adım. Dev/FX örtüşmesi ve görünür fayda yetersizliği nedeniyle oyun birleştirmesi yok. Özel Drive [QA yedeği](https://drive.google.com/file/d/13PldThTjEt2ZIws5aXSxP-kPIt6uMLKL/view), 59.129 bayt, SHA256 `61e50a699e0b96ed2c81562b2eaaa91b4e1fb2249cb02487ba5061e3ad256f9a`, sahibi dışında erişim yok. |
| Gerçek görsel maç | `dcf5ce795706ebf93d4d104b66216d3ee3f88e9a` | V319/V320 740 ve V320 800 gözlemi; doğal maç kayıtları farklı botlarla, eşli regresyon değil. G09 kalabalığı 800'de de gözlendi. QA kanıtı; çalışma ağacına oyun yaması yok. |
| Sistem | `828a46d7e1ac61cfead9f283016e8f653629076b` | Exact V320 özel kaynakta iki Chromium istemcisiyle Dark kısa el çekimi RED→GREEN; ayrı `205362b2…`. Tam maç sonucu, kalıcı ödül/kayıt, fiziksel ve gerçek çevrimiçi kabul açık. |
| Performans G15 | `ada6d13ae5f557033d01b6966cc3d1224c2ce2f5` | Çıkartılmış gerçek zamanlayıcı kodu, sahte raster/saat. Ayrı `f95eecd4…`; gerçek renderer/host CPU, bellek ve telefon ölçümü yok, geçmiş test kaydı ile 30 FPS iddia edilmez. |
| G12 | `1f2c47ec47d27dfc95d10c3d81d26fee79af156e`, `adc7db5157316770a3ab725a632738d78097fde1` | Özel exact V320 `95a75541…` HUD yaması; gerçek tarayıcı kontrollü şahit ayrı kayda işlenecek. |

İş sırası: G01/G12 aynı exact V320 tabanına sahip, ancak iki ayrı RED/GREEN bağımsız görsel aday. Salt okunur ankraj denetimi birleşik bayt oluşturmayı mümkün gösteriyor; çalışma zamanı eşliği ve görsel kalite garantisi değil. G01/G12 bağımsız test kapıları tamamlandıktan sonra tek yeni birleşik hash, ters dönüş, iki yön/üç koridor, iki genişlik, normal/özel/darbe ve kalabalık HUD test edilir. M08 farklı zincir olduğu için burada otomatik birleşmez. Sistem/yayın kapısı ve performans kapısı birbirine karıştırılmaz. Bu aşamada hiçbir runtime değişikliği recovery dalına alınmadı.
