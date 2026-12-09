# C04 · Güncel V317 için yerel Android 11 açılış provası

Android test APK SHA256 ca09805400627e57672a745e2fc94dbc3c65ab4cd063cba88f349bd9e9ae9fd6. Yazılım emülatörü, doğrulanan APK'ya bağlı; eski bir paket kullanmıyor. Android Emulator, platform-tools ve Android 11 x86_64 AOSP imajı resmî Android indirme arşivinden alındı, arşiv özetleri SDK listesiyle eşleşti. KVM mevcut değil; TCG ve SwiftShader yalnız işlevsel kontrol içindir, FPS cihaz kanıtı değildir.

İlk denemeler: ADB yazılabilir ev dizini; 3,23 GB sanal disk için seyrek dosya; emülatörün varsayılan 6 GB disk ayarı yerine ayrı 1 GiB test disk imajı. Modern ext4 varsayılanı ilk Android 11 çalıştırmasında FEATURE_C12 ve init_user0_failed ile toparlanma döngüsüne girdi; bu uygulama hatası değil, Android henüz başlamamıştı. Yeni yerel ext4 test diski Android 11'in e2fsck'ıyla uyumlu özelliklerle hazırlandı. Kernel günlüğünde /data açıldı, init_user0 başarılı oldu, zygote ve adbd başladı. ADB emülatörü ilk kez “device” olarak tanıdı.

Bu kontrol noktasında sys.boot_completed, APK kurulumu, oyun açılışı ve eğitim henüz doğrulanmadı. smoke-resumable.sh APK SHA'yı kurulumdan önce doğrular, boot tamamlanınca sadece izole emülatörde kurar, görünür erişilebilirlik etiketlerinden misafir/Atla/Savaşa Başla'yı tıklar. Eğitim ekranı ve AndroidRuntime kaydı ayrı kanıttır. Fiziksel cihaz, canlı, AAB ve Play açık; dış yükleme yok.

İzole yerel hazırlık: emulator build 16970787 SHA1 5f7314368fc6c05c937f6991bb4106214dc389e7; platform-tools 37.0.4 SHA1 ea47cb02c83c6194957d618fe62c3d68bccd7f38; AOSP API30 x86_64 r11 SHA1 5e4de3946d46f88856c35efcc4d797b381456347. Özel disk hazırlığı için yerel e2fsprogs 1.47.2 ve bağımlılıkları kullanıldı. Araç arşivleri ve disk görüntüleri bu kaynak kaydına eklenmez.
