"""QA only: prevent stale autosync payloads and reject malformed cloud heads."""
import hashlib,sys
from pathlib import Path
BASE='1f14a626a8126fdce76da7963a6cf6f646a544be7fb35a57c0cec7f7fc4ec50b'
EDITS=[
("function sameAccount(uid){const s=getSession();return !!(!af3259ProfileWriteLocked&&localStorage.getItem('afpCloudAutoSyncV1')==='1'", "function sameAccount(uid){const s=getSession();return !!(afpCanManualProfileWrite()&&localStorage.getItem('afpCloudAutoSyncV1')==='1'"),
("async function sync(){if(af3259ProfileWriteLocked||localStorage.getItem('afpCloudAutoSyncV1')!=='1')return;", "async function sync(){if(!afpCanManualProfileWrite()||localStorage.getItem('afpCloudAutoSyncV1')!=='1')return;"),
("if(h.ok){const rows=hd.data;if(!Array.isArray(rows))throw new Error('Bulut kayıt listesi geçersiz; üzerine yazılmadı.');const c=rows[0]||null;", "if(h.ok){const rows=hd.data;if(!Array.isArray(rows)||rows.length>1||(rows.length===1&&!rows[0]))throw new Error('Bulut kayıt listesi geçersiz; üzerine yazılmadı.');const c=rows[0]||null;\n   if(c&&(!Number.isSafeInteger(c.save_revision)||c.save_revision<1||!Number.isSafeInteger(c.level)||c.level<1||!Number.isSafeInteger(c.coins)||c.coins<0))throw new Error('Bulut kayıt özeti geçersiz; üzerine yazılmadı.');"),
(" if(!sameAccount(row.user_id))return;\n let reply=(await cloudFetch", " if(!sameAccount(row.user_id))return;\n if(localStorage.getItem(PROFILE)!==raw){dirty=true;return;}\n let reply=(await cloudFetch"),
("if(reply.res.status===401){sess=await refreshSession(sess);if(!sameAccount(row.user_id))return;reply=", "if(reply.res.status===401){sess=await refreshSession(sess);if(!sameAccount(row.user_id))return;if(localStorage.getItem(PROFILE)!==raw){dirty=true;return;}reply=")]
def apply(raw):
 assert hashlib.sha256(raw).hexdigest()==BASE
 s=raw.decode('utf8')
 for a,b in EDITS:
  assert s.count(a)==1 and b not in s,a[:80]
  s=s.replace(a,b)
 r=s
 for a,b in reversed(EDITS):
  assert r.count(b)==1
  r=r.replace(b,a)
 assert r.encode()==raw
 return s.encode()
if __name__=='__main__':
 x=apply(Path(sys.argv[1]).read_bytes());p=Path(sys.argv[2]);assert not p.exists();p.write_bytes(x);print(len(x),hashlib.sha256(x).hexdigest())
