from pathlib import Path
import sys,json
rows=json.loads(Path(sys.argv[1]).read_text())
for width,r in rows.items():
 card=r['deck']['#battlePrepOverlay .hmdDeckSlot.filled']['shape']
 art=r['deck']['#battlePrepOverlay .hmdDeckSlot.filled .af-minion-art']['shape']
 assert card['w']>=50 and card['h']>=54,(width,card)
 assert art['w']>=46 and art['h']>=50,(width,art)
 assert len(r['slots'])==12
print('PASS:',list(rows))
