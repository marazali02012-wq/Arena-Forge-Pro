"""Read actionable coordinates from the offline Android UI hierarchy."""
import re
import sys
import unicodedata
import xml.etree.ElementTree as E

def norm(s):
    s = s.casefold().replace('ı','i').replace('\ufe0f','').replace('\ufe0e','')
    return ' '.join(''.join(c for c in unicodedata.normalize('NFKD',s) if not unicodedata.combining(c)).split())

def bounds(n):
    b=tuple(map(int,re.findall(r'-?\d+',n.get('bounds',''))))
    return b if len(b)==4 and b[2]>b[0] and b[3]>b[1] else None

def choose(mode, tree):
    patterns={'start':r'^al ve savasa basla$','arena':r'^arena$','battle':r'^(⚔\s*)?savas$',
              'deck-start':r'^(⚔\s*)?savasa basla$','continue':r'^devam\s*[»›>]*$'}
    nodes=list(tree.iter('node'))
    roots=[bounds(n) for n in nodes if n.get('class')=='android.webkit.WebView' and bounds(n)]
    if not roots:return None
    ox,oy,ox2,oy2=max(roots,key=lambda b:(b[2]-b[0])*(b[3]-b[1]))
    w,h=ox2-ox,oy2-oy
    choices=[]
    for n in nodes:
        b=bounds(n)
        if n.get('clickable')!='true' or n.get('enabled')=='false' or not b:continue
        x,y,X,Y=b
        if not (ox<=x<X<=ox2 and oy<=y<Y<=oy2):continue
        labs=(norm(n.get('text','')),norm(n.get('content-desc','')))
        if not any(re.fullmatch(patterns[mode],s) for s in labs):continue
        mx,my=(x+X)//2,(y+Y)//2
        # ARENA is both a scrolling mode card and the real centered bottom navigation.
        # The archived native hierarchy verifies the bottom button; no blind coordinate taps.
        if mode=='arena' and not (n.get('class')=='android.widget.Button' and ox+.3*w<=mx<=ox+.7*w and my>=oy+.84*h):
            continue
        choices.append(((X-x)*(Y-y),mx,my))
    if not choices:return None
    _,x,y=min(choices)
    return x,y

if __name__=='__main__':
    mode,path=sys.argv[1:]
    point=choose(mode,E.parse(path))
    if not point:sys.exit(1)
    print(*point)
