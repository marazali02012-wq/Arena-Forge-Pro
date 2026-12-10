# B07: real app owns one detached Deck, not a growing 20-cycle leak

The historical 20-cycle CDP slope required a correction. In separate 4+4 on the same exact 6126 source, Collection plateaued at 9,340 nodes/692 listeners. Deck repeated the original +1,544 nodes/+157 listeners per reopen **only when retaining DevTools console handles**. Local heap strong paths of the first three detached Deck roots ended in the DevTools console. After trusted touchscreen coordinates and `Runtime.discardConsoleEntries` each close, earlier detached roots were collectible; stock kept just the latest. A first candidate removing document pointer cleanup ownership and AF39 slot observer still retained the last Deck. Its private heap exposed third strong root: `Window.__af333DeckRender → renderAll closure → wrap/slots`.

## Exact current candidate, verified 740×360

Stock `3431e70d77d682509dd8bb276f784a2d243b0be80d29bb82c6e909ff7d6e5b63`. QA V2 `a371fe8b3441e6c64cf68823df2ab179a1d80e7a20766c500293b1cb0599abb8`. Applicator asserts exact base, 3 unique edit anchors and byte-exact reverse. Only after original save, dismiss/start release existing pointer handlers and clear the deck-render callback **only if it points to that same window's render closure**. AF39 disconnects its slot observer and clears any decoration timeout when no Deck is attached. No change to actual current Deck draw, selection, reward logic, colors, prices or assets. The prior candidate with just two owners is not a full fix.

| Four real Deck open → X → home cycles | Stock | Candidate |
|---|---:|---:|
| Previous closed overlays with live wrapper after next open/GC | 0 | 0 |
| Latest detached root and slots still alive after each GC | 4 / 4 | 0 / 4 |
| Marked detached Deck nodes in final heap | 2 (root and slots) | 0 |
| Post-GC DOM, own baseline → final | 8,226→9,766 | 8,232→8,235 |
| Post-GC listeners, own baseline → final | 679→839 | 691→691 |

Open 12-card order, titles and image natural dimensions matched 4/4. Both ran exit 0, no page errors, original visible route and offline guest only. This is single 740×360 browser ownership proof, not pixelwise equality, all deck routes, native memory or Realme C55 testing. Rebase/final independent normal/drag/spell/start/800×360 smoke required prior to shared DEV integration. Raw heap remained local and is intentionally not attached; proof contains no heap strings, backing storage or credentials.

[Builder](apply-deck-deallocation-3431.py) · [Runner](probe-deck-retainer-clean.py) · [Sanitized paired proof](dev-deck-owner-cleanup-3431-proof.json) · [Private counter backup](https://drive.google.com/file/d/1p3i5gNqFD5XO1p0lWK7_ulJfXpfO8u1S/view), 2274 B, owner-only SHA `4e2a9cf71e99c7c753efa0d2b54e649b57b2755b3d7b09eaf812e7b120ef2db6` verified.
