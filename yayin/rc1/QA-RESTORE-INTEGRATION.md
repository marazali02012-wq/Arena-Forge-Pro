# RC1.4b restore/write guard — integration staging only

Base release 066c50bec8b59a32a04bc4f20450e684c3ca8d46 (3.60.326).
The existing release manifest and AAB describe the OLD base, not this staging candidate. Do not publish or deploy from this branch.

- Exact Drive AAB readback: 11/11 part SHA256; total 67973407 bytes, e6564996d900d0499716ebcc5ed03a568be24876eb45fa52e3a7cae60fa63449; 65 ZIP entries CRC OK. Embedded HTML 256d9a5709ea529af7c95d904d97996a0ab00a7f81d29d3379d3d83d57fac0b6; all 15 embedded HTML slices match transfer manifest (separate HTML parts not downloaded).
- Recipe a9fa388af97a9d42908773d2a5dae53617a8a743 (d989d056) applied to exact extracted HTML: 5 unique anchors, exact reverse, 116 script blocks unchanged except the two cloud scripts, changed scripts node --check PASS. Output matches prior QA candidate byte-for-byte:
  - package 4ec104aea13cd1e57f8cf4c000ba8c603ec1ba2229614176c1503f07f3cea7cf
  - referee 28ac4dfabf1c9acd49a7668b23bd305f43258ddf6cc59b2e25db2aaaedf2b0de
- Canonical builder recipe and 8 package/referee pin files updated. Restore regression test added to P0. Prior 7/7 targeted QA evidence is for this exact source hash, not a fresh full P0 run.
- Claude 00dc4c6c is evidence only; no game changes to integrate. Do not repeat the 27 matches on the same source; re-evaluate only relevant changes.
- Pending: canonical full build from private stage inputs; affected regression gates; real Gradle unsigned AAB + bundletool validate; actual package readback, new manifest and private Drive backup; real Google login and physical Android. Android SDK/Gradle/bundletool unavailable in current container. No production or official release change. Previously transmitted POST race remains Astra's separate responsibility.
