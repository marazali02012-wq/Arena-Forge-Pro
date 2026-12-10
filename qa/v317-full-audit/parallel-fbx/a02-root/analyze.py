from pathlib import Path
import hashlib,json,sys
before,archive,output=map(Path,sys.argv[1:4]); j=json.loads((before/'trace.json').read_bytes())
assert j['sha']=='c5c6bc98499926379536bb054fef7d755637fdf150f8ad5eae96e6d9accafd49'
archive=archive.read_bytes()
assert hashlib.sha256(archive).hexdigest()=='5584f85da7be86bf1707088f662d1987943588a76b5f93dd33ac52c43d083dc6'
assert {k:len(v) for k,v in json.loads(archive).items()}=={'root':121,'strike':41}
rows={}
for k,r in j['rows'].items():
  case=k.rsplit('-',1)[1]
  assert all(t['portal']==[39819,39819] and not t['attacks'] and t['ally'][1]==3000 and not t['ally'][3] for t in r),k
  assert all(all(v[1]==3000 for v in t['vs']) for t in r),k
  expected={'cap':[702,703,704,705],'immune':[703,704,705],'overlap':[702,703,704,705],'miss':[]}[case]
  valid=[(i,t,[v for v in t['vs'] if v[4]>t['t']]) for i,t in enumerate(r) if any(v[4]>t['t'] for v in t['vs'])]
  impact=[(i,t,m) for i,t in enumerate(r) for m in t['marks'] if m['from']==4]
  assert (valid[0][0] if valid else None)==(impact[0][0] if impact else None),k
  if expected:
    i,t,roots=valid[0]
    assert [v[0] for v in roots]==expected,(k,roots)
    assert all(abs(v[4]-t['t']-1.2)<1e-8 for v in roots)
    assert len([m for i,t,m in impact if i==valid[0][0]])==len(expected)
  else:
    assert not impact and not valid,k
  assert any(m['from']==0 for t in r for m in t['marks']),k
  # Link exact f.x0 to original rooted UID at the application tick; no inference from proximity.
  targets={v[2]:v[0] for v in valid[0][2]} if valid else {}
  disagreements=[(i,m['uid'],targets[m['x']]) for i,t,m in impact if m['x'] in targets and m['uid'] is not None and m['uid']!=targets[m['x']]]
  poses=[p for t in r for p in t['poses'] if p['shear'] is not None and abs(p['shear'])>1e-5]
  rows[k]={'roots':expected,'actual_effects_first_tick':impact[0][0] if impact else None,
           'body_pose_frames_nonzero':len(poses),'foreign_target_frames':len(disagreements),'first_foreign_target':disagreements[:1]}
output.write_text(json.dumps({'source':j['sha'],'archived_keys':162,'cases':rows},indent=2,ensure_ascii=False)+'\n')
print(len(rows),'cases',sum(x['foreign_target_frames'] for x in rows.values()),'foreign-attachment frames')
