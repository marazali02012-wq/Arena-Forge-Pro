"""M44 only: cast-local positive soul outcome authorizes original strip #0."""
from pathlib import Path
from hashlib import sha256
import sys
BASE='79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73'
TARGET='604f4e8e687d6f2b5c6ecd7eda97157ca44371fc162e9aa8c08ce5e6ae4995e1'
HUNKS=[(63298083,
  b"AF285_DEFS.af37_nekromanci={\n  group:6,role:'destek',status:'d\xc3\xb6n\xc3\xbc\xc5"
  b"\x9ft\xc3\xbcr\xc3\xbcld\xc3\xbc',name:'Ruh Pay\xc4\xb1',icon:'\xf0\x9f\x91\xbb',\n  cd:6,fi"
  b"rst:.4,wind:.43,cast:.34,rec:.23,sfx:['spell','dark'],\n  desc:'Yak\xc4\xb1ndaki d\xc3"
  b'\xbc\xc5\x9fm\xc3\xbc\xc5\x9f d\xc3\xbc\xc5\x9fmandan ruh \xc3\xa7eker. Yaral\xc4\xb1 dostuna'
  b" %16 can verir veya 7 saniye sava\xc5\x9fan bir ruh \xc3\xa7a\xc4\x9f\xc4\xb1r\xc4\xb1r.',"
  b'\n  plan(u){\n    const soul=AF285_SOULS.find(s=>!s.claimed&&s.until>elapsed&&s.team!==u.team&'
  b'&s.lane===u.lane&&Math.abs(s.x-u.x)<=.21);\n    return soul?{x:soul.x,data:{soul}}:null;\n  },'
  b'\n  check(u,c){const s=c.data.soul;return !s.claimed&&s.until>elapsed&&s.lane===u.lane&&Math.'
  b"abs(s.x-u.x)<=.24;},\n  onCast(u,c){af285Emit('ability_bolt',u,{x0:c.x,x1:u.x,life:this.cast,"
  b'a:4,b:.4});},\n  impact(u,c){\n    const soul=c.data.soul;if(!this.check(u,c))return;\n    '
  b'const friend=af285Wounded(u,.17,.86)[0];\n    if(friend){if(!(af327HealUnit(friend,friend.max'
  b"Hp*.16,u)>0))return;\n      af285Effect(u,'ability_burst',friend.x,.54,4,.75);\n    }else if(!"
  b'af285Spirit(u))return;\n    soul.claimed=true;\n  }\n};\n',
  b"const afM44SoulReceipt=new WeakSet();\nAF285_DEFS.af37_nekromanci={\n  group:6,role:'destek',s"
  b"tatus:'d\xc3\xb6n\xc3\xbc\xc5\x9ft\xc3\xbcr\xc3\xbcld\xc3\xbc',name:'Ruh Pay\xc4\xb1',icon"
  b":'\xf0\x9f\x91\xbb',\n  cd:6,first:.4,wind:.43,cast:.34,rec:.23,sfx:['spell','dark'],\n  desc:"
  b"'Yak\xc4\xb1ndaki d\xc3\xbc\xc5\x9fm\xc3\xbc\xc5\x9f d\xc3\xbc\xc5\x9fmandan ruh \xc3\xa7eke"
  b'r. Yaral\xc4\xb1 dostuna %16 can verir veya 7 saniye sava\xc5\x9fan bir ruh \xc3\xa7a\xc4'
  b"\x9f\xc4\xb1r\xc4\xb1r.',\n  plan(u){\n    const soul=AF285_SOULS.find(s=>!s.claimed&&s.until"
  b'>elapsed&&s.team!==u.team&&s.lane===u.lane&&Math.abs(s.x-u.x)<=.21);\n    return soul?{x:soul'
  b'.x,data:{soul}}:null;\n  },\n  check(u,c){const s=c.data.soul;return !s.claimed&&s.until>elaps'
  b"ed&&s.lane===u.lane&&Math.abs(s.x-u.x)<=.24;},\n  onCast(u,c){af285Emit('ability_bolt',u,{x0:"
  b'c.x,x1:u.x,life:this.cast,a:4,b:.4});},\n  impact(u,c){\n    const soul=c.data.soul;if(!this.c'
  b'heck(u,c))return;\n    const friend=af285Wounded(u,.17,.86)[0];\n    if(friend){if(!(af327Heal'
  b"Unit(friend,friend.maxHp*.16,u)>0))return;\n      af285Effect(u,'ability_burst',friend.x,.54,"
  b'4,.75);\n    }else if(!af285Spirit(u))return;\n    soul.claimed=true;\n    afM44SoulReceipt'
  b'.add(c);\n  }\n};\n'),
 (71224504,
  b"    const gateAtlas=u.heroType==='afn_kapi_ustasi'&&e.s===2&&when==='impact';",
  b"    if(u.heroType==='af37_nekromanci'&&e.s===0&&when==='impact'&&!afM44SoulReceipt.has(c))co"
  b"ntinue;\n    const gateAtlas=u.heroType==='afn_kapi_ustasi'&&e.s===2&&when==='impact';")]

def apply(data,reverse=False):
    base,target=(TARGET,BASE) if reverse else (BASE,TARGET)
    if sha256(data).hexdigest()!=base:raise ValueError('incorrect input')
    for _,old,new in (reversed(HUNKS) if reverse else HUNKS):
        if reverse:old,new=new,old
        if data.count(old)!=1:raise ValueError('nonunique hunk')
        data=data.replace(old,new,1)
    if sha256(data).hexdigest()!=target:raise ValueError('incorrect result')
    return data
if __name__=='__main__':
    args=sys.argv[1:]
    if len(args) not in (1,2) or len(args)==2 and args[1]!='--reverse':raise SystemExit('INPUT [--reverse]')
    sys.stdout.buffer.write(apply(Path(args[0]).read_bytes(),len(args)==2))
