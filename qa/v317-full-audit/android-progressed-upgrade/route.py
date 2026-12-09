"""Choose an ADB touch only from one observed Android accessibility snapshot."""
import re
import sys
import unicodedata
import xml.etree.ElementTree as ET

def norm(s):
    return ' '.join(''.join(c for c in unicodedata.normalize('NFKD', s.casefold().replace('ı','i'))
                           if not unicodedata.combining(c)).split())

def choose(root, stage):
    labels=[]; buttons=[]
    for n in root.iter('node'):
        p=list(map(int,re.findall(r'-?\d+',n.get('bounds',''))))
        if len(p)!=4 or p[0]<0 or p[1]<0 or p[2]<=p[0] or p[3]<=p[1]: continue
        for key in ('text','content-desc'):
            label=norm(n.get(key,''))
            if not label: continue
            labels.append(label)
            if n.get('clickable')=='true' and n.get('enabled','true')=='true':
                buttons.append((label, p))
    def point(pattern):
        choices={(a,b,c,d) for s,(a,b,c,d) in buttons if re.fullmatch(pattern,s)}
        if len(choices)!=1: return None
        a,b,c,d=choices.pop()
        return (a+c)//2,(b+d)//2
    gift=point(r'al ve savasa basla')
    if stage=='entry':
        return ('start',*gift) if gift else None
    if gift:
        return ('unexpected-gift',*gift)
    if any(re.search(r'ilk savas\s*[·:]\s*1/2',s) or 'mavi kutudaki koridora' in s for s in labels):
        # V316 exact laneZone center (x=.27W y=.485H). Detect accessible card or guard
        # measured 800x360 first slot center with the actual visible step-1 prompt.
        if stage!='battle':return None
        card=point(r'alize bicakli(?:\s*·.*)?')
        x,y=card if card and card[1]>=295 else (181,321)
        return 'drag',x,y,216,175
    if any(re.search(r'ilk savas\s*[·:]\s*2/2',s) or 'portalini yikmasini izle' in s for s in labels):
        return ('deployed',)
    if any(s in ('zafer','kazandin','zafer kazandin') or s.startswith('zafer ·') for s in labels):
        p=point(r'devam\s*[»›>]*')
        if p: return ('continue',*p)
        return ('victory-no-continue',)
    return None

if __name__=='__main__':
    result=choose(ET.parse(sys.argv[2]).getroot(),sys.argv[1])
    if result is None: sys.exit(1)
    print(*result)
