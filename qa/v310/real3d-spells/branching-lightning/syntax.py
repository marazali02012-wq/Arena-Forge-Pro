from html.parser import HTMLParser
import subprocess,sys,tempfile
class Scripts(HTMLParser):
 def __init__(self):super().__init__(convert_charrefs=False);self.ok=False;self.buf=[];self.scripts=[]
 def handle_starttag(self,t,attrs):
  if t=='script':
   a=dict(attrs);self.ok='src' not in a and a.get('type','') in ('','text/javascript','application/javascript');self.buf=[]
 def handle_data(self,d):
  if self.ok:self.buf.append(d)
 def handle_endtag(self,t):
  if t=='script' and self.ok:self.scripts.append(''.join(self.buf));self.ok=False
for fn in sys.argv[1:]:
 p=Scripts();p.feed(open(fn,encoding='utf-8').read())
 for j,s in enumerate(p.scripts):
  with tempfile.NamedTemporaryFile(suffix='.js',mode='w') as t:
   t.write(s);t.flush();subprocess.run(['node','--check',t.name],check=True)
 print(fn,len(p.scripts))
