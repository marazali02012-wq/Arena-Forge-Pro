"""Read-only packaging gate for the V328 private final-union QA candidate."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import xml.etree.ElementTree as ET
import zipfile

HTML = "base/assets/www/index.html"
PIN = "4782a50813b094bce563e86686f8e9113f21d4c3957cc57de9cc989cec538c93"
HTML_SIZE = 121660769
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
    ensure(m.get(ANDROID + "versionName") == version_name, "versionName does not match")
    ensure(len(sdks) == 1 and sdks[0].get(ANDROID + "minSdkVersion") == "24"
           and sdks[0].get(ANDROID + "targetSdkVersion") == "36", "SDK values do not match")

def digest_file(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()

def verify(bundle, jar, version_code, version_name):
    bundle_sha = digest_file(bundle)
    with zipfile.ZipFile(bundle) as z:
        names = z.namelist()
        ensure(len(set(names)) == len(names), "duplicate ZIP entry")
        ensure(REQUIRED <= set(names), "required bundle entry is missing")
        ensure(not any(is_signature(n) for n in names), "bundle contains a JAR signature")
        ensure(z.getinfo(HTML).file_size == HTML_SIZE, "embedded HTML size does not match")
        with z.open(HTML) as h:
            ensure(hashlib.file_digest(h, "sha256").hexdigest() == PIN,
                   "embedded HTML SHA-256 does not match")
        ensure(z.testzip() is None, "bundle ZIP failed CRC")
    verify_manifest(bundletool_manifest(bundle, jar), version_code, version_name)
    ensure(digest_file(bundle) == bundle_sha, "bundle changed during verification")
    return {"bundleSha256": bundle_sha, "htmlSha256": PIN, "htmlBytes": HTML_SIZE,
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
