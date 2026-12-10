# P0 G08 death/cleanup regression on exact nine-fix candidate

Source 79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73, reference d47d0712bc03cea9b444bca08b0cf5f73362c9354a095b83a5c0df52d84bb39b.
Executed Node v22.16.0 source VM regression derived from agent 0252f21d0ccf52ac2f2c4359122ab1cf80ce43a6.
Actual extracted cleanup and grave predicate are identical across the exact reference and nine-fix candidate. The 59 roster IDs are identical and unique.
- 9558 paired roster states, 9558 reference parity, 1416 deliberately reverted guard failures caught, 8142 unaffected.
- 180 special entity cases, 18 grave queue capacity cases, exact rollback and inline script syntax PASS.
- Mutant SHA 6aa00b5a1df958ac9f578a6adc3625507320d2086d8021b8503711ba06bb9371. Only in memory.
- Private QA ZIP Arena_Faz28_P0_Olum_Regresyon_QA.zip, 2973 bytes, SHA256 75d71d8289d6660c91391add538ea35d222bcc49d55f12b38fe5a5fa80268c73. CRC and Drive checksum verified. Executed g08-nine.cjs blob f3c7f807e155ec6b72963a4ba44c9ded024e7ab6 and result.json included.
- Reproduce: node g08-nine.cjs NINE.html STOCK.html. Actual extracted code, synthetic entity states, stubbed callbacks; no real death animation, natural match, real device or full minion acceptance.
- RED-TEST, META-TEST, REGRESSION-GATE. No gameplay change. Full specification reread, visual and device gates remain open. New online P0 branch still at 6337026. Main, shared, live, Play untouched.
