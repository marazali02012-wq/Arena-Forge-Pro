#!/usr/bin/env python3
"""A reversible, Android-only escape from an external OAuth attempt without a callback."""
from pathlib import Path
import hashlib,sys
src,dst=map(Path,sys.argv[1:3]);before=src.read_bytes();out=before
assert hashlib.sha256(before).hexdigest()=='e36c50b0072e2c0b94e6e6b8bc9df9641db2336c2aed5db17d8ee756909ce092'
assert not dst.exists() and src.resolve()!=dst.resolve()
changes=[]
def add(a,b):
 changes.append((a.encode(),b.encode()))
add(" if(location.hostname==='appassets.androidplatform.net'&&bGoogle){",
""" var bGoogleCancel=null;
 if(location.hostname==='appassets.androidplatform.net'&&bGoogle){""")
add("  sideR.appendChild(privacy);",
"""  bGoogleCancel=document.createElement('button');
  bGoogleCancel.type='button';bGoogleCancel.className='alt';bGoogleCancel.dataset.act='cancel-google';
  bGoogleCancel.textContent=LANG==='en'?'Cancel Google sign-in':'Google girişini iptal et';
  bGoogleCancel.hidden=true;bGoogleCancel.style.setProperty('display','none','important');
  bGoogleCancel.addEventListener('click',function(){
   if(!window.AFPGoogleOAuth?.cancelNative?.())return;
   setBusy(false);render('form');setMsg(LANG==='en'?'Google sign-in cancelled.':'Google girişi iptal edildi.','info');
  });
  sideR.appendChild(bGoogleCancel);
  sideR.appendChild(privacy);""")
add(" function setBusy(b){busy=b;wrap.classList.toggle('busy',b);",
""" function setBusy(b){busy=b;
  if(!b&&bGoogleCancel){bGoogleCancel.hidden=true;bGoogleCancel.style.setProperty('display','none','important');}
  wrap.classList.toggle('busy',b);""")
add("   Promise.resolve(window.AFPGoogleOAuth.start()).catch(function(e){if(leaving)return;setBusy(false);setMsg(String(e&&e.message||e),'err');});",
"""   Promise.resolve(window.AFPGoogleOAuth.start()).then(function(nativeOpened){
    if(nativeOpened===true&&busy&&!closed&&!leaving&&bGoogleCancel){bGoogleCancel.hidden=false;bGoogleCancel.style.removeProperty('display');layout();}
   }).catch(function(e){if(leaving)return;setBusy(false);setMsg(String(e&&e.message||e),'err');});""")
add("      return;\n    }\n    const redirect=new URL(location.pathname,location.origin);",
"""      return true;
    }
    const redirect=new URL(location.pathname,location.origin);""")
add("  let nativeBusy=false;\n  async function completeFromApp(link){",
"""  let nativeBusy=false;
  function cancelNative(){
    if(!bridge()||nativeBusy||!getNativePending())return false;
    try{localStorage.removeItem(NATIVE_PENDING);return true;}catch(_){return false;}
  }
  async function completeFromApp(link){""")
add("""    nativeBusy=true;const pending=getNativePending();
    const code=u.searchParams.get('code'),err=u.searchParams.get('error')||u.searchParams.get('error_code'),tx=u.searchParams.get('afp_tx');
    try{
      if(!pending||!pending.tx||pending.tx!==tx||pending.origin!==back||Date.now()-pending.created>600000||Date.now()<pending.created-60000)""",
"""    const pending=getNativePending();
    const code=u.searchParams.get('code'),err=u.searchParams.get('error')||u.searchParams.get('error_code'),tx=u.searchParams.get('afp_tx');
    // A callback from a cancelled/older attempt must not clear a newer one.
    if(!pending||!pending.tx||pending.tx!==tx||pending.origin!==back)return false;
    nativeBusy=true;
    try{
      if(Date.now()-pending.created>600000||Date.now()<pending.created-60000)""")
add("window.AFPGoogleOAuth=Object.freeze({start,complete,completeFromApp});","window.AFPGoogleOAuth=Object.freeze({start,complete,completeFromApp,cancelNative});")
for a,b in changes:
 assert out.count(a)==1,a
 out=out.replace(a,b,1)
check=out
for a,b in reversed(changes):
 assert check.count(b)==1
 check=check.replace(b,a,1)
assert check==before
with dst.open('xb') as f:f.write(out)
print(hashlib.sha256(out).hexdigest())
