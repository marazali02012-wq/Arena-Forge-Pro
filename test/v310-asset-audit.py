#!/usr/bin/env python3
"""Read-only embedded asset inventory. Decoded RGBA upper estimate, not measured RAM."""
import argparse
import base64
import hashlib
import io
import json
import re
from collections import Counter
from pathlib import Path
from PIL import Image


def audit(raw):
    text = raw.decode('utf-8')
    entries = re.findall(r'data:([\w/+.-]+);base64,([A-Za-z0-9+/=]+)', text)
    payloads = {}
    sizes = Counter()
    rgba = 0
    for mime, payload in entries:
        key = (mime, hashlib.sha256(payload.encode('ascii')).hexdigest())
        if key in payloads:
            continue
        payloads[key] = len(payload)
        data = base64.b64decode(payload, validate=True)
        if mime.startswith('image/'):
            with Image.open(io.BytesIO(data)) as im:
                im.verify()
                w, h = im.size
            sizes[f'{w}x{h}'] += 1
            rgba += w * h * 4
    return {
        'sha256': hashlib.sha256(raw).hexdigest(),
        'html_bytes': len(raw),
        'scripts': len(re.findall(r'<script\b', text)),
        'styles': len(re.findall(r'<style\b', text)),
        'embedded_uris': len(entries),
        'mime_counts': dict(Counter(m for m, _ in entries)),
        'unique_uris': len(payloads),
        'encoded_bytes': sum(len(p) for _, p in entries),
        'duplicate_encoded_bytes': sum(len(p) for _, p in entries) - sum(payloads.values()),
        'unique_image_dimensions': dict(sizes.most_common()),
        'hypothetical_all_decoded_rgba_bytes': rgba,
    }


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('html', type=Path)
    args = parser.parse_args()
    print(json.dumps(audit(args.html.read_bytes()), indent=2))
