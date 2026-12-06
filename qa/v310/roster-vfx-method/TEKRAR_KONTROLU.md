# Önceki FBX kullanımı: benzersiz hareket seçimi
M01–M22'nin GitHub kabul raporları tarandı. Kaynak paket aynı olabilir; özel hareketin sadece rengi değişemez. Belge tekrarı kaynak klip tekrarından ayrılır; bu tablo yalnız doğrulanmış örnekler, tüm kliplerin sayımı değildir.
| Gerçek kaynak klip | Önceki kabul kayıtları | Yeni karar |
| --- | --- | --- |
| Shield_OneShot | M02, M17 | M22 için tekrarlanmadı; Sword_Block seçildi. |
| Shield_Dash | M02, M15 | Yeni kalkan hücumu için aynı klibi varsayılan yapma. |
| Melee_2H_Attack_Chop | M09 özel, M15 normal | Eski kanıtı silme; yeni ağır saldırılarda başka klibi önce dene. |
| Melee_2H_Attack_Spin | M13 özel, M20 özel | Aynı kaynak alt kesiti; görsel farklı olması yeni FBX anlamına gelmez. |
| Melee_Block / Melee_Block_Attack | M14 hazırlık/karşı | M23 ilk adaylarından çıkarıldı. M23 Dodge_Forward + Melee_Block_Hit + UAL1 Sword_Attack. |
| Melee_1H_Attack_Slice_Diagonal | M09 normal, M19 normal | Önceki ilişkiyi kaydet ve bir sonraki kartta rol için başka klip dene. |
İş kuralı: her FBX seçimini bir önceki adayla değil, tüm önceki kabul raporlarıyla çapraz kontrol et. Normal saldırı / yetenek / darbe tepkisinin ayrı bağını kaydet. Eski tekrarları sonraki turda ancak kendi gerçek video hatası ve regresyon testiyle değiştir.

- M25 Ocak Dövücüsü: normal `Melee_Unarmed_Punch`, özel `Melee_Unarmed_Smash` (Rig_Large); M24’te bu ikinci klip aday olarak incelenmiş, kullanılmamıştı. Aynı FBX dosyası ayrı hareket taşır. Taş Devi için sırf büyük gövde olduğu için aynı ikiliyi yeniden seçme.

- M26 Yeti.fbx: `Punch` normal, `Weapon` ve `Jump_Land` özel; kaynak kütüphane değişti. Yeti modeli/kökü veya alet aktarılmadı. M27’de bu kombinasyonu varsayılan yapma.

- M27 Kristal Golem: UAL2 kaynak paketi eskiden kullanılmıştı, burada `Idle_Shield_Loop` ve `Idle_Shield_Break` ayrı gerçek kliplerdir; M23’te Loop adaydı ama bağlanmadı. M25 ve M26 klipleri tekrar edilmedi. Normal yumruk aynen kalır.

- M28: `Rig_Medium_CombatRanged.fbx` → `Ranged_Magic_Summon` f73–130; M25 yakın dövüşü ve M26–27 klipleri tekrar edilmedi. Normal yumruk yerinde. M29 için ayrı kök hareketi aranır.

- M29: `Wolf.fbx` → `Attack` ve `Idle_2_HeadLow`. Dört ayaklı özgün model için insansı alet FBX’i reddedildi. FBX ötelemesi aktarılmadı. M28 çağırma ve lav tekrar olmadı.

