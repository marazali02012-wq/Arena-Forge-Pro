# Eight-patch exact rebuild — independent candidate

Base HTML SHA-256 d47d0712bc03cea9b444bca08b0cf5f73362c9354a095b83a5c0df52d84bb39b.
Rebuilt all seven patch steps (eight fixes) from base, executing each existing builder and its available source tests. Final 87,515,549 bytes SHA-256 a0ebe7da927b7ad358116b6f4578a3f4b0cf4da50bdd8539b38d85d53eca352d; byte-identical to the previous private candidate.
- Social RPC 7/7, state ordering 5/5, session epoch 7/7 source fixture gates passed; Sky guide 7/7.
- Each existing builder's source identity, syntax and rollback gates passed. No new natural match or physical device test.
- Full private candidate split using existing parts.py; all three outer ZIP CRCs passed, reconstruction byte-identical; each below 30 MB. Drive metadata SHA-256 matches local files:
  - Arena-Faz28-Sekiz-Yama-01.zip, 22000615 bytes, 9f1eff9a073986fd91ca9a92f1f409c5c40c13a6bd84fbae4e3c035af25ca70b
  - Arena-Faz28-Sekiz-Yama-02.zip, 22000615 bytes, bf1eea7500cfca6c091bd936dd3e31ef569f8aa74756b41b5ee728dd449b2a3c
  - Arena-Faz28-Sekiz-Yama-03.zip, 19487095 bytes, bb2c8681bcd1b8a0fa3a65b16e3600f961f0ea8f61ae4e685221c1c3d8fb5b54
  - Arena_Faz28_Sekiz_Yama_Yeniden_Uretim_QA.zip, 4829 bytes, 876dbd115c330f0dff575aab0d499d8c2fda6cee811a7aa34b5c360bb17b1e6b
- Central tracker now exists on control/v310-command-center, docs/AJAN_COMMIT_TAKIP.md, blob 3323cdacf80ef87579263a8dfe748335fdce5082. Its season, trophy and Sky queue entries have already been source-composed in this independent branch; do not reapply. Single-writer coordinator owns the central tracker, not edited here.
- Dark Passage QA dbfc346ddb1c0517d4f0ce4fed95b000157ba7fe is on the original exact base, not the eight-fix candidate. M01 full visual acceptance remains open; not included. Shared branch, main, live and Play unchanged.
- No new gameplay patch, no release approval. Full specification reread and eight-patch natural-match/device regression remain open.
