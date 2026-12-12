# Faz 28 Sefer + Yankı · Android paket hazırlık kapısı

**Kaynak denetimi geçti; Android paketi oluşturulmadı.** Aday: [614c344](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/614c344bb0937d5ad77a66c4d878a809a9b5d7c6), özel exact tarayıcı HTML SHA-256 dc9d0b224eb436cb062794b463ead9ab18cde58fd3bb3b8871e84929d0422d2b. Ortak Faz 28 ucu denetim başlangıcında 0a96060. İki commitin push Actions sorgusu 0 kayıt verdi; yeni CI çalıştırılmadı.

## Gerçek risk

- Git wrapper version.properties=309. app/build.gradle bu dosyadan native versionCode ve 3.60.<code> oluşturur. AGP 8.13.2, release package com.arenaforgepro.game, minSdk 24, compile/target SDK 36; debug suffix .v<code>test. Git içindeki eski HTML yolu exact birleşik HTML değildir. Private Phase 28 exact HTML'nin iki görünen metadata etiketi hâlâ 316; Faz 28 geliştirme etiketi sürüm kodu değildir.
- Eski android-build.yml yalnız repair/v309 içindir, gerekirse eski 309 kaynak ve versiyonunu kurar. Eski v317-upgrade-supported-webview.yml eski artifact üzerinden kendi 317 HTML ve sürümünü kurar ve runner'da Fragment satırı ekler. İkisi de Faz 28 için kullanılmaz.
- AndroidX Fragment doğrudan tanımlı değil. [C04 zinciri](../c04-fragment/RAPOR.md) ve eski release Gradle grafiği: app-update:2.1.0 → play-services-basement:18.1.0 → androidx.fragment:fragment:1.0.0. İkinci yol app-update → play-services-tasks 18.0.2 → basement. Ayrı raporda açık fragment:1.2.1 eklenince 1.0.0 → 1.2.1 seçildi, app-update aynı kaldı. Bu [runner/ayrı kopya düzeltmesi](../android-release-runtime/RAPOR.md) Faz 28 wrapper'a geçmemiş. Eski Play uyarısı gerçek; güncel birleşik cihaz sorununun nedeni olduğu kanıtlanmadı. Bağımlılık yükseltilmedi, Play Update çıkarılmadı.
- [Önceki C04 AAB gate](../c04-aab-gate/RAPOR.md) mevcut arşiv payload SHA'sını kontrol eder. Yeni kaynak kapısı bunu tekrar etmez: **Gradle öncesinde** native sürüm + yalnız iki HTML metadata değişikliği + exact oyun kodu denetlenir.

## Gelecekte yalnız ayrı izinle

1. Özel staging checkout kullan. Gerçek paket için önce ilgili dağıtım kanallarında kullanılan en yüksek native versionCode doğrulanmalı, sonra hedef kod ayrı onaylanmalı. Bu çalışmadaki V316 dosyası güncel Play seviyesini vermez. Burada yayın sürümü seçilmez.
2. Private staging içinde exact birleşik HTML ve onaylı native sürümü eşleştir. İzinli değişiklikler yalnız afp-build, HTML başlığı ve wrapper version.properties; script dosyaları değiştirmez. Özel staged checkout ile Gradle öncesi çalıştır:

       python gate.py /private/staged-checkout --approved-version-code KOD --verified-native-floor TABAN

   Workflow'a otomatik bağlanmadı. Eski 309 native değerini, yalnız eski V316 etiketli exact HTML'yi, değiştirilmiş oyun baytını, yanlış wrapper'ı veya geçersiz sürüm tabanını reddeder. Başarı çıktısındaki staged_html_sha256 paket içeriğinin yeni pinidir; normalize oyun SHA ayrı kalır.
3. Bağımlılık izni gelirse releaseRuntimeClasspath üzerinde dependencyInsight ile gerçek Fragment çözümünü al; Gradle 'successful' yazsa bile FAILED/Could not resolve varsa RED. Bağımlılık değişirse wrapper hash'i yeniden denetlenmeli. Derleme ayrı izin gerektirir. Son APK/AAB içindeki HTML hash'i, manifest paket/sürüm/SDK bilgileri, imza ve gerçek cihaz kurulum/yükseltme ayrıca doğrulanmalıdır.

## Kaynak test ve geri dönüş

- python -m unittest -v test_gate, 6/6. verify-stream.py exact private tabanı mevcut compose.py üzerinden sanal parçalarla akıttı: dokunulmamış exact V316 etiketleri hedef için RED; yalnız iki metadata etiketine yapılan hipotetik 777 değişimi eski oyun hash'ine exact döndü; başka tek bayt RED. **777 sürüm önerisi değil test örneğidir.** Hiçbir kaynak HTML, native versiyon dosyası, APK/AAB, yeni CI çıktısı ya da dağıtım üretimi yapılmadı.
- Geri dönüş bu QA-only commit'i revert etmektir. Ortak oyun, özel arşivler, build.gradle, version.properties, Play ve canlı servis değişmedi.
