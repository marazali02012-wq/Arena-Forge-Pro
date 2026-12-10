# Ücretsiz Sezon Bileti seviye 10 — bir kez Basit Sandık
Exact current 0685df29a213725cb26119a350a96996b7fbd88c83ba122a91f3dd05784b6b29 (8afced1d). Local isolated guest at 800x360, threshold XP set in disposable profile. Real Free level-10 AL, not payment. At 999 XP Free and Premium were disabled. At 1000 XP Free available and Premium disabled; grant exactly one small chest with ID afsp-8-free-10, stopped timer, no credits or paid entitlement change. After fresh page identical functional chest fields, free [10] and premium empty, both claim buttons disabled. Exit 0, no JS errors.
Initial comparator kept optional source metadata in memory/disk equality: actual chest normalizer afBattleChestSlots drops source and retains exact id/type/earnedAt/timer fields, no storage security or reward discrepancy proven. First raw preserved. Corrected check explicitly projects out that optional field only; all functional values rechecked. No app edit, network or live payment.
{
  "html": "0685df29a213725cb26119a350a96996b7fbd88c83ba122a91f3dd05784b6b29",
  "width": 800,
  "errors": [],
  "checks": [],
  "below": {
    "memory": {
      "credits": 250,
      "xp": 999,
      "season": 8,
      "free": [],
      "premium": [],
      "active": false,
      "chests": []
    },
    "saved": {
      "credits": 250,
      "xp": 999,
      "season": 8,
      "free": [],
      "premium": [],
      "active": false,
      "chests": []
    }
  },
  "before": {
    "memory": {
      "credits": 250,
      "xp": 1000,
      "season": 8,
      "free": [],
      "premium": [],
      "active": false,
      "chests": []
    },
    "saved": {
      "credits": 250,
      "xp": 1000,
      "season": 8,
      "free": [],
      "premium": [],
      "active": false,
      "chests": []
    }
  },
  "after": {
    "memory": {
      "credits": 250,
      "xp": 1000,
      "season": 8,
      "free": [
        10
      ],
      "premium": [],
      "active": false,
      "chests": [
        {
          "id": "afsp-8-free-10",
          "type": "small",
          "earnedAt": 1796886232332,
          "startedAt": 0,
          "readyAt": 0
        }
      ]
    },
    "saved": {
      "credits": 250,
      "xp": 1000,
      "season": 8,
      "free": [
        10
      ],
      "premium": [],
      "active": false,
      "chests": [
        {
          "id": "afsp-8-free-10",
          "type": "small",
          "earnedAt": 1796886232332,
          "startedAt": 0,
          "readyAt": 0,
          "source": "season-pass"
        }
      ]
    }
  },
  "new_chest": {
    "id": "afsp-8-free-10",
    "type": "small",
    "earnedAt": 1796886232332,
    "startedAt": 0,
    "readyAt": 0,
    "source": "season-pass"
  },
  "provenance_note": "The genuine afBattleChestSlots normalizer omits optional source in RAM. Stable unique ID/type/timers and reward receipt checked separately.",
  "after_reopen": {
    "memory": {
      "credits": 250,
      "xp": 1000,
      "season": 8,
      "free": [
        10
      ],
      "premium": [],
      "active": false,
      "chests": [
        {
          "id": "afsp-8-free-10",
          "type": "small",
          "earnedAt": 1796886232332,
          "startedAt": 0,
          "readyAt": 0
        }
      ]
    },
    "saved": {
      "credits": 250,
      "xp": 1000,
      "season": 8,
      "free": [
        10
      ],
      "premium": [],
      "active": false,
      "chests": [
        {
          "id": "afsp-8-free-10",
          "type": "small",
          "earnedAt": 1796886232332,
          "startedAt": 0,
          "readyAt": 0
        }
      ]
    }
  },
  "pass": true
}

Private QA CRC OK; SHA256 8be82852e91713caac5c5264905d36fb86024f68d73574523872dba740af5e1a.
