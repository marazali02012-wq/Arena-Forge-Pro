# Kolosus turnuvası QA

Dört katılımcı iki ayrı 1v1 yarı final oynar. Yarı final galipleri 1v1 finalde karşılaşır. Dört oyuncunun aynı odadaki testleri [dört koltuklu Kolosus](../colossus-four-seat/README.md) dizinindedir.

| Bölüm | Dosyalar ve kanıt |
| --- | --- |
| Eşleşme ve oda | [bracket.cjs](bracket.cjs), [wire-server.cjs](wire-server.cjs), [taşıma denetimi](evidence/TRANSPORT-QA.md) |
| Başlangıç profili ve hamleler | [profil anlık görüntüsü](evidence/PROFILE-SNAPSHOT-QA.md), [hamle günlüğü](evidence/ACTION-JOURNAL-QA.md) |
| Bağımsız sunucu sonucu | [doğrulayıcı girdileri](evidence/VERIFIER-INPUTS-QA.md), [doğrulama işçisi](verified-match-worker.cjs) |
| Kupa ve şampiyon ödül hakkı | [kupa makbuzu](evidence/TROPHY-RECEIPT-QA.md), [şampiyon hak kaydı](champion-reward-outbox.sql) |
| Diğer denetimler ve test ortamı | [Denetim arşivi](evidence), [GitHub test akışı](../../../../.github/workflows/phase28-kolosus-tournament-storage.yml) |

## İzole sunucu bağlantıları

- Şampiyon ödemesi için [işçi](champion-payout-service.cjs), `AFP_KT_PAYOUT_DATABASE_URL` ile ödül hakkı kuyruğunu, `AFP_KT_WALLET_DATABASE_URL` ile yetkili cüzdanı kullanır. Cüzdan `public.afp_wallet_deliver_approved_champion_reward(text,uuid,uuid,uuid,text)` işlevini sağlar. İşlev ödül kimliğini tekrar anahtarı olarak kullanır ve kalıcı teslimden sonra `durable`, `rewardId`, `account` ve `receiptId` döndürür.
- [İlerleme eşitlemesi](progression-profile-sync.sql), yetkili ilerleme servisinin `afp_progression_combat_export` görünümündeki kart, deste ve ekipman kaydını alır. Görünüm yalnız sunucunun sahiplik ve ilerleme verilerine dayanır. Profil yayımlayıcı rolü maçtan önce `afp_kt_sync_server_combat_profile` çağırır. Maç başladıktan sonraki değişiklikler yakalanmış profili değiştirmez. Bağımsız motorun mevcut onaylı profil çifti kapısı uygulanır.

## Initial four-player tournament record
User clarified: four players, two parallel 1v1 matches, first winner waits, losers eliminated, winners play 1v1 final, last winner champion. This supersedes earlier shared-boss 2v2 plan for this tournament. Do not change existing solo/1v1 battle rules or eight-player LHS.
Exact22 HTML SHA256 0f1c40e0ea5d2792554a18266a26d2dafb9b5838802feb0ba747ba85751f2484 unchanged. In its code, existing LHS uses authenticated /api/v1/lhs/join, state, leave and tournamentMatchId; existing normal transport partySize:2. Dot compatibility report 950ec7c documents normal local server lacks four-seat Kolosus. Actual server tournament implementation not located through connector; no invented compatibility or fake engine. Reuse existing 1v1 engine, not four seats in one match. Authoritative result verifier must be implemented server-side; peer consensus is insufficient.
New server-only bracket module fba77bd06192f51b28218da0e4c330f7f342eb23 and tests 6dabdc80287ce01ee6738d9edcd04362b44a6c38. Node test: 8/8 pass, queue, duplicate account, room access, winner waits, elimination, both result orders, draw, invalid/conflicting results, reconnect view after serialization and concurrent CAS. Tests use simulated verified result records and memory CAS, not actual game/network/persistent DB. Draw rematch is provisional decision; reward intent pending policy, no payout or trophy mutation. Four authenticated accounts in a single tournament; global queue uniqueness, durable transaction store, integration with real server result authority, existing match assignment, reconnect/timeout policy and UI still needed. No live deploy, main/shared/central edits, no Play, no new APK. Full long preflight specification reread not certified.
Private backup Arena_Faz28_Kolosus_Turnuva_QA.zip, 4612 bytes, SHA256 8e5ae6861d8297760c1b9083ff93fd337a7d5f24b39d1d900e5cab29355b7ee7. Drive upload and download byte equality and ZIP CRC confirmed. Source SHA256 289192ca07c19af74a314228cf9446b0aa33d3c725de3c5bdf150401c0a93e06; test fcf976f01cd008b95d2b852e25af26457cafc207bb5983549d8ae4192a5e92d1.
Next: obtain existing server LHS implementation, bind actual server queue, database CAS and match completion with authenticated 1v1 transport; then four clients and three complete real matches, both widths and rejoin/reward acceptance. Do not mark complete based on this module.