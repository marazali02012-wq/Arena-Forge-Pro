#!/usr/bin/env python3
"""Read-only Android packaging guard. No build, signature, upload, or release verdict."""
import argparse,hashlib,json,re
from pathlib import Path
from xml.etree import ElementTree

def inspect(root,expected_version,highest_known,expected_sha,min_target=36):
 g=(root/'app/build.gradle').read_text()
 version=(root/'version.properties').read_text()
 wrapper=(root/'gradle/wrapper/gradle-wrapper.properties').read_text()
 manifest=ElementTree.parse(root/'app/src/main/AndroidManifest.xml').getroot()
 asset=root/'app/src/main/assets/www/index.html'
 def capture(regex,s):
  hits=re.findall(regex,s,re.M)
  return hits[0] if len(hits)==1 else None
 def integer(field):
  n=capture(r'^\s*'+field+r'\s+(\d+)\s*$',g);return int(n) if n else None
 n=capture(r'^versionCode\s*=\s*(\d+)\s*$',version);code=int(n) if n else None
 sdk=integer('targetSdk');minimum=integer('minSdk');compile_=integer('compileSdk')
 aid=capture(r"^\s*applicationId\s+['\"]([^'\"]+)['\"]\s*$",g)
 agp=capture(r"^\s*id\s+['\"]com.android.application['\"]\s+version\s+['\"]([^'\"]+)['\"]\s*$",g)
 gradle=capture(r'^distributionUrl=.*gradle-(\d+(?:\.\d+)+)-bin\.zip\s*$',wrapper)
 checksum=capture(r'^distributionSha256Sum=([a-f0-9]{64})\s*$',wrapper)
 found=None
 if asset.is_file():
  with asset.open('rb') as f:found=hashlib.file_digest(f,'sha256').hexdigest()
 checks={
  'application_id':aid==manifest.get('package')=='com.arenaforgepro.game',
  'target_api':sdk is not None and compile_ is not None and compile_>=sdk>=min_target,
  'documented_min_sdk':minimum==24,
  'version_expected_and_above_known_minimum':code==expected_version and highest_known<expected_version<=2100000000 and 'versionCode appVersionCode' in g,
  'exact_game_asset':found==expected_sha,
  'pinned_gradle_wrapper':bool(gradle and agp and checksum),
 }
 return {'checks':checks,'source_ready':all(checks.values()),'application_id':aid,'compile_sdk':compile_,'target_sdk':sdk,'min_sdk':minimum,'version_code':code,'gradle':gradle,'agp':agp,'candidate_sha':found,'console_version_confirmed':False}
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('source',type=Path);p.add_argument('--version',type=int,required=True);p.add_argument('--highest-known',type=int,required=True);p.add_argument('--html-sha256',required=True);a=p.parse_args()
 if not re.fullmatch('[a-f0-9]{64}',a.html_sha256):p.error('supply exact candidate SHA256')
 result=inspect(a.source,a.version,a.highest_known,a.html_sha256)
 print(json.dumps(result,indent=2))
 raise SystemExit(0 if result['source_ready'] else 2)
