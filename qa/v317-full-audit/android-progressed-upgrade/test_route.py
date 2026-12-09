import json
import os
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

from profile import summarize
from route import choose

def screen(*nodes):
    root=ET.Element('hierarchy')
    for text,bounds,touch in nodes:
        ET.SubElement(root,'node',text=text,bounds=bounds,clickable='true' if touch else 'false')
    return root

class Route(unittest.TestCase):
    def test_legacy_overlay(self):
        artifact=os.getenv('AFP_OLD_ANDROID_XML')
        if not artifact:self.skipTest('set AFP_OLD_ANDROID_XML to real CI XML')
        root=ET.parse(artifact).getroot()
        self.assertEqual(choose(root,'entry'),('start',320,166))
        self.assertEqual(choose(root,'battle'),('unexpected-gift',320,166))
    def test_guess_not_allowed_for_yanki(self):
        root=screen(('Yankı İstilası · SAVAŞA BAŞLA','[0,1][25,35]',True),
                    ('Kaybettin','[1,2][30,40]',False),('MODA DÖN','[50,60][100,120]',True))
        self.assertIsNone(choose(root,'entry'))
        self.assertIsNone(choose(root,'battle'))
    def test_empty_and_duplicate_gift(self):
        a=('AL VE SAVAŞA BAŞLA','[0,1][0,1]',True)
        b=('AL VE SAVAŞA BAŞLA','[0,1][25,35]',True)
        c=('AL VE SAVAŞA BAŞLA','[0,45][25,80]',True)
        self.assertIsNone(choose(screen(a),'entry'))
        self.assertIsNone(choose(screen(b,c),'entry'))
    def test_training_drag(self):
        root=screen(('İLK SAVAŞ · 1/2','[498,301][608,314]',False),
                    ('Alize Bıçaklı · SV1','[171,292][225,359]',True))
        self.assertEqual(choose(root,'battle'),('drag',198,325,216,175))
    def test_visible_deploy_and_result(self):
        self.assertEqual(choose(screen(('İLK SAVAŞ · 2/2','[490,290][620,340]',False)),'battle'),('deployed',))
        self.assertEqual(choose(screen(('Zafer','[100,40][199,99]',False),
                    ('Devam ›','[530,300][650,350]',True)),'battle'),('continue',590,325))
        self.assertEqual(choose(screen(('Zafer','[100,40][199,99]',False),
                    ('Devam ›','[0,0][0,0]',True)),'battle'),('victory-no-continue',))
    def test_storage_reads_tutorial(self):
        state={'af328':{'id':'AFP-Q2345678'},'level':1,'xp':50,'credits':300,'wins':1,
               'battles':1,'afpGuide':{'ftue':{'done':True,'stage':3}}}
        raw=b'\x01'+json.dumps(state,ensure_ascii=True).encode()
        self.assertEqual(summarize(raw)['ftue_stage'],3)
        self.assertIs(summarize(raw)['ftue_done'],True)

if __name__=='__main__':unittest.main()
