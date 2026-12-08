"""Reject the standalone story skip control, not the next-step guide."""
import sys
import unicodedata
from xml.etree import ElementTree as ET

def is_story_skip(label):
    return unicodedata.normalize('NFKC',label).strip().rstrip('›»>→').strip().casefold() == 'atla'

if __name__=='__main__':
    assert is_story_skip('ATLA ›') and is_story_skip('ATLA')
    assert not is_story_skip('ADIMI ATLA') and not is_story_skip('Kalan eğitimi atla')
    for node in ET.parse(sys.argv[1]).iter('node'):
        if node.get('clickable')=='true' and any(is_story_skip(node.get(k,'')) for k in ('text','content-desc')):
            raise SystemExit('The opening story appeared again')
