#!/usr/bin/env python3
"""Pack cached real AF321 pose frames into a transparent atlas with a common anchor."""
import argparse
import hashlib
import json
from pathlib import Path
import sys

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from visual_batch_audit import inspect_frame

ORDER = {'idle': 12, 'walk': 48, 'attack': 16, 'hurt': 12}


def pack(cache, output):
    source = json.loads((cache / 'manifest.json').read_text())
    frames = source['frames']
    expected = [(state, i) for state, count in ORDER.items() for i in range(count)]
    if [(f['state'], f['index']) for f in frames] != expected:
        raise ValueError('missing or out-of-order poses')
    images = []
    previous = previous_state = None
    for frame in frames:
        state, index = frame['state'], frame['index']
        file = cache / f'{state}-{index}.png'
        if hashlib.sha256(file.read_bytes()).hexdigest() != frame['sha']:
            raise ValueError(f'cache checksum mismatch for {file.name}')
        with Image.open(file) as png:
            image = png.convert('RGBA')
        if image.size != (source['width'], source['height']):
            raise ValueError(f'unexpected frame size for {file.name}')
        metrics, previous = inspect_frame(image, previous=previous if state == previous_state else None)
        previous_state = state
        box = image.getchannel('A').getbbox()
        if not box or min(box[0], box[1], image.width - box[2], image.height - box[3]) < 2:
            raise ValueError(f'empty or clipped pose {file.name}')
        images.append((image, box))
        frame['visual_qa'] = metrics
    left = min(box[0] for _, box in images) - 2
    top = min(box[1] for _, box in images) - 2
    right = max(box[2] for _, box in images) + 2
    bottom = max(box[3] for _, box in images) + 2
    w, h = right - left, bottom - top
    columns = 8
    atlas = Image.new('RGBA', (columns * w, ((len(images) + columns - 1) // columns) * h))
    for i, (image, _) in enumerate(images):
        x, y = (i % columns) * w, (i // columns) * h
        atlas.paste(image.crop((left, top, right, bottom)), (x, y))
        frames[i]['rect'] = [x, y, w, h]
    output.mkdir(parents=True, exist_ok=False)
    unit = source['inputs'].get('unit', 'af37_kilicli_asker')
    atlas_path = output / ('m01.webp' if unit == 'af37_kilicli_asker' else 'atlas.webp')
    atlas.save(atlas_path, lossless=True, method=6, exact=True)
    with Image.open(atlas_path) as saved:
        if saved.mode != 'RGBA' or saved.tobytes() != atlas.tobytes():
            raise ValueError('atlas lost RGBA data after encoding')
    source['atlas'] = {
        'file': atlas_path.name,
        'sha256': hashlib.sha256(atlas_path.read_bytes()).hexdigest(),
        'size': atlas.size,
        'crop': [left, top, right, bottom],
        'anchor': [source['anchor'][0] - left, source['anchor'][1] - top],
    }
    (output / 'manifest.json').write_text(json.dumps(source, indent=2) + '\n')
    print(json.dumps(source['atlas']))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('cache', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    pack(args.cache, args.output)
