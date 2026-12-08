"""Read-only gate for the game HTML inside a locally built Android bundle."""
import argparse
import hashlib
import json
import re
from zipfile import BadZipFile, ZipFile
from zlib import error as ZlibError

ASSET = "base/assets/www/index.html"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bundle")
    parser.add_argument("expected_html_sha256")
    args = parser.parse_args(argv)
    expected = args.expected_html_sha256.lower()
    result = {"asset": ASSET, "expected_html_sha256": expected}
    if not re.fullmatch(r"[a-f0-9]{64}", expected):
        result["result"] = "invalid_expected_sha256"
    else:
        try:
            with ZipFile(args.bundle) as bundle:
                matches = [entry for entry in bundle.infolist() if entry.filename == ASSET]
                result["matching_entries"] = len(matches)
                if len(matches) != 1:
                    result["result"] = "asset_not_unique"
                else:
                    with bundle.open(matches[0]) as data:
                        actual = hashlib.file_digest(data, "sha256").hexdigest()
                    result["actual_html_sha256"] = actual
                    result["result"] = "match" if actual == expected else "hash_mismatch"
        except (OSError, BadZipFile, RuntimeError, EOFError, ZlibError):
            result["result"] = "unreadable_bundle"
    print(json.dumps(result, sort_keys=True))
    return 0 if result["result"] == "match" else 2


if __name__ == "__main__":
    raise SystemExit(main())
