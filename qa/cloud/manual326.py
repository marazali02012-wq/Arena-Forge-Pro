"""QA-only manual cloud operation snapshot fence."""
from pathlib import Path
import hashlib,sys
BASE='86750895a6fd170ccb975f49d51892498d02ffe15a30316f7f35147971917207'
EDITS=[
('async function request(path,options,needsAuth,allowRefresh){','async function request(path,options,needsAuth,allowRefresh,beforeSend){'),
('    let result=await rawRequest(path,options,tok);','    if(beforeSend)beforeSend();\n    let result=await rawRequest(path,options,tok);'),
('if(ref.res.ok&&ref.data&&ref.data.access_token){saveSession(ref.data);result=await rawRequest(path,options,session.access_token);}', 'if(ref.res.ok&&ref.data&&ref.data.access_token){saveSession(ref.data);if(beforeSend)beforeSend();result=await rawRequest(path,options,session.access_token);}'),
('    const p=currentProfile();\n    let nick=', '''    const p=currentProfile();
    const backupRaw=localStorage.getItem(PROFILE_KEY);
    function verifyBackup(){
      requireSameUid(loginUid);
      if(!afpCanManualProfileWrite()||localOwner()!==priorOwner||localStorage.getItem(PROFILE_KEY)!==backupRaw)throw new Error('Yerel kayıt değişti; güncel kayıtla yeniden yedekle.');
    }
    let nick='''),
("    requireSameUid(loginUid);\n    if(!afpCanManualProfileWrite())throw new Error('Hesap kaydı korumada; önce yenile.');\n    /* Make an independent copy", "    verifyBackup();\n    /* Make an independent copy"),
("body:JSON.stringify({p_row:row,p_expected:expected})},true);if(savedRevision", "body:JSON.stringify({p_row:row,p_expected:expected})},true,undefined,verifyBackup);if(savedRevision"),
("    setStatus('Bulut yedeği aranıyor…');", "    const restoreRaw=localStorage.getItem(PROFILE_KEY),restoreOwner=localOwner();\n    setStatus('Bulut yedeği aranıyor…');"),
("    const priorOwner=localOwner();\n    const local=localStorage.getItem(PROFILE_KEY);\n    af3259ProfileWriteLocked=true;", "    const priorOwner=localOwner();\n    const local=localStorage.getItem(PROFILE_KEY);\n    if(local!==restoreRaw||priorOwner!==restoreOwner)throw new Error('Yerel kayıt değişti; geri yüklemeyi yeniden başlat.');\n    af3259ProfileWriteLocked=true;")]
def apply(raw):
 assert hashlib.sha256(raw).hexdigest()==BASE
 s=raw.decode()
 for a,b in EDITS:
  assert s.count(a)==1 and b not in s,a[:90]
  s=s.replace(a,b)
 r=s
 for a,b in reversed(EDITS):
  assert r.count(b)==1
  r=r.replace(b,a)
 assert r.encode()==raw
 return s.encode()
if __name__=='__main__':
 x=apply(Path(sys.argv[1]).read_bytes());p=Path(sys.argv[2]);assert not p.exists();p.write_bytes(x);print(len(x),hashlib.sha256(x).hexdigest())