- M30: `Rig_Medium_CombatRanged.fbx` → `Ranged_Magic_Shoot` f1–29 (özel). M28 aynı FBX dosyasının `Ranged_Magic_Summon` klibini kullanıyor; bu aynı hareket değildir. Normal yumruk korunur.
- M31: `Rig_Medium_CombatRanged.fbx` → `Ranged_Magic_Raise` f1–64. M28 `Ranged_Magic_Summon` (f73–130) ve M30 `Ranged_Magic_Shoot` (f1–29) aynı dosyanın farklı klipleridir. Normal yumruk korunur.
- M32: `Rig_Medium_CombatRanged.fbx` → `Ranged_Bow_Draw` ve `Ranged_Bow_Release` f1–41. M03 `Shoot(2h)Bow`, M28/30/31 büyü klipleri ayrı. Normal ok korunur.
- M33: `Rig_Medium_CombatRanged.fbx` → `Ranged_2H_Shoot` f1–33. M32 aynı dosyanın Bow Draw/Release klipleri; M03 başka yay klibi. Normal animasyon korunur.
- M34: `Rig_Medium_CombatRanged.fbx` → `Ranged_1H_Shoot` f1–33. M33 aynı dosyada `Ranged_2H_Shoot`, M32 ayrı Bow Draw/Release. Normal animasyon korunur.
- M35: `Rig_Medium_CombatRanged.fbx` → `Ranged_2H_Aiming` ve `Ranged_2H_Reload` f1–49. M33 2H Shoot ve M34 1H Shoot aynı dosyanın farklı klipleri. Normal animasyon korunur.
- M36: `Rig_Medium_CombatRanged.fbx` → `Ranged_2H_Shooting` f1–33 (sürekli klip). M33 `Ranged_2H_Shoot` tek klip, M35 Aiming/Reload ayrı. Normal animasyon korunur.
- M37: `Rig_Large_General.fbx` → `Hit_A` f1–22 üst atlas bandında geri tepme; 3D model veya kol iskeleti aktarılmadı. M35/M36 menzilli klipleri tekrar edilmedi. Tekerlek ve ayak bandı aynen durur.
- M38: `Rig_Medium_General.fbx` → `Throw` f1–42; mevcut 2D atlasın üst bandında. M21 Quaternius `OverhandThrow` ve M37 `Hit_A` farklı. Normal ve tek özel mızrak korunur.
- M39: `Rig_Medium_CombatRanged.fbx` → `Ranged_Magic_Spellcasting` f1–21 (kısa). M31 Raise, M30 Shoot ve M28 Summon kullanılmadı. Normal saldırı yerinde.
- M40: `Rig_Medium_CombatRanged.fbx` → `Ranged_Magic_Spellcasting_Long` f1–77. M39 kısa Spellcasting, M31 Raise ve M28 Summon ayrı. Normal saldırı korunur.

- M41: Quaternius `UAL1_Standard.fbx` → `Spell_Simple_Enter` f1–17, `Spell_Simple_Shoot` f1–16 ve `Spell_Simple_Exit` f1–14. Üç gerçek klipten bilekler, eski 2D gövde ve asa korunarak eşlendi. KayKit M39 kısa ve M40 uzun klipleri kullanılmadı; normal saldırı korunur.

- M42: `Rig_Medium_Special.fbx → EXPERIMENTAL_Medium_Transform` f1–31. Gölge küresinde bilek eğrileri, mevcut 2D görüntü/asa; M39 kısa ve M40 uzun büyü klipleri ve M41 UAL1 hareketleri ayrı.

- M43: `Rig_Medium_Simulation.fbx → Cheering` f1–51. Asayı ve serbest kolu kaldırma, orijinal 2D üst gövde; M41 Üç UAL1 Spell ve M42 Transform kullanılmadı.

- M44: `Rig_Medium_Special.fbx → Skeletons_Awaken_Standing` f1–31. Çekim ve orijinal 2D Nekromancı bilekleri; M42 Transform ve M43 Cheering ayrı klipler. Ölüm/mezar ve normal atış değişmedi.

- M45: `Rig_Medium_Special.fbx → Skeletons_Taunt` f1–32. El açma ve toplama, özgün 2D Ruh Çağırıcı. M44 Awaken Standing ile aynı paket ama farklı klip; M42 Transform da ayrı. Doğuş görseli yalnız gerçek asker sayısı kadar.

