"""Build the private A02 playable from the G04 HTML and verified source ZIP."""
import argparse
import base64
import hashlib
from io import BytesIO
import json
from pathlib import Path
from zipfile import ZipFile

import numpy as np
from PIL import Image, ImageEnhance
from scipy.ndimage import binary_dilation, label

STOCK = '94288aab232c8cac79231fd34aa474cab80f3d76756f90376e8cad36e0b14930'
SOURCE = 'd0ad405c63f0936ceab03a13ce02ef5746586ba85d37cf713c48577f0fb77af4'
CELL, BASE, HEIGHT = 128, 113, 88
STATES = {'idle': 'idle', 'walk': 'walk_alternative', 'attack_A': 'attack_A',
          'attack_B': 'attack_B', 'hurt': 'hurt', 'skill': 'skill'}


def digest(data):
    return hashlib.sha256(data).hexdigest()


def isolate(image):
    rgba = np.array(image.convert('RGBA'))
    components, _ = label(rgba[:, :, 3] >= 64)
    sizes = np.bincount(components.ravel())
    sizes[0] = 0
    body = components == sizes.argmax()
    y, x = np.where(body)
    rgba[:, :, 3] *= binary_dilation(body, iterations=2)
    return Image.fromarray(rgba), (x.min(), y.min(), x.max() + 1, y.max() + 1)


def make_atlas(source):
    states = {}
    with ZipFile(source) as archive:
        manifest = json.loads(archive.read('manifest.json'))
        for entry in manifest['sources']:
            records = [(entry['original'], entry['sha256'])]
            records += [(frame['file'], frame['sha256']) for frame in entry['frames']]
            for path, expected in records:
                if digest(archive.read(path)) != expected:
                    raise ValueError(f'Source checksum mismatch: {path}')
            states[entry['state']] = [Image.open(BytesIO(archive.read(frame['file'])))
                                     for frame in entry['frames']]
    if sum(map(len, states.values())) != 76:
        raise ValueError('Expected the complete 76-frame source')

    atlas = Image.new('RGBA', (8 * CELL, 8 * CELL))
    meta = {}
    index = 0
    for state, source_state in STATES.items():
        frames = [isolate(im) for im in states[source_state]]
        # Use one scale and horizontal registration for the entire take.
        refs = frames if state in ('idle', 'walk', 'hurt') else [frames[0]]
        height = np.median([b[3] - b[1] for _, b in refs])
        center = np.median([(b[0] + b[2]) / 2 for _, b in refs])
        scale = HEIGHT / height
        first = index
        bounds = []
        for im, box in frames:
            if state == 'walk':
                alpha = im.getchannel('A')
                im = ImageEnhance.Brightness(im).enhance(1.19)
                im.putalpha(alpha)
            crop = im.crop(im.getbbox())
            left, top, _, _ = im.getbbox()
            crop = crop.resize((round(crop.width * scale), round(crop.height * scale)),
                               Image.Resampling.LANCZOS)
            # Phase-local contact removes transparent padding and baseline drift.
            x = round(CELL / 2 + (left - center) * scale)
            y = BASE + round((top - box[3]) * scale)
            if x < 0 or y < 0 or x + crop.width > CELL or y + crop.height > CELL:
                raise ValueError(f'A02 frame exceeds cell: {state} {index-first}')
            atlas.alpha_composite(crop, (index % 8 * CELL + x, index // 8 * CELL + y))
            bounds.append([x, y, crop.width, crop.height])
            index += 1
        meta[state] = [first, bounds]
    payload = BytesIO()
    atlas.save(payload, 'WEBP', lossless=True, method=6)
    return {'src': 'data:image/webp;base64,' + base64.b64encode(payload.getvalue()).decode(),
            'states': meta, 'cell': CELL, 'base': BASE, 'height': HEIGHT}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('base', type=Path)
    parser.add_argument('source', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    html, archive = args.base.read_bytes(), args.source.read_bytes()
    if digest(html) != STOCK or digest(archive) != SOURCE:
        raise SystemExit('Expected verified G04 HTML and A02 source ZIP')
    hook = Path(__file__).with_name('render.js').read_bytes()
    atlas = json.dumps(make_atlas(BytesIO(archive)), separators=(',', ':')).encode()
    substitutions = [
        (b' function draw(u, ctx, now, x, y, px) {',
         hook.replace(b'__A02_ATLAS_PAYLOAD__', atlas) + b'\n function draw(u, ctx, now, x, y, px) {'),
        (b'   const candidateAtlas=afBulkDrawAtlas(u,now,attackAge,recovery,realWind);',
         b'''   if (type === 'afn_kok_titani' && !u._afBattleGhost) {
     const titan = afA02Draw(ctx, u, st, now, x, y, px, facing, alpha,
       state, frame, moving, realWind, attackAge, recovery);
     if (titan) return titan;
   }
   const candidateAtlas=afBulkDrawAtlas(u,now,attackAge,recovery,realWind);'''),
    ]
    for old, new in substitutions:
        if html.count(old) != 1:
            raise ValueError('A02 renderer anchor changed')
        html = html.replace(old, new, 1)
    args.output.write_bytes(html)
    print(digest(html))


if __name__ == '__main__':
    main()
