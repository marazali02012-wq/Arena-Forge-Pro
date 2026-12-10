# Başarım İlk Zafer | exact DEV 3e2 A/B

Actual standalone game menu in local Chromium; no live accounts/network. Base 3e2aed20a61e7880b29fc126fbcddd3564f0d23cc95be18b99d441dfc7fb749c, isolated candidate 9d5b1200de447cedd9725236e86288cfd8c67b8e3a1a3ee1415609240a430b54. Exact reverse cmp and original code tests still pass. Chosen profile stat was prepared (1 win, no natural match claim), actual reward action used. One filtered native V19 failure before main write (quota fault only with win1 receipt), stock 740 showed ALINDI and RAM +50, disk unchanged. Both candidate sizes retain 250 and offer on rejection; one genuine retry →300, one receipt and same passed data after full reopen, no duplicate; no uncaught JS errors. No wallet or other reward change. Visually inspected. Weekly same handler's other branch separately native tested 740 and 800 against exact bdf9; source hunks are byte-equivalent between bdf9 and 3e2; change in 3e2 is limited to A10. No merged claim or physical-device claim. Owner-only private QA proof ZIP SHA 53e39fef2a91611eaccd6bbd40d1c5cc7fd3b5152ec5cc384b3eeaabf1858cc3, checksum independently confirmed.

~~~text
=== ach-3e2aed20-stock-740
{
  "html": "3e2aed20a61e7880b29fc126fbcddd3564f0d23cc95be18b99d441dfc7fb749c",
  "width": 740,
  "errors": [],
  "consoleErrors": [
    "Profil kaydı başarısız QuotaExceededError: Local QA only"
  ],
  "checks": [],
  "before": {
    "memory": {
      "credits": 250,
      "trophies": 0,
      "wins": 1,
      "claimed": []
    },
    "saved": {
      "credits": 250,
      "trophies": 0,
      "wins": 1,
      "claimed": []
    }
  },
  "refused": {
    "memory": {
      "credits": 300,
      "trophies": 0,
      "wins": 1,
      "claimed": [
        "win1"
      ]
    },
    "saved": {
      "credits": 250,
      "trophies": 0,
      "wins": 1,
      "claimed": []
    }
  }
}
=== ach-3e2aed20-green-740
{
  "html": "9d5b1200de447cedd9725236e86288cfd8c67b8e3a1a3ee1415609240a430b54",
  "width": 740,
  "errors": [],
  "consoleErrors": [
    "Profil kaydı başarısız QuotaExceededError: Local QA only"
  ],
  "checks": [],
  "before": {
    "memory": {
      "credits": 250,
      "trophies": 0,
      "wins": 1,
      "claimed": []
    },
    "saved": {
      "credits": 250,
      "trophies": 0,
      "wins": 1,
      "claimed": []
    }
  },
  "refused": {
    "memory": {
      "credits": 250,
      "trophies": 0,
      "wins": 1,
      "claimed": []
    },
    "saved": {
      "credits": 250,
      "trophies": 0,
      "wins": 1,
      "claimed": []
    }
  },
  "after": {
    "memory": {
      "credits": 300,
      "trophies": 0,
      "wins": 1,
      "claimed": [
        "win1"
      ]
    },
    "saved": {
      "credits": 300,
      "trophies": 0,
      "wins": 1,
      "claimed": [
        "win1"
      ]
    }
  },
  "reopen": {
    "memory": {
      "credits": 300,
      "trophies": 0,
      "wins": 1,
      "claimed": [
        "win1"
      ]
    },
    "saved": {
      "credits": 300,
      "trophies": 0,
      "wins": 1,
      "claimed": [
        "win1"
      ]
    }
  },
  "pass": true
}
=== ach-3e2aed20-green-800
{
  "html": "9d5b1200de447cedd9725236e86288cfd8c67b8e3a1a3ee1415609240a430b54",
  "width": 800,
  "errors": [],
  "consoleErrors": [
    "Profil kaydı başarısız QuotaExceededError: Local QA only"
  ],
  "checks": [],
  "before": {
    "memory": {
      "credits": 250,
      "trophies": 0,
      "wins": 1,
      "claimed": []
    },
    "saved": {
      "credits": 250,
      "trophies": 0,
      "wins": 1,
      "claimed": []
    }
  },
  "refused": {
    "memory": {
      "credits": 250,
      "trophies": 0,
      "wins": 1,
      "claimed": []
    },
    "saved": {
      "credits": 250,
      "trophies": 0,
      "wins": 1,
      "claimed": []
    }
  },
  "after": {
    "memory": {
      "credits": 300,
      "trophies": 0,
      "wins": 1,
      "claimed": [
        "win1"
      ]
    },
    "saved": {
      "credits": 300,
      "trophies": 0,
      "wins": 1,
      "claimed": [
        "win1"
      ]
    }
  },
  "reopen": {
    "memory": {
      "credits": 300,
      "trophies": 0,
      "wins": 1,
      "claimed": [
        "win1"
      ]
    },
    "saved": {
      "credits": 300,
      "trophies": 0,
      "wins": 1,
      "claimed": [
        "win1"
      ]
    }
  },
  "pass": true
}

~~~
