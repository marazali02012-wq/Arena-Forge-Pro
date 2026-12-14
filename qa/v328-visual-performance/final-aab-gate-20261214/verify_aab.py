"""Read-only packaging gate for the V328 private final-union QA candidate."""
import argparse
import hashlib
import json
import re
from pathlib import Path
import subprocess
import xml.etree.ElementTree as ET
import zipfile

HTML = "base/assets/www/index.html"
PIN = "0cfaa994b55302c83635c46ef18135189dca3ec4f340130227d51d93638a9e11"
HTML_SIZE = 121662283
REQUIRED = {HTML, "BundleConfig.pb", "base/manifest/AndroidManifest.xml",
            "base/dex/classes.dex", "base/resources.pb"}
ANDROID = "{http://schemas.android.com/apk/res/android}"
APP = "com.arenaforgepro.game"

def ensure(ok, message):
    if not ok:
        raise ValueError(message)

def is_signature(name):
    top = name.upper().split("/")
    return len(top) == 2 and top[0] == "META-INF" and (
        top[1].startswith("SIG-") or top[1].endswith((".SF", ".RSA", ".EC", ".DSA"))
    )

def bundletool_manifest(bundle, jar):
    tool = ["java", "-jar", str(jar)]
    subprocess.run([*tool, "validate", f"--bundle={bundle}"], check=True,
                   capture_output=True, timeout=120)
    return subprocess.run([*tool, "dump", "manifest", f"--bundle={bundle}", "--module=base"],
                          check=True, capture_output=True, timeout=120).stdout

def verify_manifest(xml, version_code, version_name):
    m = ET.fromstring(xml)
    sdks = m.findall("uses-sdk")
    ensure(m.tag == "manifest" and m.get("package") == APP, "package does not match")
    ensure(m.get(ANDROID + "versionCode") == str(version_code), "versionCode does not match")
    ensure(m.get(ANDROID + "versionCodeMajor", "0") == "0", "versionCodeMajor must be zero")
    apps = m.findall("application")
    ensure(len(apps) == 1 and apps[0].get(ANDROID + "debuggable", "false") == "false",
           "release bundle application must not be debuggable")
    ensure(m.get(ANDROID + "versionName") == version_name, "versionName does not match")
    ensure(len(sdks) == 1 and sdks[0].get(ANDROID + "minSdkVersion") == "24"
           and sdks[0].get(ANDROID + "targetSdkVersion") == "36", "SDK values do not match")

def digest_file(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()

def verify_html(html, version_code, version_name):
    staged_hash = hashlib.sha256(html).hexdigest()
    ensure(328 <= version_code <= 2100000000 and version_name == f"3.60.{version_code}",
           "staged HTML requires the matching release version name")
    meta = re.compile(rb'(<meta name="afp-build" content=")v3\.60\.([0-9]+)("\s*/?>)')
    title = re.compile(rb'<title>Arena Forge Pro v3\.60\.([0-9]+)[^<]*</title>')
    a, b = list(meta.finditer(html)), list(title.finditer(html))
    want = str(version_code).encode()
    ensure(len(a) == len(b) == 1 and a[0][2] == b[0][1] == want
           and b[0][0] == b'<title>Arena Forge Pro v3.60.' + want + b'</title>',
           "staged HTML meta/title do not match expected version and format")
    original = meta.sub(rb'\g<1>v3.60.327\g<3>', html, count=1)
    original = title.sub(b'<title>Arena Forge Pro v3.60.327</title>', original, count=1)
    ensure(len(original) == HTML_SIZE and hashlib.sha256(original).hexdigest() == PIN,
           "embedded HTML SHA-256 does not match even after version-only rollback")
    return staged_hash, "staged-version-only"

def verify(bundle, jar, version_code, version_name):
    bundle_sha = digest_file(bundle)
    with zipfile.ZipFile(bundle) as z:
        names = z.namelist()
        ensure(len(set(names)) == len(names), "duplicate ZIP entry")
        ensure(REQUIRED <= set(names), "required bundle entry is missing")
        ensure(not any(is_signature(n) for n in names), "bundle contains a JAR signature")
        ensure(abs(z.getinfo(HTML).file_size - HTML_SIZE) <= 16,
               "embedded HTML size does not match")
        embedded, html_mode = verify_html(z.read(HTML), version_code, version_name)
        ensure(z.testzip() is None, "bundle ZIP failed CRC")
    verify_manifest(bundletool_manifest(bundle, jar), version_code, version_name)
    ensure(digest_file(bundle) == bundle_sha, "bundle changed during verification")
    return {"bundleSha256": bundle_sha, "htmlSha256": embedded, "approvedHtmlSha256": PIN, "htmlMode": html_mode,
            "package": APP, "versionCode": version_code, "versionName": version_name,
            "jarSignatureEntries": 0, "bundletoolValidated": True}

if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("bundle", type=Path)
    p.add_argument("--bundletool", type=Path, required=True)
    p.add_argument("--version-code", type=int, required=True)
    p.add_argument("--version-name", required=True)
    a = p.parse_args()
    print(json.dumps(verify(a.bundle, a.bundletool, a.version_code, a.version_name), indent=2))
