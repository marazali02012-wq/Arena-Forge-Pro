"""Constrain direct hand portraits for pre-inset Android WebView; do not replace artwork."""
from pathlib import Path
import hashlib, sys

SOURCE='1f422eaca8033a59f7fcd5c8632d0110d4acd091fde3580c7fb80e6aa5353dd2'
MARK="    // v3.78.19: only the in-battle hand card owns drag input."
RULE="""    // Keep intrinsic-size WebP inside its card even in older Android WebView.
    const handPortrait=[...b.children].find(x=>x.tagName==='IMG'||x.classList.contains('af215-group-art'));
    if(handPortrait){
      const fit={position:'absolute',top:'0',left:'0',right:'auto',bottom:'auto',
        width:'100%',height:'100%','min-width':'0','min-height':'0','max-width':'100%','max-height':'100%',
        transform:'none','object-fit':'contain','object-position':'center center'};
      for(const name in fit)handPortrait.style.setProperty(name,fit[name],'important');
      if(handPortrait.classList.contains('af215-group-art')){
        handPortrait.style.setProperty('background-size','contain','important');
        handPortrait.style.setProperty('background-position','center','important');
      }
    }
"""
def apply(raw):
    target=MARK.encode()
    assert raw.count(target)==1, 'battle portrait anchor is not unique'
    patch=RULE.encode()
    assert not raw.count(patch), 'patch already present'
    return raw.replace(target,patch+target,1)
def main():
    src,dst=map(Path,sys.argv[1:3])
    raw=src.read_bytes()
    assert hashlib.sha256(raw).hexdigest()==SOURCE,'wrong source digest'
    data=apply(raw)
    with dst.open('xb') as h:h.write(data)
    print(hashlib.sha256(data).hexdigest())
if __name__=='__main__':main()