- M46: `Rig_Medium_General.fbx → Use_Item` f1–49. M38 aynı paketin Throw klibiydi. M45 Taunt başka dosyada. Özgün 2D bilekler, tek şişe ve yalnız gerçek zehir kaydı.
- M47: `UAL2.fbx → Farm_PlantSeed` f1–84 (Quaternius CC0), iki 2D bileğe özgü tohum bırakma. M43 Cheering ve M46 Use_Item tekrarı değil. Yalnız gerçek şifa ve yavaşlatmada iki farklı renkli katlanmış 3D yaprak.
- M48: `UAL2.fbx → Sword_Regular_C` f1–61 (Quaternius CC0), özgün 2D bilek. M17 Sword_Regular_Combo ve M08 FBX tekrarı değil. Gölge izi, gerçek kesik ve gerçek can çalma ayrı.
- M49: KayKit `Rig_Medium_CombatRanged.fbx → Ranged_Magic_Spellcasting_Long` f1–77, FBX hazırlık kristalinin el izini sürer; orijinal 2D atlas gövdesi değişmez. M41 UAL Spell_Simple ve M48 Sword_Regular_C tekrarı değil.
- M50: KayKit `Rig_Medium_CombatRanged.fbx → Ranged_2H_Aiming` f1–49; ayrı klipten örneklenen iki el ayaz dalgasına uyarlanır (zurna çalma klibi veya yeni 3D gövde değildir). Gerçek tempo ve gerçek yavaşlama ayrı.
- M51: KayKit `Rig_Medium_CombatRanged.fbx → Ranged_Magic_Raise` f1–64; gerçek sağ el fener ışığını yükseltir, 2D gövde ve eski güçlü atlas korunur. M49 Spellcasting_Long/M50 2H_Aiming ile farklı. Büyük ve küçük gerçek şifa ayrı.
- M52: KayKit `Rig_Medium_Tools.fbx → Lockpick` f1–91 atölye çekirdeğinde, eski 2D gövde; onarım bronzu ve emici yeşil destek ayrı. Önceki sihir klipleri tekrarı değil.
- M53: KayKit `Rig_Medium_Tools.fbx → Fishing_Cast` f1–59, buz ipinin atış izi; M52 Lockpick ve M49 yıldırım tekrarı değil. 2D gövde ve eski güçlü kök atlası aynı.
- M54: KayKit `Rig_Medium_Tools.fbx → Fishing_Tug` f1–58, mor örgünün el tarafı. M53 Fishing_Cast buz ipinden ayrı gerçek FBX; yalnız canlı çekişte bağ.

- M55: KayKit `Rig_Medium_General.fbx → Interact` f1–40, saatin eldeki çekirdeğinin yönü ve yeri. M38 Throw ve M46 Use_Item aynı paketin başka klipleri. Orijinal 2D gövde değiştirilmedi.

- M56: KayKit `Rig_Medium_Tools.fbx → Working_B` f8–22, davul tokmağına tek vuruş eğrisi; M54 Fishing_Tug ve M55 Interact tekrar edilmedi. 2D mantar çizimi ve güçlü mor sporu aynı.

- M57: KayKit `Rig_Medium_CombatRanged.fbx → Ranged_1H_Reload` f1–29, sağ bilekten pervanenin açılışı; önceki 2H Reload, 1H Shoot, Working_B ve Interact klipleri ayrı. Yalnız onaylı saptırmanın sedef kırıntıları.

- M58: Quaternius `UAL2.fbx → Melee_Hook` f1–15, gerçek çekiş sırasında çenenin eğimi/açıklığı. M48 Sword_Regular_C, M54 Fishing_Tug ve M57 1H Reload ayrı. Özgün 2D beden ve ısırık atlası aynı.

- M59: KayKit `Rig_Medium_CombatMelee.fbx → Melee_2H_Attack_Stab` f3–35, zincirin el tarafındaki çift kollu savurma eğrisi; M54 Fishing_Tug, M58 Melee_Hook ve M57 Ranged_1H_Reload tekrar değil. Eski kanca başı/atlas ve özgün 2D gövde aynı.
