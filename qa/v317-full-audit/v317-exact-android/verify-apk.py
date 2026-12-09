"""Reject stale or ambiguous game HTML in an already built Android test APK."""
import hashlib,json,sys,zipfile
from pathlib import Path
def inspect(package,expected):
 with zipfile.ZipFile(package) as apk:
  target='assets/www/index.html'
  if apk.namelist().count(target)!=1:
   raise ValueError('Expected exactly one game HTML')
  if apk.namelist().count('AndroidManifest.xml')!=1 or 'classes.dex' not in apk.namelist():
   raise ValueError('Android manifest or native bytecode missing')
  with apk.open(target) as f:got=hashlib.file_digest(f,'sha256').hexdigest()
  if got!=expected:raise ValueError(f'Game HTML mismatch: {got}')
  if apk.testzip() is not None:raise ValueError('APK ZIP CRC failed')
  with Path(package).open('rb') as f: apk_sha=hashlib.file_digest(f,'sha256').hexdigest()
  return {'htmlSHA256':got,'htmlBytes':apk.getinfo(target).file_size,'apkBytes':Path(package).stat().st_size,
          'apkSHA256':apk_sha}
if __name__=='__main__':print(json.dumps(inspect(sys.argv[1],sys.argv[2]),indent=2))
