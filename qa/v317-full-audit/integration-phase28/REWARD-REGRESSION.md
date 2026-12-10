# Phase 28 combined candidate: reward regression

- Exact source before: d47d0712bc03cea9b444bca08b0cf5f73362c9354a095b83a5c0df52d84bb39b
- Exact combined source: dc9d0b224eb436cb062794b463ead9ab18cde58fd3bb3b8871e84929d0422d2b
- Reused the systems agent's AFQV watcher/compute source test from 5bc36ac96f27b3b929f555209b9fd034fe0b9022; extracted game functions run in Node with controlled UI state.
- Base RED, exit 1: loss [40,35,45], direct retry win display [322,135,165].
- Combined GREEN, exit 0: loss [40,35,45], direct retry win display [282,100,120]; fresh menu entry, zero AFK loss and next win passed. Wallet 572 in both variants at retry win.
- Weekly/achievement reward save-failure rollback, retry once, capped balance, locked/unknown IDs, and both cross-ledger orders: 6/6 before, 6/6 combined. Simulated persistence; not a live backend or natural match.
- No new game source change. M01 V2 remains rejected. No release approval.
- Private evidence ZIP: https://drive.google.com/file/d/1QXBLrmvoCTN-rMNE29lBtI2LyCOERUDY/view ; SHA256 facc2cbaf18aa9336f7eb590cc45be79e54d4a653c0d932f1c9bbb1df87c5ce3, CRC and Drive metadata hash verified. Contains campaign.py, rewards.cjs, actual stdout/stderr and result JSON.
- Online agent 2787f4d06e013fbc94fe7281e0bdd4baf0150fe1 records two local natural full modes (Arena and Flag) on earlier exact base; not evidence of combined source live matches. Follower damage-text observation and repeat Chromium crash remain open.
