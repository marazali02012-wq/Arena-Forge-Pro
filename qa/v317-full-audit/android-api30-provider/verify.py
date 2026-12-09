import re, sys
import xml.etree.ElementTree as ET
from pathlib import Path
from zipfile import ZipFile

android = '{http://schemas.android.com/apk/res/android}'
w, lib = 'com.google.android.webview', 'com.google.android.trichromelibrary'
dest = Path(sys.argv[1])

def norm(x):
    return x.replace(':','').strip().casefold()

def inspect(group, expected):
    paths = sorted((dest/group).glob('*.xml'))
    assert paths, group
    bases=[]; signs=set()
    for p in paths:
        tree=ET.parse(p).getroot()
        assert tree.get('package') == expected, p
        signs0 = re.findall(r'^Signer #\d+ certificate SHA-256 digest: (\S+)$',
                            p.with_suffix('.cert').read_text(), re.M)
        assert len(signs0)==1, p
        signs.add(norm(signs0[0]))
        if not tree.get('split'):
            bases.append(tree)
    assert len(bases)==len(signs)==1, (group,len(bases),len(signs))
    u=bases[0].find('uses-sdk')
    assert u is not None and int(u.attrib[android+'minSdkVersion'])<=30, group
    return bases[0],signs.pop()

old, oldsig=inspect('old', w)
web, websig=inspect('web', w)
library, libsig=inspect('lib', lib)
assert oldsig==websig, 'WebView signer mismatch; do not uninstall or work around signature checks'
assert int(web.attrib[android+'versionCode'])>int(old.attrib[android+'versionCode']), 'unexpected downgrade'
assert int(web.find('uses-sdk').attrib[android+'targetSdkVersion'])>=30, 'provider fails API30 target floor'
req=web.find('application').findall('uses-static-library')
offer=library.find('application').findall('static-library')
assert len(req)==len(offer)==1, 'inspect dependency set; incomplete pair'
keys=[android+k for k in ('name','version')]
assert all(req[0].attrib[k]==offer[0].attrib[k] for k in keys), 'static library name/version mismatch'
assert norm(req[0].attrib[android+'certDigest'])==libsig, 'static library signer mismatch'
def has_x64(p):
    with ZipFile(p) as z:
        return any(n.startswith('lib/x86_64/') and n.endswith('.so') for n in z.namelist())
assert any(has_x64(p) for p in (dest/'lib').glob('*.apk')), 'no native x86_64 shared stack; inspect package'
print('Donor APK signatures, API30 floor, exact static dependency, and x86_64 shared native stack match')
