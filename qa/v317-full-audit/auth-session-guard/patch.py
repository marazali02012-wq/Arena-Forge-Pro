"""Protect the actual V317 session verification from delayed responses."""
import hashlib,sys
from pathlib import Path
BASE='17d59af408a1982f982f7ea31e32511f4cf7d5eb983779e14ceb86f834877d68'
PATCHES=[(
'''    const usedRt=String(session.refresh_token||'');
    const r=await rawRequest('/auth/v1/user',{method:'GET'},session.access_token);
    if(r.res.ok&&r.data&&r.data.id)return {valid:true,email:r.data.email||''};''',
'''    const usedRt=String(session.refresh_token||''),usedUid=String(session.user.id||''),usedAt=String(session.access_token||'');
    const same=()=>{syncSessionFromStorage();return !!session&&String(session.user&&session.user.id||'')===usedUid&&String(session.access_token||'')===usedAt&&String(session.refresh_token||'')===usedRt;};
    const r=await rawRequest('/auth/v1/user',{method:'GET'},usedAt);
    if(!same())return {valid:!!session,stale:true};
    if(r.res.ok&&r.data&&r.data.id){
      if(String(r.data.id)!==usedUid)return {valid:true,unverified:true};
      return {valid:true,email:r.data.email||''};
    }'''),(
'''    syncSessionFromStorage();
    if(!session||String(session.refresh_token||'')!==usedRt)return {valid:!!session,stale:true}; /* bu arada başka yerde giriş/çıkış/yenileme oldu: dokunma */
    if(ref.res.ok&&ref.data&&ref.data.access_token){saveSession(ref.data);updateStatus();return {valid:true,refreshed:true,email:(ref.data.user&&ref.data.user.email)||''};}''',
'''    if(!same())return {valid:!!session,stale:true}; /* bu arada başka yerde giriş/çıkış/yenileme oldu: dokunma */
    if(ref.res.ok&&ref.data&&ref.data.access_token){
      if(!ref.data.user||String(ref.data.user.id||'')!==usedUid)return {valid:true,unverified:true};
      saveSession(ref.data);updateStatus();return {valid:true,refreshed:true,email:(ref.data.user&&ref.data.user.email)||''};
    }''')]
def apply(raw):
    assert hashlib.sha256(raw).hexdigest()==BASE
    out=raw
    for a,b in PATCHES:
        a,b=a.encode(),b.encode();assert out.count(a)==1;out=out.replace(a,b,1)
    rev=out
    for a,b in reversed(PATCHES):
        a,b=a.encode(),b.encode();assert rev.count(b)==1;rev=rev.replace(b,a,1)
    assert rev==raw
    return out
if __name__=='__main__':
    src,dst=map(Path,sys.argv[1:]);assert not dst.exists();out=apply(src.read_bytes());dst.write_bytes(out);print(hashlib.sha256(out).hexdigest())
