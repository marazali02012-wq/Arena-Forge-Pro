"""Prepare the byte-pinned sales-off V328 candidate. Does not build or publish."""
import argparse
import hashlib
import json
from pathlib import Path
import re

import verify_aab as gate

EXPECTED_NATIVE_COMMIT = "a0247585151eae37367452110823a5e21db125c4"

META = re.compile(rb'(<meta name="afp-build" content=")v3\.60\.327("\s*/?>)')
TITLE = b'<title>Arena Forge Pro v3.60.327</title>'

def stage(raw, version_code):
    gate.ensure(len(raw) == gate.HTML_SIZE and hashlib.sha256(raw).hexdigest() == gate.PIN,
                "input is not the pinned current V328 source")
    gate.ensure(328 <= version_code <= 2100000000, "invalid Android version code")
    gate.ensure(raw.count(b'const GROWTH_SALES=false;') == 1 and
                b'const GROWTH_SALES=true;' not in raw, "sales must be disabled")
    gate.ensure(len(META.findall(raw)) == 1 and raw.count(TITLE) == 1,
                "unexpected original version tags")
    tag = f"3.60.{version_code}".encode()
    html = META.sub(rb'\g<1>v' + tag + rb'\g<2>', raw, count=1)
    html = html.replace(TITLE, b'<title>Arena Forge Pro v' + tag + b'</title>', 1)
    embedded_hash, _ = gate.verify_html(html, version_code, tag.decode())
    return html, {"sourceSha256": gate.PIN, "stagedHtmlSha256": embedded_hash,
                  "stagedBytes": len(html), "versionCode": version_code,
                  "versionName": tag.decode(), "salesEnabled": False, "bundleBuilt": False,
                  "native_commit": EXPECTED_NATIVE_COMMIT, "native_commit_verified": False,
                  "app_id": gate.APP, "version_code": version_code,
                  "source_sha256": gate.PIN, "staged_html_sha256": embedded_hash, "bytes": len(html),
                  "sales_enabled": False, "play_version_verified": False, "aab_built": False}

if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("html", type=Path)
    p.add_argument("version_code", type=int)
    p.add_argument("output_dir", type=Path)
    a = p.parse_args()
    result, receipt = stage(a.html.read_bytes(), a.version_code)
    a.output_dir.mkdir(mode=0o700)
    for name, contents in (
        ("index.html", result),
        ("version.properties", f"versionCode={a.version_code}\n".encode()),
        ("manifest.json", (json.dumps(receipt, indent=2) + "\n").encode()),
    ):
        with (a.output_dir / name).open("xb") as f:
            f.write(contents)
    print(json.dumps(receipt, indent=2))
