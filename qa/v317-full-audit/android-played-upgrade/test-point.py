import unittest
import xml.etree.ElementTree as E
from point import choose

def n(label,box,clickable='true',enabled='true',desc=''):
 return f'<node text="{label}" content-desc="{desc}" bounds="{box}" class="android.widget.Button" clickable="{clickable}" enabled="{enabled}" />'
def ui(*a):
 return E.fromstring('<hierarchy><node class="android.webkit.WebView" bounds="[0,0][800,360]">'+''.join(a)+'</node></hierarchy>')
class TapTests(unittest.TestCase):
 def test_archived_v316_ambiguity(self):
  t=ui(n('Arena','[748,244][800,297]'),n('ARENA','[330,310][561,356]'))
  self.assertEqual(choose('arena',t),(445,333))
 def test_no_fallback_to_arena_card(self):
  self.assertIsNone(choose('arena',ui(n('Arena','[748,244][800,297]'))))
 def test_exact_sword_prefixed_game_label(self):
  self.assertEqual(choose('battle',ui(n('⚔️ SAVAŞ','[320,200][470,240]'))),(395,220))
  self.assertEqual(choose('deck-start',ui(n('⚔ SAVAŞA BAŞLA','[320,200][470,240]'))),(395,220))
 def test_not_similarly_named(self):
  self.assertIsNone(choose('battle',ui(n('Kupa Savaşı','[320,200][470,240]'))))
 def test_hidden_disabled_nonclickable_offscreen_rejected(self):
  self.assertIsNone(choose('battle',ui(n('Savaş','[0,0][0,0]'),n('Savaş','[10,10][40,40]',enabled='false'),n('Savaş','[10,10][40,40]',clickable='false'),n('Savaş','[-10,10][40,40]'))))
 def test_guide_and_terminal(self):
  self.assertEqual(choose('start',ui(n('AL VE SAVAŞA BAŞLA','[240,150][400,182]'))),(320,166))
  self.assertEqual(choose('continue',ui(n('Devam »','[300,280][500,320]'))),(400,300))

if __name__=='__main__':unittest.main()
