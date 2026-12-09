"""Distinguish the visible first-minion gift from nodes underneath it."""
import re
import sys
import unicodedata
import xml.etree.ElementTree as ET

def normalized(s):
    return ''.join(c for c in unicodedata.normalize('NFKD',s.casefold().replace('ı','i')) if not unicodedata.combining(c))

def load(path):
    rows=[]
    for node in ET.parse(path).iter('node'):
        bounds=tuple(map(int,re.findall(r'-?\d+',node.get('bounds',''))))
        if len(bounds)!=4 or bounds[2]<=bounds[0] or bounds[3]<=bounds[1]:
            continue
        label=normalized(' '.join((node.get('text',''),node.get('content-desc','')))).strip()
        if label:
            rows.append((label,node.get('clickable')=='true',bounds))
    return rows

def classify(rows):
    labels=' '.join(label for label,_,_ in rows)
    if any(x in labels for x in ("oyun acilamadi","oyun dosyalari yukleniyor","ana us hazirlaniyor","isn't responding")):
        return 'blocked',None
    for label,click,bounds in rows:
        if click and label.startswith('al ve savasa basla'):
            x,y,X,Y=bounds
            return 'gift',((x+X)//2,(y+Y)//2)
    # Gift overlay must win over the accessibility nodes of the base underneath.
    if 'ucretsiz minyon' in labels:
        return 'gift-inactive',None
    if re.search(r'(minyonunu|kartini|alize.{0,25})[^.]{0,100}yerlestir|yerlestir[^.]{0,40}(minyon|koridor)',labels):
        return 'training',None
    if 'desteler' in labels and ('arena' in labels or 'gunluk gorevler' in labels) and 'sifremi unuttum' not in labels:
        return 'home',None
    return 'unknown',None

def main():
    status,point=classify(load(sys.argv[1]))
    if len(sys.argv)>2:
        assert status==sys.argv[2],status
    if point:print(status,*point)
    else:print(status)

if __name__=='__main__':main()
