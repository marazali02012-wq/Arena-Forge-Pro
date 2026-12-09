#!/usr/bin/env python3
"""Read-only OCR guard for the first tutorial button on an Android screenshot."""
import re, subprocess, sys, unicodedata
from PIL import Image, ImageOps

def normalize(text):
    text=unicodedata.normalize('NFKD',text.upper().replace('ı','I'))
    return re.sub('[^A-Z0-9]+',' ',''.join(c for c in text if not unicodedata.combining(c))).strip()

def match(text):
    return bool(re.search(r'\bAL VE SAVASA BASLA\b',normalize(text)))

def capture_text(path,x,y):
    img=Image.open(path).convert('L')
    if not (105<=x<img.width-105 and 25<=y<img.height-25):
        raise ValueError('coordinate outside supported recorded crop')
    raw=ImageOps.autocontrast(img.crop((x-105,y-24,x+105,y+24))).resize((840,192))
    import io
    buf=io.BytesIO()
    raw.save(buf,format='PNG')
    for lang in ('tur','eng'):
        result=subprocess.run(['tesseract','stdin','stdout','--psm','7','-l',lang],
                              input=buf.getvalue(),capture_output=True,timeout=12)
        if result.returncode==0:
            yield result.stdout.decode('utf-8',errors='replace').strip()

if __name__=='__main__':
    names=list(capture_text(sys.argv[1],int(sys.argv[2]),int(sys.argv[3])))
    print(' | '.join(map(normalize,names)))
    raise SystemExit(0 if any(map(match,names)) else 1)
