# V315 Android çizim tanısı

Altı eşli maçta en uzun rAF aralığı, Android WebViewFunctor::drawGl aralığına rastladı. Önceki koşucu logu Google SwiftShader OpenGL ES yazılım çeviricisini doğruluyor; bu, Realme cihaz GPU'su değil. Aynı exact V315 HTML ve aynı düşük grafik ayarıyla iki yazılım grafik arka ucu (swiftshader_indirect ve swangle) kıyaslanır; iki koşucuda sıra ters. Koşucu CPU türü, Android imajı, gerçek GLES kimliği ve sistem izi kaydedilir. Farklı arka uç başlatılmazsa karşılaştırma RED. İkisi de CPU tabanlıdır: gerçek Android performans, görünüm veya yayın onayı çıkmaz. Oyun, AAB, sunucu ve Play değişmez.

Kaynak: https://developer.android.com/studio/run/emulator-acceleration
