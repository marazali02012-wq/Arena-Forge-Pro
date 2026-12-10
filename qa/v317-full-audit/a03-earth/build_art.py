"""Build the reference-based A03 illustration candidate over exact Phase 28."""
import argparse
import base64
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
from zipfile import ZipFile

import numpy as np
from PIL import Image

BASE = 'c6d1b0db05a27bb5708ed4a031a57b2329aa3764f269d197eafea76148106e2c'
SHEET = 'b87f93cc27e6956e4f3e19bf14c2c8b2bd07fbbb93bff4c2009f49895f499c12'
MOTION = '53ed2e473015581e61bf87b95f3693eeb2f48f635f9864fb64af216e72b22b0f'
CELL = 224
MOTION_BASE = 201
HEIGHT = 145


def motion_frames(path):
    with ZipFile(path) as archive:
        manifest = json.loads(archive.read('manifest.json'))
        groups = {}
        for name, group in manifest['groups'].items():
            records = [(group['source'], group['sha256'])]
            records.extend((frame['file'], frame['sha256']) for frame in group['frames'])
            for file, checksum in records:
                if sha256(archive.read(file)).hexdigest() != checksum:
                    raise ValueError(f'A03 source checksum mismatch: {file}')
            if name in ('walk', 'attack'):
                if [frame['index'] for frame in group['frames']] != list(range(12)):
                    raise ValueError(f'Expected 12 ordered {name} frames')
                groups[name] = [Image.open(BytesIO(archive.read(frame['file']))).convert('RGBA')
                                for frame in group['frames']]
        return groups


def make_atlas(path, motion):
    source = Image.open(path).convert('RGBA')
    atlas = Image.new('RGBA', (CELL*4,CELL*9))
    frames = []
    for i in range(12):
        col,row=i%4,i//4
        image = source.crop((round(col*source.width/4),round(row*source.height/3),
                             round((col+1)*source.width/4),round((row+1)*source.height/3)))
        pixels = np.array(image)
        r,g,b = (pixels[:,:,ch].astype(float) for ch in range(3))
        excess = g-np.maximum(r,b)
        pixels[:,:,3] = np.minimum(pixels[:,:,3],np.clip((74-excess)*5,0,255)).astype('uint8')
        pixels[:,:,1] = np.minimum(g,np.maximum(r,b)+9).astype('uint8')
        image = Image.fromarray(pixels)
        bbox = image.getbbox()
        if not bbox or any((bbox[0]==0,bbox[1]==0,bbox[2]==image.width,bbox[3]==image.height)):
            raise ValueError(f'Frame {i} touches its cell edge; supply clean atlas spacing')
        frames.append(image.crop(bbox))
    scale = HEIGHT/np.median([frame.height for frame in frames[:4]])
    boxes = []
    for i,frame in enumerate(frames):
        frame = frame.resize((round(frame.width*scale),round(frame.height*scale)),Image.Resampling.LANCZOS)
        x,y=(CELL-frame.width)//2,CELL-frame.height
        if x<0 or y<0:
            raise ValueError(f'Frame {i} exceeds the fixed cell')
        atlas.alpha_composite(frame,(i%4*CELL+x,i//4*CELL+y))
        boxes.append([x,y,frame.width,frame.height,frame.height])
    for name, frames in motion_frames(motion).items():
        bounds = [frame.getbbox() for frame in frames]
        neutral = bounds if name == 'walk' else [bounds[0], bounds[-1]]
        scale = HEIGHT / np.median([b[3]-b[1] for b in neutral])
        pivot = np.median([(b[0]+b[2])/2 for b in neutral])
        for frame, box in zip(frames, bounds):
            left, top, right, bottom = box
            crop = frame.crop(box).resize((round((right-left)*scale),round((bottom-top)*scale)),
                                          Image.Resampling.LANCZOS)
            # Strike debris can extend below the sole. Register against the actor's half.
            sole = frame.crop((frame.width//2,0,frame.width,frame.height)).getbbox()[3]
            x = round(CELL/2+(left-pivot)*scale)
            y = MOTION_BASE+round((top-sole)*scale)
            if min(x,y)<0 or x+crop.width>CELL or y+crop.height>CELL:
                raise ValueError(f'{name} frame {len(boxes)} exceeds atlas cell: {(x,y,crop.size)}')
            i = len(boxes)
            atlas.alpha_composite(crop,(i%4*CELL+x,i//4*CELL+y))
            boxes.append([x,y,crop.width,crop.height,MOTION_BASE-y])
    stream=BytesIO()
    atlas.save(stream,'WEBP',lossless=True,method=6)
    return json.dumps({'src':'data:image/webp;base64,'+base64.b64encode(stream.getvalue()).decode(),
                       'boxes':boxes,'height':HEIGHT,'cell':CELL},separators=(',',':')).encode()


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for arg in ('base','sheet','motion','output'):
        p.add_argument(arg,type=Path)
    args=p.parse_args()
    data=args.base.read_bytes()
    if sha256(data).hexdigest()!=BASE:
        raise SystemExit('Expected exact Phase 28')
    if sha256(args.sheet.read_bytes()).hexdigest()!=SHEET:
        raise SystemExit('Expected the verified reference-based sheet')
    if sha256(args.motion.read_bytes()).hexdigest()!=MOTION:
        raise SystemExit('Expected the verified f881ce0 motion ZIP')
    render=Path(__file__).with_name('art.js').read_bytes().replace(b'__A03_ART_DATA__',make_atlas(args.sheet,args.motion))
    pairs=[
        (b'   if(battle)afBulkAtlasGet(type);',
         b'''   if(battle&&type==='afn_toprak_yarici')afA03LoadArt();
   if(battle)afBulkAtlasGet(type);'''),

        (b' function draw(u, ctx, now, x, y, px) {',render+b'\n function draw(u, ctx, now, x, y, px) {'),
        (b'   const candidateAtlas=afBulkDrawAtlas(u,now,attackAge,recovery,realWind);',
         b'''   if(type==='afn_toprak_yarici'&&!u._afBattleGhost&&u.hp>0){
     const art=afA03Art(ctx,u,st,now,x,y,px,alpha,facing,state,frame,moving,realWind,attackAge,recovery);
     if(art)return art;
   }
   const candidateAtlas=afBulkDrawAtlas(u,now,attackAge,recovery,realWind);'''),
    ]
    for old,new in pairs:
        if data.count(old)!=1:
            raise ValueError('A03 art anchor changed')
        data=data.replace(old,new,1)
    with args.output.open('xb') as file:
        file.write(data)
    print(sha256(data).hexdigest())


if __name__=='__main__':
    main()
