"""Bound the complete auth/delete HTTP response without changing gameplay."""
import hashlib,sys
from pathlib import Path
BASE='8ab9a46be3ffccbc6dfd37722615e394261fc040514dbc74e58a2369b30ae7bd'
OLD="""    let res;
    try{res=await fetch(SB_URL+path,Object.assign({},options||{},{headers},ctl?{signal:ctl.signal}:{}));}
    catch(e){if(ctl&&ctl.signal.aborted){const x=new Error('Sunucu 20 saniyede yanıt vermedi.');x.name='TimeoutError';throw x;}throw e;}
    finally{if(tm)clearTimeout(tm);}
    let data=null;try{data=await res.json();}catch(_){ }
    return {res,data};"""
NEW="""    let res,data=null;
    try{
      res=await fetch(SB_URL+path,Object.assign({},options||{},{headers},ctl?{signal:ctl.signal}:{}));
      try{data=await res.json();}catch(e){if(ctl&&ctl.signal.aborted)throw e;}
      return {res,data};
    }catch(e){if(ctl&&ctl.signal.aborted){const x=new Error('Sunucu 20 saniyede yanıt vermedi.');x.name='TimeoutError';throw x;}throw e;}
    finally{if(tm)clearTimeout(tm);}"""
def apply(raw):
    assert hashlib.sha256(raw).hexdigest()==BASE
    a,b=OLD.encode(),NEW.encode();assert raw.count(a)==1
    out=raw.replace(a,b,1);assert out.count(b)==1 and out.replace(b,a,1)==raw
    return out
if __name__=='__main__':
    src,dst=map(Path,sys.argv[1:]);assert not dst.exists();raw=apply(src.read_bytes());dst.write_bytes(raw);print(hashlib.sha256(raw).hexdigest())
