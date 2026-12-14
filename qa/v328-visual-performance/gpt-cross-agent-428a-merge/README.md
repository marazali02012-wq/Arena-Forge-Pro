# V328 private common composition · 428a Dot peer

Status: **private QA candidate only — native match, Android, art acceptance and release remain open**.

- Recovered R4 `c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743` (121575617 bytes), GPT eleven-minion `2e15a541f21d24c1ea640fa6265fb512bea3c14e46eefa37ba95513cd2e2fb4f` (121618972 bytes), common `e7621be790204766217100420deb7af8d6e320f15819b111ba6180aaaf87f6e6` (121625645 bytes), Dot's latest inspected `428a859faf92c3f42215a08f39f65d92d642e643381e201e518c2542981aa171` (121585550 bytes) all from private bytes and exact published recipes.
- New materialized common `4f9539d01daa7c4677de4b3acbdd00076fd63fffda1a4effef8790027052d7f6` (121627848 bytes, mode 0600). 32 uniquely anchored overlays; exact reverse to prior common, only script 33 changed; Node syntax PASS. The published recipe contains no private art/HTML.
- M10: existing overlap check ran on exact e762, 5760 comparisons and 120 release cases PASS. Dot M10 cache duplicate not applied. M59: 420 comparative cases on actual old common, new common and Dot reference; 0 failed, existing shared projection guard retained. M46: 192 actual-source VM cases, 66 corrections, 126 controls; new common equals Dot selector. 14 protected blocks byte-exact to R4 and previous common. Mock host, not native rendering or natural match.
- M16/M17 context-restoration recipe overlaps GPT A13/A14 same-tick guard; left separate pending context-event integration testing. Neither visual pass nor automatic rejection inferred.
- Reproduce: `python compose.py PRIVATE_E762.html NEW_PRIVATE.html`; `node combined-check.cjs PRIVATE_R4.html PRIVATE_E762.html NEW_PRIVATE.html PRIVATE_DOT_428A.html`. Tested locally on actual files. Wrong pins rejected by design, existing output never overwritten. M10 test: previous `m10-cross-agent-overlap/check.cjs` on exact E762.
- New candidate-specific coverage, not acceptance: 9 additional IDs (M18, M19, M29, M34, M39, M44, M45, M46, M53). Previous 34 + 9 = 43/59. Remaining unrepresented: M01, M03, M06, M08, M10, M11, M20, M21, M27, M28, M32, M33, M35, M37, M40, M48. All 59 native visual acceptances remain open; no invented quality score.
- Latest Dot source snapshot was ba92db0d. No new agents launched or independently verified active. No new APK/AAB, Drive upload, Play, main or live changes. Private sources remain local only.

The artifact's exact digest, reversible changes, and reproduced checks are the acceptance boundary, not a release decision.
