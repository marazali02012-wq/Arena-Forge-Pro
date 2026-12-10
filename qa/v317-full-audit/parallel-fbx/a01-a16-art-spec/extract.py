from pathlib import Path
from io import BytesIO
from PIL import Image
from hashlib import sha256
import base64,json,re,sys
ROOT=Path(__file__).parent
SOURCE='585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777'
raw=Path(sys.argv[1]).read_bytes(); assert sha256(raw).hexdigest()==SOURCE
s=raw.decode()
def fromjs(k):return json.JSONDecoder().raw_decode(s.split(k,1)[1])[0]
e,g,b,r,bulk,keys,extra=map(fromjs,(' const embedded=',' const geometry=','const afBatch2DData=Object.freeze(',' try{Object.assign(AF321_RIGS,','const afBulkAtlases=','const afBulkRig=','const afBulkBodyExtras='))
def img(uri,section,key):
 data=base64.b64decode(uri.split(',',1)[1],validate=True)
 with Image.open(BytesIO(data)) as im:
  im.load()
  return {'sourceSection':section,'key':key,'format':im.format,'pixelSize':list(im.size),'mode':im.mode,'alphaRange':list(im.getchannel('A').getextrema()) if 'A' in im.getbands() else None,'sha256':sha256(data).hexdigest(),'bytes':len(data)}
def art(k):
 m=re.search('"'+re.escape(k)+'":"(data:image/(?:png|webp);base64,[A-Za-z0-9+/=]+)"',s)
 return img(m[1],'AF_ART_PACK',k) if m else None
states=['idle','walk','attack','skill','hurt','death']
roster=fromjs('const AF59_SELECTED_IDS=Object.freeze(')
cardBase=fromjs('window.AFP94_MINION_CARDS=')
cardOverride=fromjs('Object.assign(window.AFP94_MINION_CARDS||{},')

cards=json.loads((ROOT/'mapping.json').read_text())
for c in cards:
 ID=c['id']; assert ID in roster
 c['selectedV320Roster']=True
 c['cardPortrait']=img(cardOverride.get(ID) or cardBase[ID], 'AF_NEW_PORTRAIT_OVERRIDE' if ID in cardOverride else 'afp94-card-portait-data',ID)
 c['assetPack']={p:art(p+'.'+ID) for p in ('minion.full','minion.portrait','unit.atlas')}
 if ID in g:
  G=g[ID]; n=G['cell']
  c.update(route='AFNewMinions',facing='left',geometry=G)
  c['stockSprites']={k:img(e[ID+'/'+k],'af_new_minions.js / embedded',ID+'/'+k) for k in states if k!='skill'}
  assert all(i['pixelSize']==[4*n,2*n] and i['alphaRange'][0]==0 for i in c['stockSprites'].values()),ID
  assert ID+'/skill' not in e
  c['artistContract']={'stockCell':[n,n],'outputGrid':[4,2],'frames':8,'face':'left','states':states,'anchor':'[top,feet,front,muzzleY] per frame; preserve stock height, stride, hover; only selected card gets authenticated skill binding'}
 else:
  k,w,h,L,T,uri=b[ID]; R=r[ID]
  texture=c['assetPack']['unit.atlas']; normal=img(uri,'afBatch2DData',ID)
  assert texture and texture['pixelSize']==[512,256] and normal['pixelSize']==[4*w,4*h] and R['f']==1,(ID,texture)
  c.update(route='AF321 mesh + normal baked attack sheet',facing='right',geometry={'normalCell':[w,h],'normalGrid':[4,4],'normalAnchor':[L,T],'normalStyle':k,'rig':R},stockSprites={'bodyAndWeaponTexture':texture,'normalAttack':normal})
  c['artistContract']={'meshTexture':[512,256],'bodyPanel':'x0..255','weaponPanel':'x256..511 independent sockets','nativeNormalCell':[w,h],'normalGrid':[4,4],'normalFrames':16,'face':'right','states':states,'stateRoute':'The remaining states use the existing AF321 mesh/state machine, not a 4×2 replacement. A changed mesh needs its own re-baked normal sheet, verified by ID and sockets.'}
 if ID in bulk:
  A=bulk[ID].copy(); A['raster']=img(A.pop('src'),'afBulkAtlases',ID)
  assert A['sha256']==A['raster']['sha256'] and A['cell']*8==A['raster']['pixelSize'][0],ID
  c['stockAlternativeFBXAtlas']=A
 if ID in keys:
  K=keys[ID];assert int(c['m'])==K['m'],ID
  c['stockFBXRigCurve']={'map':'afBulkRig','fields':list(K),'sha256CompactJSON':sha256(json.dumps(K,separators=(',',':')).encode()).hexdigest()}
 symbol={'52':'M52_LOCK','54':'M54_TUG','55':'M55_INTERACT','58':'M58_HOOK','59':'M59_THRUST'}.get(c['m'])
 if symbol:
  assert s.count("const afM"+c['m']+"Kind='"+ID+"'")==1
  tensor=fromjs('const '+symbol+'=')
  c['stockFBXEffectOnly']={'symbol':symbol,'scope':'effect only, not body/backdrop','samples':len(tensor),'sha256CompactJSON':sha256(json.dumps(tensor,separators=(',',':')).encode()).hexdigest()}
 if ID in extra:
  X=extra[ID];assert int(c['m'])==X['id'],ID
  c['stockFBXUpperBodyCurve']={'map':'afBulkBodyExtras','archiveSampleSha256':X['sha256']}
 w=re.search(r'AF285_DEFS\.'+ID+r'=\{\s*([^\n]{1,280})',s)
 if w:c['abilityDeclaration']=w[1].strip()
 c['acceptance']='pending approved artwork and real comparison'
assert len(cards)==16
out={'schema':'arena.v320.minion-art-handoff/1','source':{'artifact':'exact reconstructed V320 HTML','sha256':SOURCE,'traceCommit':'1b176d2137deddce2b5ba04f7157266d23eb1ee7','tracePath':'qa/v317-full-audit/v319-visual-candidate/RAPOR.md','rebuildCommit':'14f6a96392b81ca1f65d0c5e75f685d9f5d45798','rebuildPath':'qa/v317-full-audit/v319-visual-candidate/patch_v320.py'},'qa':{'screenSizes':[[740,360],[800,360]],'teams':['ally','enemy'],'lanes':[0,1,2],'states':['idle','walk','normal','special','hurt','grave'],'a01Stock':'8bdeca9d59d65faf43a77c6259721f4becc0dcaf','rules':['No input or draft turns into approved art by being decoded','Compare body and selected layer at real damage, not just a cosmetic timer','No world root, HP, speed, energy, economy, targeting, facing rule or grave behavior change','Check paw/sole ground line, weapon socket, behind/front limbs and opacity using old baseline and approved art','Get real frames at both sizes, both teams, all lanes; visually inspect crowded readability','Isolate by ID; wrong or incomplete asset falls back to stock; no release acceptance']} ,'cards':cards}
Path(sys.argv[2]).write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n')
print('16 exact contracts verified; new art integrated or accepted: 0')
