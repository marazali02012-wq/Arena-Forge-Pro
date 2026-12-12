"""Reconcile existing atlas and runtime rig routing; no animation is asserted."""
import argparse, hashlib, json, math
from pathlib import Path

PIN='d47d0712bc03cea9b444bca08b0cf5f73362c9354a095b83a5c0df52d84bb39b'
FOCUS=('afn_gece_yirticisi','afn_kok_titani','afn_toprak_yarici','afn_kehribar_sovalye',
 'afn_sicrayan_kocbasi','af37_ates_elementali','af37_buz_elementali','afn_zincir_kiran',
 'afn_kirik_kuklaci','afn_kirik_saat_efendisi','afn_donuk_mizrakci','afn_kapi_ustasi',
 'af37_iskelet_savasci','af37_iskelet_kalkanli','af37_tas_devi','af37_orman_ruhu')
def finite(obj):
 if isinstance(obj,list):return all(finite(x) for x in obj)
 if isinstance(obj,dict):return all(finite(x) for x in obj.values())
 if isinstance(obj,(float,int)):return math.isfinite(obj)
 return obj is None or isinstance(obj,str)
p=argparse.ArgumentParser(description=__doc__)
for name in ('html','audit','out'):p.add_argument(name,type=Path)
a=p.parse_args()
raw=a.html.read_bytes()
assert hashlib.sha256(raw).hexdigest()==PIN
report=json.loads(a.audit.read_text())
assert report['source_sha256']==PIN
def data(marker):
 start=raw.index(marker)+len(marker)
 # JSON literals here occupy exactly one source line.
 return json.JSONDecoder().raw_decode(raw[start:raw.index(b'\n',start)].decode())[0]
rigs=data(b'const afBulkRig=')
roster=set(data(b'const AF59_SELECTED_IDS=Object.freeze('))
atlas=set(report['covered_ids'])
assert len(roster)==59 and set(rigs)<=roster and atlas<=roster
assert finite(rigs) and len({row['m'] for row in rigs.values()})==len(rigs)
groups=report['records']
rows={}
for i,id in enumerate(FOCUS,1):
 rs=[r for r in groups if r['id']==id]
 r=rigs.get(id,{})
 rows[f'A{i:02}']={'id':id,'atlas_frames':sum(len(g['frames']) for g in rs),
   'flags':[[g['route'],g['state'],f['atlas_frame'],f['flags']] for g in rs for f in g['frames'] if f['flags']],
   'rig':r.get('model'),'rig_normal':len(r.get('normal',[])),
   'rig_special':len(r.get('special',{}).get('keys',[])),
   'rig_phase_clips_frames':[len(clip) for clip in r.get('phaseClips',[])],
   'visual_accepted':False}
out={'source_sha256':PIN,'atlas':len(atlas),'rig_objects':len(rigs),
    'union':len(atlas|set(rigs)),'neither':sorted(roster-atlas-set(rigs)),
    'A01_A16':rows,'A10_distinct_effect':'Altın Nöbet = af37_altin_muhafiz; not Kırık Saat Efendisi',
    'rig_cache':'existing afBulkAtlasImages per-ID image Map; af318 skin/texture WeakMaps. No churn, hit rate or memory inferred.',
    'scope':'source and atlas-only; archive/pose data is not all 59 runtime FBX acceptance'}
a.out.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print('atlas',len(atlas),'rig',len(rigs),'union',out['union'],'neither',out['neither'])
