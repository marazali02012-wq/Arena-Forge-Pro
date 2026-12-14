"""Native Canvas raster using exact renderer/read-only fixture, not full match/game/device."""
import argparse
import hashlib
import json
import subprocess
from pathlib import Path
from playwright.sync_api import sync_playwright
HERE=Path(__file__).parent
PROBE="""({width,draw,row})=>{
 const canvas=document.querySelector('canvas');canvas.width=width;canvas.height=360;
 const ctx=canvas.getContext('2d',{willReadFrequently:true}), AF285_VFX={};
 const af310AlizeDash=()=>false,af310CloudDash=()=>false,af285At=(lane,x)=>({x:width*x,y:100+75*lane,px:55+(width/740)*9});
 eval(draw);
 const strokes=[],calls=[],save=ctx.stroke.bind(ctx);
 ctx.stroke=function(){strokes.push(ctx.strokeStyle);return save();};
 for(const key of ['ellipse','moveTo','lineTo']){const fn=ctx[key].bind(ctx);ctx[key]=(...x)=>{calls.push([key,...x]);return fn(...x);};}
 AF285_VFX.shadow_dash({...row,a:row.flag,card:'af37_golge_avcisi'},.35);
 const rgba=ctx.getImageData(0,0,canvas.width,canvas.height).data;
 let pink=0,pale=0,h=2166136261;
 for(let i=0;i<rgba.length;i+=4){const r=rgba[i],g=rgba[i+1],b=rgba[i+2],a=rgba[i+3];
  h=Math.imul(Math.imul(h^(r|(g<<8)|(b<<16)|(a<<24)),16777619)^i,16777619);
  if(a>100&&r>246&&g>=135&&g<=150&&b>=158&&b<=177)pink++;
  if(a>100&&r>=223&&r<=237&&g>=205&&g<=219&&b>=246)pale++;
 }
 return {strokes,calls,pink,pale,rgba_fingerprint:(h>>>0).toString(16)};
}"""
def main():
 ap=argparse.ArgumentParser();ap.add_argument('source',type=Path);ap.add_argument('--chrome',type=Path)
 ap.add_argument('--out',type=Path);ap.add_argument('--preflight',action='store_true');opts=ap.parse_args()
 p=json.loads(subprocess.check_output(['node',str(HERE/'m48-native-canvas-driver.cjs'),str(opts.source)]))
 subprocess.run(['node','--check'],input=('const probe='+PROBE+';').encode(),check=True)
 assert len(p['before'])==len(p['after'])==24
 if opts.preflight:
  print(json.dumps({'preflight':True,'exact_source':hashlib.file_digest(opts.source.open('rb'),'sha256').hexdigest(),'candidate':p['report']['candidateSHA256'],'prepared_pairs':48}))
  return
 if not opts.chrome or not opts.out:ap.error('--chrome and --out required')
 opts.out.mkdir(mode=0o700,parents=False)
 results=[]
 with sync_playwright() as pw:
  browser=pw.chromium.launch(executable_path=str(opts.chrome),args=['--no-sandbox','--disable-gpu','--disable-dev-shm-usage'])
  for width in (740,800):
   page=browser.new_page(viewport={'width':width,'height':360});page.route('**/*',lambda route:route.abort());errors=[]
   page.on('pageerror',lambda err:errors.append(str(err)))
   page.set_content('<body style="margin:0"><canvas></canvas></body>')
   for i,(before,after) in enumerate(zip(p['before'],p['after'])):
    case=dict(width=width,mode=before['mode'],team=before['team'],lane=before['lane'])
    blocked=before['mode'] in ('absorb','immune')
    for stage,row in [('stock',before),('patched',after)]:
     proof=page.evaluate(PROBE,dict(width=width,draw=p['draw'],row=row))
     assert proof['strokes']==row['strokes'],(case,stage,proof)
     assert (proof['pink']>0 if row['flag'] else proof['pale']>0),(case,stage,proof)
     if i in (0,1,2,3):page.screenshot(path=str(opts.out/f'{width}-{stage}-{before["mode"]}.png'))
     case[stage]=proof
    assert case['stock']['calls']==case['patched']['calls'] and (case['stock']['rgba_fingerprint']!=case['patched']['rgba_fingerprint'])==blocked,case
    results.append(case)
   assert not errors,errors;page.close()
  browser.close()
 output=dict(scope='Exact-source renderer and real Chromium Canvas, controlled setup; not gameplay, phone or WebGL',pairs=len(results),blocked_pairs=sum(r['mode'] in ('absorb','immune') for r in results),rows=results,source_check=p['report'])
 target=opts.out/'result.json';target.write_text(json.dumps(output,indent=2));print(f'{len(results)} paired canvases; SHA-256 {hashlib.file_digest(target.open("rb"),"sha256").hexdigest()}')
if __name__=='__main__':main()
