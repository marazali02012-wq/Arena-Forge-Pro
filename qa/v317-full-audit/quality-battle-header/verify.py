import json
from pathlib import Path
from PIL import Image

def read(folder, sha):
    d=json.loads((Path(folder)/'entry.json').read_text())
    assert d['sha256']==sha
    assert [r['width'] for r in d['rows']]==[740,800]
    return d['rows']

stock=read('stock','7c8ce8badbd2c22fc9174135bd0a1cfffc70c7f767b7322e0582c0ca4e9d52fe')
fixed=read('fixed','54025e57e5bb647e29f7d74cfe2e37bba028cfa68120193c437afae3aac438e4')
rows=[]
for old,new in zip(stock,fixed):
    assert not old['errors'] and not new['errors']
    assert old['ticks'][0]!=old['ticks'][1] and new['ticks'][0]!=new['ticks'][1]
    oh,nh=old['header'],new['header']
    hud='#duelHeader'
    assert oh[hud]['overflow']=='hidden' and nh[hud]['clip']=='inset(0px 0px -10px)'
    assert nh[hud]['overflow']=='visible'
    old_bottom=oh[hud]['y']+oh[hud]['h']
    for side in ('home','enemy'):
        profile='.duelProfile.'+side
        name=profile+' .af327CmdName'
        assert oh[profile]['overflow']=='hidden' and nh[profile]['clip']==nh[hud]['clip']
        assert oh[name]['inkBottom']>old_bottom
        assert nh[name]['inkBottom']<=old_bottom+10
        assert nh[name]['text'].endswith('SV 1')
        assert nh[profile+' .duelInfo']['overflow']=='hidden'
    for field in ('controls','header'):
        for k,o in old[field].items():
            n=new[field][k]
            # Exact card, spell, portal and HUD boxes; commander name width may depend on hero.
            keys='ywh' if field=='controls' else 'yh'
            for axis in ('xywh' if field=='controls' else keys):
                assert abs(n[axis]-o[axis])<0.1,(k,axis,n[axis],o[axis])
    # Rendered confirmation: orange commander glyph pixels actually appear on the
    # row beneath the former crop boundary, not just in the DOM geometry.
    name=nh['.duelProfile.home .af327CmdName']
    box=(int(name['x']),int(old_bottom)+1,int(name['x']+name['w']),int(old_bottom+8))
    def orange(folder):
        im=Image.open(Path(folder)/f"{new['width']}-entry-1.png").convert('RGB').crop(box)
        return sum(r>130 and 1.65*g<r and g>30 and r>2.1*b for r,g,b in im.getdata())
    before,after=orange('stock'),orange('fixed')
    assert after>before+10,(new['width'],box,before,after)
    rows.append({'width':new['width'],'old_clip_bottom':old_bottom,'new_clip_bottom':old_bottom+10,
                 'home_glyph_bottom':nh['.duelProfile.home .af327CmdName']['inkBottom'],
                 'enemy_glyph_bottom':nh['.duelProfile.enemy .af327CmdName']['inkBottom'],
                 'orange_pixels_in_restored_row':[before,after],'unchanged_hud_boxes':10,
                 'timer':new['ticks'],'errors':new['errors']})
print(json.dumps(rows,indent=2))
