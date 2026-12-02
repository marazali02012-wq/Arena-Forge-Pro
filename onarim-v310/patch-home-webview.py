#!/usr/bin/env python3
"""Scoped AF207 legacy WebView candidate; never change battle or spell HUD."""
import argparse
from pathlib import Path

MARK = '/* AF310_HOME_WEBVIEW_COMPAT */'
COMPAT = r'''/* AF310_HOME_WEBVIEW_COMPAT */
 const homeStyleCompat=(css,supports)=>{
  const inset=supports('inset','0');
  const cq=supports('container-type','size')&&supports('width','1cqw')&&supports('height','1cqh');
  const dv=supports('height','1dvh');
  if(inset&&cq&&dv)return css;
  // Never mutate the embedded artwork URLs. The current AF207 stylesheet has
  // a fullscreen container, so vw/vh are the legacy equivalents there only.
  return css.split(/(url\([^)]*\))/gi).map((part,i)=>{
   if(i%2)return part;
   if(!cq)part=part.replace(/(\d)cqw\b/g,'$1vw').replace(/(\d)cqh\b/g,'$1vh');
   if(!dv)part=part.replace(/(\d)dvh\b/g,'$1vh');
   if(!inset)part=part.replace(/(^|[;{])(\s*)inset\s*:\s*([^;}]+)/g,(all,prefix,space,value)=>{
    const a=value.trim().match(/(?:[^\s(]+\([^)]*\)|[^\s]+)/g)||[];
    if(a.length<1||a.length>4)throw Error('AF207 unsupported inset: '+value);
    const [t,r=t,b=t,l=r]=a;
    return prefix+space+'top:'+t+';right:'+r+';bottom:'+b+';left:'+l;
   });
   return part;
  }).join('');
 };
 '''

def once(s, old, new):
    if s.count(old) != 1:
        raise ValueError('unique anchor required: '+old[:100])
    return s.replace(old, new, 1)


def patch(s):
    if MARK in s:
        raise ValueError('already patched')
    a=s.index('<style id="af207-home-isolation">')
    b=s.index('</style>',a)+len('</style>')
    outer=once(s[a:b], '#af207Mount{position:absolute;inset:0;overflow:hidden}',
               '#af207Mount{position:absolute;top:0;right:0;bottom:0;left:0;inset:0;overflow:hidden}')
    s=s[:a]+outer+s[b:]
    a=s.index('<script id="af207-home-ui">')
    b=s.index('</script>',a)+len('</script>')
    home=s[a:b]
    home=once(home, "root.innerHTML='<style>'+styleText+'</style>",
              COMPAT+"root.innerHTML='<style>'+homeStyleCompat(styleText,(p,v)=>CSS.supports(p,v))+'</style>")
    home=once(home,'Object.hasOwn(sections,key)','Object.prototype.hasOwnProperty.call(sections,key)')
    return s[:a]+home+s[b:]

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path)
    p.add_argument('output',type=Path)
    a=p.parse_args()
    a.output.write_bytes(patch(a.source.read_bytes().decode('utf-8')).encode('utf-8'))
