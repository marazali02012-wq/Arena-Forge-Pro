#!/usr/bin/env python3
"""Isolated Chromium settings flow with client source and a simulated cloud service."""
import hashlib,json,os,re,sys
from pathlib import Path
from playwright.sync_api import sync_playwright,expect

src=Path(sys.argv[1]).read_bytes()
parts=[m[0] for m in re.finditer(rb'<script\b[^>]*>(.*?)</script>',src,re.S)
       if b'ACCOUNT ISOLATION.' in m[1][:175] or b'explicit full-profile cloud backup/restore' in m[1][:175]]
assert len(parts)==2
validator=re.findall(rb'function inspectProfileRecord\(o\)\{.*?\n\}',src,re.S)
assert len(validator)==1
fixture=(b'<!doctype html><meta charset="utf-8"><main id="af274Settings"><div class="af328-settings"><div data-slot="save"></div></div></main>'
         b'<script>'+validator[0]+b';window.profile=JSON.parse(localStorage.arenaForgeProProfileV19);</script>'+b''.join(parts))
out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True)
rows=[]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/chromium'),args=['--no-sandbox','--disable-dev-shm-usage'])
 for w in (740,800):
  c=b.new_context(viewport={'width':w,'height':360})
  u='https://afp-qa.invalid/'
  def route(r):
   if r.request.url==u: r.fulfill(status=200,content_type='text/html; charset=utf-8',body=fixture)
   else: r.abort()
  c.route('**/*',route)
  c.add_init_script("""{
    const K='arenaForgeProProfileV19',S='afpSupabaseSessionV1';
    if(!localStorage.fixtureReady){
      localStorage[K]=JSON.stringify({level:8,credits:917,xp:200,wins:7,battles:10,trophies:3,heroLevels:{},unlocked:{archer:true}});
      localStorage[S]=JSON.stringify({access_token:'fixture',user:{id:'demo-a',email:'demo-a@example.invalid'}});
      localStorage.afpV165ActiveLocalUid='demo-a';localStorage.fixtureReady='1';
    }
    window.qa={fail:'',requests:[],accept:true};
    window.fetch=async (url,opt={})=>{
      const p=new URL(url),m=opt.method||'GET';
      if(p.pathname!='/rest/v1/player_profiles')throw Error('Unexpected fixture request');
      if(opt.headers.Authorization!=='Bearer fixture')throw Error('Fixture session missing');
      const kind=m==='POST'?'upload':p.searchParams.get('select').includes('save_data')?'restore':'head';
      qa.requests.push(kind);
      if(qa.fail===kind)throw new TypeError('Deneme bağlantısı kesildi');
      const row=JSON.parse(localStorage.fixtureCloud||'null');
      if(m==='POST'){
        const next=JSON.parse(opt.body);
        if(next.user_id!=='demo-a'||!inspectProfileRecord(next.save_data).valid)throw Error('Invalid fixture body');
        localStorage.fixtureCloud=JSON.stringify(next);return new Response(null,{status:204});
      }
      if(p.searchParams.get('user_id')!=='eq.demo-a')throw Error('Unexpected fixture owner');
      return Response.json(row?[row]:[]);
    };
  }""")
  t=c.new_page();err=[];prompts=[]
  t.on('pageerror',lambda e:err.append(str(e)))
  accept=True
  def dialog(d):
   prompts.append(d.message.splitlines()[0])
   (d.accept if accept else d.dismiss)()
  t.on('dialog',dialog);t.goto(u)
  status=t.locator('#afpCloudSaveStatus')
  backup=t.locator('#afpCloudBackup')
  restore=t.locator('#afpCloudRestore')
  def set_route(mode):t.evaluate('m=>qa.fail=m',mode)
  def snapshot():return t.evaluate("""()=>({local:JSON.parse(localStorage.arenaForgeProProfileV19),cloud:JSON.parse(localStorage.fixtureCloud||'null'),backup:JSON.parse(localStorage.arenaForgeProfileBackup||'null')})""")
  def mark(case):rows.append({'width':w,'case':case,'pass':True})
  prev=snapshot()
  set_route('head');backup.click();expect(backup).to_be_enabled();expect(status).to_contain_text('başarısız')
  assert snapshot()==prev and t.evaluate('qa.requests')==['head'];mark('head-fails-no-upload')
  set_route('upload');backup.click();expect(backup).to_be_enabled();expect(status).to_contain_text('başarısız')
  assert snapshot()==prev and t.evaluate('qa.requests.slice(-2)')==['head','upload'],(snapshot(),prev,t.evaluate('qa.requests'),status.inner_text());mark('upload-disconnect-preserves-local')
  set_route('');backup.click();expect(backup).to_be_enabled();expect(status).to_contain_text('YEDEĞİ TAMAMLANDI')
  assert snapshot()['cloud']['save_data']==prev['local'] and snapshot()['local']==prev['local'];mark('backup-after-reconnect')
  t.evaluate("""()=>{let d=JSON.parse(localStorage.fixtureCloud); d.save_data.credits=1822;d.save_data.level=11;d.level=11;d.coins=1822;localStorage.fixtureCloud=JSON.stringify(d)}""")
  prev=snapshot()
  set_route('restore');restore.click();expect(restore).to_be_enabled();expect(status).to_contain_text('başarısız')
  assert snapshot()==prev;mark('restore-disconnect-preserves-local')
  set_route('');accept=False;restore.click();expect(restore).to_be_enabled();expect(status).to_contain_text('Geri yükleme iptal edildi')
  assert snapshot()==prev;mark('restore-cancel')
  accept=True
  with t.expect_navigation(url=u,wait_until='load'):
   restore.click()
  end=snapshot()
  assert end['local']==prev['cloud']['save_data'] and end['backup']==prev['local']
  mark('restore-confirm-and-reopen-with-backup')
  assert len(prompts)==5 and not err,(prompts,err)
  c.close()
 b.close()
(out/'result.json').write_text(json.dumps({'sha256':hashlib.sha256(src).hexdigest(),'rows':rows},indent=2)+'\n')
print(f'{len(rows)}/{len(rows)} PASS')
