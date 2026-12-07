from pathlib import Path
from subprocess import check_output
from collections import Counter
import csv,json,re
cwd='meta.git'
def g(*args): return check_output(['git','--no-lazy-fetch',*args],cwd=cwd,text=True)
refs=dict((name[11:],sha) for name,sha in [l.split() for l in g('for-each-ref','refs/heads','--format=%(refname) %(objectname)').splitlines()])
remote=dict((name[11:],sha) for sha,name in [l.split() for l in Path('refs.tsv').read_text().splitlines()])
assert refs==remote and len(refs)>=106
base=refs['release/v316-grave-hit-candidate']
def tree(ref):
 t={}
 for l in g('ls-tree','-r',ref).splitlines():
  x,p=l.split('\t',1);mode,ty,sha=x.split()
  t[p]=sha
 return t
def kind(p):
 if '/workflows/' in p or p.startswith(('test/','tests/','qa/')):return 'test'
 if p.endswith(('.png','.webp','.fbx','.glb','.jpg','.mp4','.gif','.ogg','.wav','.svg','.webm')):return 'media'
 if p.endswith(('.html','.js','.java','.gradle','.kt','.json','.sql','.ts','.xml')):return 'source'
 return 'other'
v=tree(base); cs={}
for name,sha in refs.items():
 if sha in cs:continue
 t=tree(sha); f=set(t)|set(v);plus=sum(x not in v for x in t);minus=sum(x not in t for x in v)
 edited={p for p in f if t.get(p)!=v.get(p)}
 counts=Counter(kind(p) for p in edited)
 head=g('show','-s','--format=%s%x09%T%x09%cI',sha).rstrip().split('\t',2)
 local=g('log','-2','--format=%h %s',sha).splitlines()
 cs[sha]=[head[1],head[2],head[0],local[1] if len(local)>1 else '',len(t),plus,minus,len(edited)-plus-minus,counts['source'],counts['test'],counts['media'],t.get('v310-source/index.html',''),t.get('app/src/main/assets/www/index.html',''),t.get('yayin/web/index.html','')]
with open('DALLAR.tsv','w',encoding='utf8',newline='') as f:
 z=csv.writer(f,delimiter='\t',lineterminator='\n');z.writerow('dal head tree tarih son_komut onceki_komut dosya eklendi silindi degisti kaynak_fark test_fark gorsel_fark v310_source_html android_html yayin_web_html'.split())
 for name,sha in sorted(refs.items()):z.writerow([name,sha]+cs[sha])
print(json.dumps({'branches':len(refs),'heads':len(cs),'unique_source_html':len({v[-3:] and tuple(v[-3:]) for v in cs.values()}),'same_v316_source_blob':sum(cs[h][-3]==v.get('v310-source/index.html') for h in refs.values()),'v316_tree_entries':len(v),'default':g('symbolic-ref','--short','HEAD').strip()}))
