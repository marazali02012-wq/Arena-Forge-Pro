# Astra QA326 — normal 1v1 terminal delivery

- Parent: `57ac2d82ec2647957aeb4e80477fa2936ea7de0c`; client and referee unchanged: `bcd7f00e339883499fba614eb1c5e0ba45a8d32c272341adcb5dbc6a45ca119b` / `5c193801a154a9def389f9224a9ac2f95e8a85ba7502f6f0f0cf376009b9795f`.
- Host SHA-256: `6e3927f3055396a1003560525590abcc3b80b43999db8f5feefefe0944575209` → `9e9f7288f228422d1ddd6a57e7c05dae135691e7aab8b92f19c77ceb0743eb11`.
- Run locally with Node: `node qa/v317-full-audit/astra-duel-terminal/verify.cjs sunucu/duel/host.cjs`.
- Baseline 6/13; candidate 13/13. Before/after a peer closes while the ordinary settlement response is pending: seat A [0,0]→[0,1], seat B [0,0]→[1,0], one mock settlement each. Connected peers [1,1]. DB rejection emits no result. A pre-verdict disconnect still closes both and does not settle. Terminal view and send failure are isolated by seat.
- The host runs in a Node VM with synthetic two-player sessions, a referee double, socket doubles and a mock DB acknowledgment. This is not a real socket delivery, persisted database payment, reconnection test, or rollout. An isolated two-client staging test remains necessary. No changes to payout, rule, SQL, live or official release.
- Rollback: revert this commit in the isolated QA integration only, leaving the pinned client/referee intact.
