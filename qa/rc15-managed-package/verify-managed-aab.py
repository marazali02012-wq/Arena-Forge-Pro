#!/usr/bin/env python3
"""Offline acceptance gate; never signs, uploads, or modifies the bundle."""
import argparse, hashlib, io, re, subprocess, zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

STOCK_AAB = '5959f781336551ae6c52371c8075a33b886902ae841a4b9c4c1ead2ae56e38a0'
STOCK_HTML = '94a8747f45e986498c8d38d91d1d527a26df0fb700a7c5883f64591a3afc21da'
TOOL = 'a099cfa1543f55593bc2ed16a70a7c67fe54b1747bb7301f37fdfd6d91028e29'
NS = '{http://schemas.android.com/apk/res/android}'

def sha(data):
    return hashlib.sha256(data).hexdigest()

def require(ok, message):
    if not ok:
        raise ValueError(message)

def verify_payload(raw, aab_pin, html_pin, code):
    require(all(re.fullmatch(r'[a-f0-9]{64}', x) for x in (aab_pin, html_pin)), 'full approved SHA-256 required')
    require(code >= 327, 'version too old')
    require(aab_pin != STOCK_AAB and html_pin != STOCK_HTML, 'stock 327 is not the managed candidate')
    require(sha(raw) == aab_pin, 'AAB hash mismatch')
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        names = z.namelist()
        require(len(names) == len(set(names)), 'duplicate ZIP entry')
        require(z.testzip() is None, 'ZIP CRC failure')
        require(not any(n.upper().startswith('META-INF/') and n.upper().endswith(('.RSA', '.DSA', '.EC', '.SF')) for n in names), 'expected unsigned AAB')
        html = z.read('base/assets/www/index.html')
        require(sha(html) == html_pin, 'embedded HTML hash mismatch')
        for marker in (f'<meta name="afp-build" content="v3.60.{code}" />', f'<title>Arena Forge Pro v3.60.{code}</title>', 'nativeDuel:1,rejoinMatchId:matchId', 'window.afpManagedMode=function()'):
            require(marker.encode() in html, 'managed client marker missing: ' + marker)

def verify_manifest(raw, code):
    m = ET.fromstring(raw)
    require(m.get('package') == 'com.arenaforgepro.game', 'wrong package')
    require(m.get(NS+'versionCode') == str(code) and m.get(NS+'versionName') == f'3.60.{code}', 'wrong Android version')
    sdk = m.find('uses-sdk')
    require(sdk is not None and sdk.get(NS+'minSdkVersion') == '24' and sdk.get(NS+'targetSdkVersion') == '36' and m.get(NS+'compileSdkVersion') == '36', 'wrong SDK contract')

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('aab', type=Path)
    p.add_argument('--aab-sha256', required=True)
    p.add_argument('--html-sha256', required=True)
    p.add_argument('--version-code', type=int, required=True)
    p.add_argument('--bundletool', type=Path, required=True)
    a = p.parse_args()
    raw = a.aab.read_bytes()
    verify_payload(raw, a.aab_sha256, a.html_sha256, a.version_code)
    require(sha(a.bundletool.read_bytes()) == TOOL, 'wrong bundletool hash')
    subprocess.run(['java','-jar',str(a.bundletool),'validate','--bundle='+str(a.aab)], check=True)
    manifest = subprocess.check_output(['java','-jar',str(a.bundletool),'dump','manifest','--bundle='+str(a.aab)])
    verify_manifest(manifest, a.version_code)
    require(sha(a.aab.read_bytes()) == a.aab_sha256, 'AAB changed during verification')
    print('PASS: approved managed unsigned AAB', a.aab_sha256)

if __name__ == '__main__':
    main()
