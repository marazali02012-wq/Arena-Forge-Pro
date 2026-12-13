# Eight remaining combined mode engine tests
Exact source 3e9868e8ebfe86ef23402d80934048bd5e2de52fa6467e00eb7058d30ada43b0. Eight isolated Chromium 800x360 runs, fresh memory profiles, seed317, all active minions unlocked level20 fixture, normal mode entry except Arena local fallback (existing startGame, queue bypass); dark/secret access requirements fixture and normal unlock. Existing card validation and actual engine tick, bounded 100ms steps with render suppressed during batches; no HP/damage/outcome overrides. No network. Campaign initial wait timed out because story reader was not advanced; retry normal story next clicks succeeded; initial log retained. No source patch.
| Mode | Sim seconds | Accepted cards | Credit delta | Cup delta | Mode token |
|---|---:|---:|---:|---:|---|
| Arena |21.95|6|275|25|2 Arena Arması|
| Flag |37.86|10|260|0|2 Sancak Madalyası|
| Solo Colossus |14.61|4|200|0|1 Titan Çekirdeği|
| Tower |20.25|5|244|0|1 Kule Mührü|
| Campaign |23.72|6|282|0|1 Hikâye Sayfası|
| Sky |21.80|6|265|0|2 Gök Kristali|
| Dark |32.38|9|550|32|2 Karanlık Mühür|
| Secret |25.60|6|550|32|1 Gölge Mührü|
8/8 victory, 52/52 cards, 0 page/tick errors, selected live vs stored profile fields equal including mode ledgers. Result screenshots inspected. Total credits include applicable one-time bonuses; not base reward formulas. Chest tiles can include guide chest (not every tile is an actual match chest). Together with d0b7a08 prior Echo engine victory this is 9/9 local accelerated full engine victories at 800 on exact same source. Not 740, loss/draw full regression, actual wall-time rendering, cold restart, real Google, real online or four-human 2v2. No claims of performance acceptance. QA remains separate from release. Evidence ZIP 31 entries CRC clean, 529895 B SHA256 0074f385028401c4ee8f3c92b3b80db8d495c60dabc185479791e4938b5ad12b, private Drive https://drive.google.com/file/d/1H0GO3SqHkJNdD87YlYJjez69evemDzwq/view remote hash/size/owner-only verified. No game source, live, Play or AAB changes. Deferred Colossus reward plan unchanged.
