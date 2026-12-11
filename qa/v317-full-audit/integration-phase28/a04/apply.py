"""Embed the four original A04 sheets in the verified combined QA candidate."""
import base64
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def apply(source):
    sheets = json.loads((ROOT / 'atlas.json').read_text())
    for sheet in sheets.values():
        data = (ROOT / sheet.pop('file')).read_bytes()
        sheet['src'] = 'data:image/png;base64,' + base64.b64encode(data).decode()
    renderer = (ROOT / 'draw.js').read_text().replace('A04_SHEETS', json.dumps(sheets))
    knight = "u.heroType==='afn_kehribar_sovalye'"
    edits = [
        ('let afA02Image;', renderer + '\nlet afA02Image;'),
        ('if(battle)afBulkAtlasGet(type);', "if (battle && type==='afn_kehribar_sovalye') afA04Preload();\n   if(battle)afBulkAtlasGet(type);"),
        ('if (u.hp < st.hp || (u.hitFlash', "if (u.hp < st.hp || type!=='afn_kehribar_sovalye' && (u.hitFlash"),
        ("   if (type === 'afn_kok_titani' && !u._afBattleGhost)", """   if (type === 'afn_kehribar_sovalye' && !u._afBattleGhost && u.hp > 0 && !window.__AF285Pose?.(u)) {
     const sprite = afA04Draw(u,ctx,st,now,x,y,px,facing,alpha,moving,realWind,recovery);
     if (sprite) return sprite;
   }
   if (type === 'afn_kok_titani' && !u._afBattleGhost)"""),
    ]
    for anchor, amount in [
        ("af264CombatEvent('damaged',target,u,dealt,'hit');", 'dealt'),
        ('try{af334NoteSiege(af327E,u.lane,beforeTower-enemyHP[u.lane]);', 'beforeTower-enemyHP[u.lane]'),
        ('try{af334NoteSiege(af327S,u.lane,af327real);', 'af327real'),
    ]:
        edits.append((anchor, f'if({knight} && {amount}>0)u._afA04ContactAt=elapsed;' + anchor))
    for anchor, replacement in edits:
        if source.count(anchor) != 1:
            raise ValueError(f'Unexpected A04 integration point: {anchor}')
        source = source.replace(anchor, replacement)
    return source
