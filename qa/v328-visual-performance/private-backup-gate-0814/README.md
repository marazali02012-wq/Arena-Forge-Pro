# V328 private backup packaging gate
Exact private source remains 54ba781a9f15525d13366a3974449355369cfa19a7d33c75525ac1ce0d1410e8. Official R4 and prior private revisions are unchanged. No archive, asset, Drive link, APK or owner metadata in this repository.

A conventional single-entry ZIP was built privately then byte-split in order (01/02/03, each strictly under 30,000,000 bytes). Concatenation, whole-archive SHA-256, standard ZIP CRC and decompressed single HTML SHA-256 all passed. These are byte parts, not individually extractable ZIPs, and **Android reassembly/opening has not been tested**. The first partial upload was denied by Google Drive quota. Verified only a small manifest is present in the private owner-only folder; **0/3 binary parts uploaded**. A previous spanned-ZIP attempt was rejected by the local archive verifier and not uploaded. Do not bypass the verifier.

Further checks of the same exact private HTML:
- 1,040 embedded asset/font payloads, 29 inline SVGs and ordered resource references match R4. The two most recent revisions undo to exact retained source digests.
- A08–A12: five PNGs fully decoded, 100 alpha/crop bounds match, 568 controlled draw/preload calls. A09 cord placement is a visual review flag only. Real Canvas raster and Android RAM/FPS open.
- M41/M49: 24 controlled valid load-readiness cases, existing effect IDs and current handshake bytes unchanged; no live network acceptance.
- Android wrapper: last locally verified separate signed QA APK is 3.60.327, **not V328**. Do not build from default version property or ask to uninstall current app if preparing a future V328 QA package.
- Normal Arena entry can attempt a guest connection even with the offline flag. For future legitimate isolated BOT acceptance use separate test storage/origin, no login or production services. No network or browser reached in this source check; known browser restriction must not be bypassed.
- Two conditional mobile input issues were identified in source fixtures (slightly off-canvas spell drop and scaled fallback lane-tap mapping). Genuine device reachability not shown. Keep proposed guard separate pending exact native/new controlled evidence; no game/runtime change in this commit.

No phone files sent; no Play/live deployment, sign-in, billing or owner ACL changes.
