#!/usr/bin/env python3
"""Read and classify the configured public pages; never submit a deletion request."""
import hashlib,json
from html.parser import HTMLParser
from urllib.request import urlopen
BASE='https://arena-forge-pro-yasal.netlify.app/'
class Page(HTMLParser):
 def __init__(self):super().__init__();self.links=[];self.forms=[]
 def handle_starttag(self,t,a):
  a=dict(a)
  if t=='a' and a.get('href'):self.links.append(a['href'])
  if t=='form':self.forms.append(a.get('action',''))
rows=[]
for name in ('gizlilik.html','hesap-silme.html'):
 with urlopen(BASE+name,timeout=15) as r:
  raw=r.read();p=Page();p.feed(raw.decode('utf-8'))
  rows.append({'url':r.geturl(),'status':r.status,'sha256':hashlib.sha256(raw).hexdigest(),
    'links_public_issue':any('github.com/marazali02012-wq/Arena-Forge-Pro/issues/new' in s for s in p.links),
    'direct_email_link':any(s.lower().startswith('mailto:') for s in p.links),'embedded_form_present':bool(p.forms)})
assert all(r['status']==200 for r in rows)
print(json.dumps(rows,indent=2))
