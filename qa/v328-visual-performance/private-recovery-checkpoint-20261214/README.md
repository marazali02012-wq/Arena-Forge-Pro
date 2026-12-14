# V328 private recovery checkpoint — 2026-12-14

Read-only recovery from retained exact R4 and published recipes. Active starting HEAD 07fa958bd3972e09572c13a3e1015f907de38e7b; central 4ad18955f4b051cdaddccef1ba9e7e2b424994c7. AGENTS blobs 8f4990f1 / 366d9a85, guide 8166079d and specification 517d1e18 checked. Git CLI DNS unavailable; connector used.

Actual local immutable private HTML files, not new gameplay changes:
- R4 c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743, 121575617 bytes.
- M47 5ad4878d, M57 12dd8a37, pair 50c4be4f, six 3f113fd7, owners 06f223c8, M41/M56 a9e6c065; all full SHA-256 pins matched.
- Pre-M36 57e0200182ce7dd74a07cb044e44d7147f7576d50e272650a07ae519ece7a15a, then standalone M36 326912c0 and master f9304ffd, four separate 0758 group digests and combined 97280b127ebb27eabb739bfafb1871ad4bafdd4a63594a372793f6e1a08d5ae8 (121580952 bytes) matched.
- M41 375607be and M49 54ba781a9f15525d13366a3974449355369cfa19a7d33c75525ac1ce0d1410e8 (121581009 bytes) recovered, disk readback, unique-anchor exact rollback and changed script Node syntax PASS.
- aec19030, e884b3d7, d2ab9810, ed181d48, c36edf5c, 9ece5509, a865dcc7 and **af55c35500020bde51a38e9bae5d718d4b695f978a066132bdf9e56d6eabf8d8**, 121583804 bytes. All eight full pins, unique anchors, exact reverse and disk readback passed. R4 versus final Dot: 116 scripts, 3 changed (29/32/33), all 3 node --check PASS, 113 unchanged.

Local recovery directory retained in this working session; no private source or art attached to Git. This is the historical Dot parent, not current shared 4f4d1a7d. Next recover GPT 11-minion parent 2e15a541 and common e7621be7, then replay pinned later compositions to 4f4d1a7d. Do not overwrite any exact prior source or count recovery as new minion work. Current recorded candidate coverage 53/59; M01/M06/M08/M10/M11/M40 open. No new game change, independent agents, native match, online session, physical C55, APK/AAB, Drive upload, main, Play or live deployment.