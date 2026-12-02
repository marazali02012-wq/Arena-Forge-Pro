#!/usr/bin/env python3
"""Candidate only: scoped home viewport compatibility for clean v310 HTML.
Never modifies an input file in place; does not change battle or mode panels.
"""
import argparse
import hashlib
import json
from pathlib import Path

BASE = '55f662ff871679bac50d3610d8572d3c12af74641b53123b4522e9b97df2e80e'
MARK = '/* AF310_CLEAN_HOME_COMPAT */'
HELPER = r'''/* AF310_CLEAN_HOME_COMPAT */
 const af310HomeCSS=(css,cap)=>{
   if(cap.inset&&cap.container&&cap.dynamic)return css;
   // The sole query container in this stylesheet is the full-screen .frame.
   // Keep URL payloads and safe-area variable names unchanged.
   return css.split(/(url\([^)]*\))/gi).map((part,i)=>{
     if(i%2)return part;
     if(!cap.container)part=part.replace(/(-?(?:\d+(?:\.\d+)?|\.\d+))cq([wh])\b/g,'$1v$2');
     if(!cap.dynamic)part=part.replace(/(-?(?:\d+(?:\.\d+)?|\.\d+))dvh\b/g,'$1vh');
     if(!cap.inset)part=part.replace(/([;{])(\s*)inset\s*:\s*([^;}]+)/g,(all,boundary,ws,value)=>{
       const tokens=value.trim().match(/[^\s(]+\([^)]*\)|[^\s]+/g)||[];
       if(tokens.length<1||tokens.length>4)throw Error('AF310 invalid home inset');
       const [t,r=t,b=t,l=r]=tokens;
       return boundary+ws+'top:'+t+';right:'+r+';bottom:'+b+';left:'+l;
     });
     return part;
   }).join('');
 };
 '''


def once(text, old, new):
    if text.count(old) != 1:
        raise ValueError('missing or duplicate scoped anchor: '+old[:80])
    return text.replace(old,new,1)


def patch(raw):
    if hashlib.sha256(raw).hexdigest()!=BASE:
        raise ValueError('not exact verified clean v310 base')
    s=raw.decode('utf-8')
    a=s.index('<style id="af207-home-isolation">'); b=s.index('</style>',a)
    outer=once(s[a:b], '#af207Mount{position:absolute;inset:0;overflow:hidden}', '#af207Mount{position:absolute;top:0;right:0;bottom:0;left:0;inset:0;overflow:hidden}')
    s=s[:a]+outer+s[b:]
    a=s.index('<script id="af207-home-ui">'); b=s.index('</script>',a)
    home=s[a:b]
    pos=home.index('const styleText=')+len('const styleText=')
    css,_=json.JSONDecoder().raw_decode(home[pos:])
    if css.count('container-type: size')!=1 or '.frame {\n  --x: 1cqw;\n  --y: 1cqh;\n  container-type: size;' not in css:
        raise ValueError('unexpected query container; refuse viewport fallback')
    home=once(home,"root.innerHTML='<style>'+styleText+'</style>",HELPER+"root.innerHTML='<style>'+af310HomeCSS(styleText,{inset:CSS.supports('inset','0'),container:CSS.supports('container-type','size')&&CSS.supports('width','1cqw')&&CSS.supports('height','1cqh'),dynamic:CSS.supports('height','1dvh')})+'</style>")
    home=once(home,'Object.hasOwn(sections,key)','Object.prototype.hasOwnProperty.call(sections,key)')
    return (s[:a]+home+s[b:]).encode('utf-8')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path)
    p.add_argument('output',type=Path)
    a=p.parse_args()
    if a.source.resolve()==a.output.resolve():p.error('candidate output must be separate')
    a.output.write_bytes(patch(a.source.read_bytes()))
