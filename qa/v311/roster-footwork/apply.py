"""Enable the verified ankle/knee strips only on these independently rigged sprites."""
import hashlib
import sys
from pathlib import Path
s = Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(s).hexdigest() == '29913518e767971aac2cd970ca77d316e86f999c03823154ddac0ec177436bc1'
before = b"const afHeroicStrideRigs=new Set(['af37_kilicli_asker','af37_cuce_savasci','af37_orman_okcu']);"
after = b"""const afHeroicStrideRigs=new Set([
  'af37_kilicli_asker','af37_cuce_savasci','af37_orman_okcu',
  'af37_agir_zirhli','af37_kizil_duellocu','af37_buz_sovalyesi','af37_golge_avcisi'
]);"""
assert s.count(before)==1
Path(sys.argv[2]).write_bytes(s.replace(before, after))
