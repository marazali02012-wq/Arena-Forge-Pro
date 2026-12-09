import unittest
from renderer import identify, parse_metrics, aggregate

P='com.arenaforgepro.game.v317test'
def block(host=5825, child=5910, record='r1', name='com.google.android.webview:sandboxed_process0:0'):
    return (f'  * ServiceRecord{{svc{child} u0 {P}/org.chromium.content.app.SandboxedProcessService0:0}}\n'
            f'    app=ProcessRecord{{{record} {child}:{name}/u0i123}}\n'
            f'      * Client AppBindRecord{{ab ProcessRecord{{host {host}:{P}/u0a159}}}}\n')
def ident(data):
    return identify(data,5825,P)
def obs(pid=5910, record='r1'):
    return {'pid':pid,'record':record,'pss_kib':1024,'rss_kib':2048,'name':'com.google.android.webview:sandboxed_process0:0'}
class TestRenderer(unittest.TestCase):
    def test_owner_pid_and_service_must_match(self):
        self.assertEqual(ident(block(7777,5911)+block())['pid'],5910)
        self.assertIsNone(ident(block(7777)))
        self.assertIsNone(ident(block(name='com.android.chrome:privileged_process0')))
        self.assertIsNone(ident(block().replace('SandboxedProcessService','PrivilegedProcessService')))
    def test_two_children_or_two_clients_are_ambiguous(self):
        self.assertIsNone(ident(block()+block(child=5911,record='r2')))
        self.assertIsNone(ident(block()+f'      * Client AppBindRecord{{ab ProcessRecord{{host 7777:{P}/u0a159}}}}\n'))
    def test_process_header_exact(self):
        n=obs()['name']
        raw=f'** MEMINFO in pid 5910 [{n}] **\n App Summary\n TOTAL PSS: 971 TOTAL RSS: 2011 TOTAL SWAP PSS: 42\n'
        self.assertEqual(parse_metrics(raw,5910,n),(971,2011))
        with self.assertRaises(ValueError):parse_metrics(raw,5911,n)
    def test_no_sum_if_any_missing_or_process_changes(self):
        app=[{'pss_kib':2048,'rss_kib':4096} for _ in range(12)]
        a=[obs() for _ in range(12)]
        self.assertEqual(aggregate(app,a)['paired_pss_kib']['early_result_median'],3072)
        a[-1]=obs(record='r2')
        self.assertFalse(aggregate(app,a)['comparable'])
        a[-1]=None
        self.assertFalse(aggregate(app,a)['comparable'])
if __name__=='__main__': unittest.main()
