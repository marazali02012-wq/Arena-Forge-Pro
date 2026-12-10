# A01–A16 teslim ön kontrolü (kurulum değil)

`python verify-preflight.py /path/to/A01-A16-RIG-SPEC.json`: ayrı ve güvenilir onay makbuzu olmayan paket, yanlış exact kaynak hash'i, yanlış manifest hash'i ve kapatılmış Python kontrolleri 4/4 reddedildi.

İleride **kullanıcı gerçekten onay verdikten sonra** entegrasyon sorumlusu tek karta ait id, kaynak HTML SHA256 ve yüklenen onaylı manifest SHA256 içeren güvenilir bir makbuzu kendi çalışma alanında sağlar; paketten gelen metin/makbuz onay değildir. `python preflight.py SPEC.json ART_PACK APPROVAL_RECEIPT.json` yalnız veriyi okur ve eşleştirir. Görsel kalite veya oyun kabulü vermez; herhangi bir karta kurulum yapmaz. Tam olumlu test sağlanmış gerçek onaylı sanat gelene kadar açık.

Güvenilen V320 kaynak/ölçü şartı: `4b389ec9c3fbaaa592c979ec8dbfcd64fd879e98` altındaki A01–A16 JSON. Sonraki test sahada altı hâl, 740/800, iki takım/üç koridor, kimlik/renk/el-ayak ve mekanik eşliği.
