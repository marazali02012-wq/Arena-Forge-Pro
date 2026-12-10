#!/usr/bin/env python3
"""Compose four independent Phase28 patches and verify each against the others.
Source-only gate; never replaces shared Phase28 or grants visual/release acceptance.
"""
import argparse,hashlib,json,subprocess,sys,tempfile
from pathlib import Path
from candidate_gate import run_candidate_gate,sha
ROOT=Path(__file__).resolve().parent
BASE='c6d1b0db05a27bb5708ed4a031a57b2329aa3764f269d197eafea76148106e2c'
PATCHES={
 'G05': [('return {top:lift*px+(candidateAtlas.anchor-b[1])*cs,muzzleX:mx,','return {top:lift*px+(candidateAtlas.anchor-b[1])*cs*(1-candidateAtlas.sink),muzzleX:mx,')],
 'G06': [
 ('function push(K,M,V,alpha,flash,cl,outline){const m=new Float32Array(M);queue.push({K,M:m,V,alpha,flash:flash||null,cl:cl||null,outline:outline||null});}', 'function push(K,M,V,alpha,flash,cl,outline,grip=false){const m=new Float32Array(M);queue.push({K,M:m,V,alpha,flash:flash||null,cl:cl||null,outline:outline||null,grip:!!grip});}'),
 ('try{draw2D(ctx,q.K,q.M,q.V,q.alpha,q.flash,q.outline,lowCanvas);drawn++;}', 'try{let parts=false;if(q.grip){try{parts=af317BowCanvas(ctx,q.K,q.M,q.V,q.alpha,q.flash,q.outline,lowCanvas);}catch(_){}}if(!parts)draw2D(ctx,q.K,q.M,q.V,q.alpha,q.flash,q.outline,lowCanvas);drawn++;}'),
 ('AF321.push(K,M,V,afGhostAlpha,flash,[st.P.cx,st.P.cy],outline);','AF321.push(K,M,V,afGhostAlpha,flash,[st.P.cx,st.P.cy],outline,!!(st.P.bulkGrip||st.P.m03Grip));')],
 'G07': [('return {top: y - y0 - top * scale, muzzleX:','return {top: y - y0 - (pawWalk ? 67/3 : top) * scale, muzzleX:')],
 'G08': [("if((gameMode==='echo'||afpGuildRun())&&u.team==='ally'&&!u.isCommander&&!u.isBarrier&&u.x>=.99)return false;", "if((gameMode==='echo'||afpGuildRun())&&u.team==='ally'&&!u.isCommander&&!u.isBarrier&&!(u.hp<=0&&af311UsesGrave(u))&&u.x>=.99)return false;")]
}
PROBES={
 'G05':('g05_sink_candidate.cjs','4599accc079a80719d9641d0da3cac36f1950f0fe8f8cf42c52447c2865a25ff',{'unchanged':1344,'selected':606,'changed':282,'complete':6,'selectionParity':240,'fallback':240}),
 'G06':('g06_grip_candidate.cjs','b655f686b303eaf6cea2b667121abd8a8dd47e62d5c888860577c21945642151',{'rigs':30,'gripSupported':1,'cases':720,'changed':4,'same':716}),
 'G07':('g07_hud_verify.cjs','b2dc8dad33ad775d33ee13e49c63562cf14dc1cfccdc580df23497278fd1fde5',{'sequences':288,'frames':9216,'fixed':4608,'equal':4608,'newRange':0}),
 'G08':('g08_candidate_verify.cjs','cccf26177b0c4f8651bc491b7ed3a4eab517917fcb93d40caab535fefbfcdf0b',{'rosterIds':59,'cases':9558,'fixed':1416,'same':8142,'preserved':180,'queue':18})
}
def digest(data):return hashlib.sha256(data).hexdigest()
def patch(data, names, reverse=False):
    for name in names:
        pairs=PATCHES[name]
        for a,b in (reversed(pairs) if reverse else pairs):
            a,b=a.encode(),b.encode()
            if reverse:a,b=b,a
            assert data.count(a)==1,(name,a)
            data=data.replace(a,b,1)
    return data

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('base',type=Path);p.add_argument('--output',type=Path);p.add_argument('--candidate',type=Path);a=p.parse_args()
    raw=a.base.read_bytes();assert digest(raw)==BASE
    ranges=[]
    for name,pairs in PATCHES.items():
        for old,new in pairs:
            key=old.encode();assert raw.count(key)==1
            pos=raw.index(key);ranges.append((pos,pos+len(key),name))
        assert digest(patch(raw,[name]))==PROBES[name][1]
    ranges.sort();assert all(x[1]<=y[0] for x,y in zip(ranges,ranges[1:]))
    merged=patch(raw,PATCHES);merged_sha=digest(merged)
    assert patch(raw,reversed(PATCHES))==merged
    assert patch(merged,reversed(PATCHES),reverse=True)==raw
    print('COMPOSED',merged_sha,'6 nonoverlapping anchors; forward/reverse order exact; rollback exact',flush=True)
    direct={}
    with tempfile.TemporaryDirectory(prefix='g05-g08-combined-') as d:
        tmp=Path(d);candidate=tmp/'combined.html';candidate.write_bytes(merged)
        for name,(probe,old_candidate,expected) in PROBES.items():
            minus=patch(raw,[x for x in PATCHES if x!=name]);minus_sha=digest(minus)
            assert patch(minus,[name])==merged
            previous=tmp/'minus.html';previous.write_bytes(minus)
            script=(ROOT/probe).read_text();assert script.count(BASE)==1
            assert script.count(old_candidate)==(1 if name in ('G07','G08') else 0)
            updated=script.replace(BASE,minus_sha).replace(old_candidate,merged_sha)
            assert updated.replace(minus_sha,BASE).replace(merged_sha,old_candidate)==script
            test=tmp/probe;test.write_text(updated);generated=tmp/'test-output.html'
            r=subprocess.run(['node',str(test),str(previous),str(generated)],check=True,capture_output=True,text=True,timeout=120)
            result=json.loads(r.stdout);assert all(result.get(k)==v for k,v in expected.items()),(name,result)
            assert sha(generated)==merged_sha and generated.read_bytes()==merged
            generated.unlink();previous.unlink()
            direct[name]=result;print(name,'PASS on other three patches',flush=True)
        other=run_candidate_gate(ROOT,tmp,candidate,BASE,merged_sha,('G07','G08'))
        # G01/G02 are separate source audits. Keep their exact input hash check; never imply closure.
        extra={}
        for probe in ('g01_pose_probe.cjs','g02_phase_paths.cjs'):
            code=(ROOT/probe).read_text();assert code.count(BASE)==1;test=tmp/probe;test.write_text(code.replace(BASE,merged_sha));r=subprocess.run(['node',str(test),str(candidate)],check=True,capture_output=True,text=True,timeout=120);extra[probe]=json.loads(r.stdout);print(probe,'PASS probe',flush=True)
        report={'base_sha256':BASE,'candidate_sha256':merged_sha,'patch_anchors':len(ranges),'nonoverlapping':True,'forward_reverse_equal':True,'rollback_exact':True,'direct_on_other_three':direct,'unrelated_source_gate':other,'extra_source_audits':extra,'visual_gate':'NOT_RUN','release_gate':'NOT_APPROVED','shared_build_changed':False}
        if a.output:
            with a.output.open('x') as f:json.dump(report,f,indent=2)
        if a.candidate:
            with a.candidate.open('xb') as f:f.write(merged)
    print('Combined source probes passed; visual acceptance OPEN',flush=True)
if __name__=='__main__':main()
