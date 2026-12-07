import json,sys
from pathlib import Path
from perfetto.trace_processor import TraceProcessor
def q(tp,sql):
    return [v.__dict__ for v in tp.query(sql)]
def overlap(a,b,c,d):
    return max(0,min(b,d)-max(a,c))
def rnd(x):
    return round(x,2)
out=[]
for d in sorted(Path('.').glob('*/*/low')):
    h=(d/'clock-anchor.txt').read_text().splitlines()
    before=int(h[0].split('=')[1]);after=int(h[3].split('=')[1])
    midpoint=(before+after)/2
    uptime=float(h[2].split()[0])*1000
    marks=json.loads((d/'transition-marks.json').read_text())
    req,resp=[uptime+marks[k]-midpoint for k in ('matchRequestAt','matchResponseAt')]
    battle=json.loads((d/'battle.json').read_text())
    worst=max(battle['summary']['slowFrames'],key=lambda r:r['ms'])
    a=worst['at']+req;b=worst['at']+resp; dur=worst['ms']; error=(after-before)/2+25
    lo,hi=a-error,b+error
    start=int((lo-250)*1e6); end=int((hi+dur+250)*1e6)
    with TraceProcessor(trace=str(d/'android.pftrace')) as tp:
        native=q(tp,f"""select s.ts/1e6 as ms,s.dur/1e6 as duration, th.name as thread, th.utid as utid,p.name as process
        from slice s join thread_track tt on s.track_id=tt.id join thread th on tt.utid=th.utid left join process p using (upid)
        where s.name='WebViewFunctor::drawGl' and s.dur>0 and s.ts<{end} and s.ts+s.dur>{start}
        and th.name='RenderThread' and p.name='com.arenaforgepro.game.v315test'
        order by s.dur desc""")
        if not native: raise RuntimeError(f'No native graphics slice in {d}')
        g=native[0];gs,ge=g['ms'],g['ms']+g['duration']
        bounded=min(overlap(lo,lo+dur,gs,ge),overlap(hi,hi+dur,gs,ge))
        max_overlap=max(overlap(i,i+dur,gs,ge) for i in (lo,hi,max(lo,min(hi,gs))))
        nt=q(tp,f"""select t.name as thread, t.utid as utid,p.name as process,
        st.state as state, ROUND(sum(min(st.ts+st.dur,{int(ge*1e6)})-max(st.ts,{int(gs*1e6)}))/1e6,2) as ms
        from thread_state st join thread t using(utid) left join process p using(upid)
        where st.ts<{int(ge*1e6)} and st.ts+st.dur>{int(gs*1e6)} and st.dur>0
        and (t.utid={g['utid']} or t.name='CrRendererMain')
        group by t.utid,st.state order by t.utid,ms desc""")
        inner=q(tp,f"""select s.name,th.name as thread,round(s.dur/1e6,2) as ms, s.depth as depth
         from slice s join thread_track tt on s.track_id=tt.id join thread th on tt.utid=th.utid
         where th.utid={g['utid']} and s.dur>=10000000 and s.ts>={int(gs*1e6)} and s.ts+s.dur<={int(ge*1e6)}
         and s.name!='WebViewFunctor::drawGl' order by s.dur desc limit 8""")
        report={'trial':str(d.parent.parent.name)+'/'+d.parent.name,'js_gap_ms':dur,'gap_from_start_ms':worst['at'],
        'initial_paint_ms':battle['summary']['firstGameDrawMs'],'anchor_rtt_ms':after-before,'cdp_request_to_reply_ms':marks['matchResponseAt']-marks['matchRequestAt'],
        'native_draw_gl_ms':rnd(g['duration']),'bounded_overlap_ms_min':rnd(bounded),'bounded_overlap_ms_max':rnd(max_overlap),
        'native_start_from_match_request_ms':rnd(gs-req),'max_native_nested':inner,'thread_states_over_native_slice':nt}
        out.append(report)
        print(json.dumps(report),flush=True)
assert len(out)==6
Path('native-correlation.json').write_text(json.dumps(out,indent=2)+'\n')
