# V329 independent closed-sale QA — 15 December 2026

Separate QA branch; no private game assets or HTML published. Dot R3 source is not available to this session. Dot's R3 visual report is `qa/v329-store/DOT-GORSEL-R3-QA.md`; its candidate SHA-256 is `2b8b3d5925c645e7a47655540fc81ded38392a23878df7b6ae4db411abb997d7`. No R3 integration or independent R3 test is claimed.

Local exact V328 Android HTML: `754415513f293570049cd8f5fd50aa9c5f17fd1ced40c5af8abcf7e0760273f9`. Separate GPT shop candidate: `8b6c828d66bf74428e3a127a90981d26b5196a7e375fed9b7375c48c539b5610`.

- Existing isolated renderer regression: 320 product checks (64 combinations), mocked Play prices.
- New full original billing-script VM test: 240 operation checks / 12 scenarios (anonymous, expired, valid login × premium owned/not owned × native bridge present/absent).
- Actual closed-sale guards, direct buy and restore, native event parsing, forged enabled click, visibility callback: zero mock network/native calls, storage writes or profile mutations. Catalog and purchase/restore/native-event handlers unchanged by source comparison.
- Both sale flags remain false. No APK/AAB build, physical Android, real Play or visual acceptance. Chromium was blocked earlier in this session; no alternative bypass attempted. V328 Alpha, production and economy unchanged.
- The test runner and isolated patch are retained in the private local transfer package. This commit is a QA record only. R3 must be retrieved, hash-verified and independently tested before integration.
