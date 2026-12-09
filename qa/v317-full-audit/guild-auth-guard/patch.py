import hashlib,sys
from pathlib import Path
BASE='2ca5562d8f7bfb1267ef8dd1e0679f8030b6b09a424deb68c19b9d4c0dd08eac'
def apply(raw):
 assert hashlib.sha256(raw).hexdigest()==BASE
 old=b"const usedRt=String(session.refresh_token),oldUser=session.user||null;"
 new=b"const usedRt=String(session.refresh_token),oldUser=session.user||null,usedAt=String(session.access_token||''),usedUid=String(oldUser&&oldUser.id||'');"
 assert raw.count(old)==1
 out=raw.replace(old,new,1)
 old=b"if(!session||String(session.refresh_token||'')!==usedRt)return {ok:!!session,refreshed:false,stale:true};"
 new=b"if(!session||String(session.refresh_token||'')!==usedRt||String(session.access_token||'')!==usedAt||String(session.user&&session.user.id||'')!==usedUid)return {ok:!!session,refreshed:false,stale:true};"
 assert out.count(old)==1;out=out.replace(old,new,1)
 old=b"if(ref.res.ok&&ref.data&&ref.data.access_token){if(!ref.data.user&&oldUser)ref.data.user=oldUser;saveSession(ref.data);return {ok:true,refreshed:true};}"
 new=b"if(ref.res.ok&&ref.data&&ref.data.access_token){if(!ref.data.user&&oldUser)ref.data.user=oldUser;if(!usedUid||String(ref.data.user&&ref.data.user.id||'')!==usedUid)return {ok:false,refreshed:false};saveSession(ref.data);return {ok:true,refreshed:true};}"
 assert out.count(old)==1;out=out.replace(old,new,1)
 start=out.index(b' async function token(){try{const A=window.AFPCloudAuth');end=out.index(b'\n async function api(path,method=',start)
 repl=''' async function token(){
  readSession();const uid=String(session&&session.user&&session.user.id||'');
  if(!uid)throw new Error('Lonca ve ortak etkinlikler için önce oyundaki hesabına giriş yap.');
  const A=window.AFPCloudAuth;
  if(!A||typeof A.ensureFresh!=='function')throw new Error('Hesap oturumu doğrulanamadı.');
  const r=await A.ensureFresh(60);readSession();
  if(String(session&&session.user&&session.user.id||'')!==uid)throw new Error('Hesap değişti; eski lonca isteği iptal edildi.');
  if(r&&r.ok&&session&&session.access_token)return session.access_token;
  throw new Error('Hesap oturumu doğrulanamadı. İnternet bağlantını kontrol et.');
 }'''.encode()
 return out[:start]+repl+out[end:]
if __name__=='__main__':
 src,dst=map(Path,sys.argv[1:]);assert not dst.exists();out=apply(src.read_bytes());dst.write_bytes(out);print(hashlib.sha256(out).hexdigest())
