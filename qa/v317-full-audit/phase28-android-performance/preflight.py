#!/usr/bin/env python3
"""Read-only artifact identity gate; does not sign, install, alter or upload."""
import argparse
import hashlib
import json
import re
from pathlib import Path
from zipfile import ZipFile

PHASE28 = "d47d0712bc03cea9b444bca08b0cf5f73362c9354a095b83a5c0df52d84bb39b"
SCHEMA = {
    "apk": ("assets/www/index.html", "AndroidManifest.xml"),
    "aab": ("base/assets/www/index.html", "base/manifest/AndroidManifest.xml"),
}
JAR_SIGN = re.compile(r"META-INF/(?:[^/]+\.(?:SF|RSA|DSA|EC)|SIG-[^/]+)$", re.I)


def sha(file):
    with file.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def inspect(path, expected):
    artifact = {"kind": path.suffix.lower()[1:], "bytes": path.stat().st_size, "sha256": sha(path)}
    payload, manifest = SCHEMA[artifact["kind"]]
    with ZipFile(path) as z:
        names = z.namelist()
        # Duplicate ZIP member names make Android/tool identity ambiguous. Fail closed.
        if len(set(names)) != len(names):
            raise ValueError("duplicate ZIP members")
        if any(p not in names for p in (payload, manifest)):
            raise ValueError("missing app manifest or www/index.html")
        bad = z.testzip()
        if bad is not None:
            raise ValueError("bad ZIP CRC: " + bad)
        with z.open(payload) as stream:
            artifact["html_sha256"] = hashlib.file_digest(stream, "sha256").hexdigest()
        artifact["android_manifest_binary_sha256"] = hashlib.sha256(z.read(manifest)).hexdigest()
        artifact["jar_signature_metadata_present"] = any(JAR_SIGN.fullmatch(n) for n in names)
        fragment = "base/root/META-INF/androidx.fragment_fragment.version"
        artifact["fragment_marker"] = z.read(fragment).decode("utf-8").strip() if fragment in names else None
    artifact["exact_html"] = artifact["html_sha256"] == expected
    artifact["structural_package_or_sdk_validation"] = "not-run"
    artifact["cryptographic_signature_validation"] = "not-run"
    return artifact


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("artifact", type=Path)
    p.add_argument("--expected-sha256", default=PHASE28)
    args = p.parse_args()
    result = inspect(args.artifact, args.expected_sha256)
    print(json.dumps(result, indent=2))
    raise SystemExit(0 if result["exact_html"] else 1)
