from pathlib import Path
import json,sys
for variant,p in [('before',sys.argv[1]),('after',sys.argv[2])]:
 s=Path(p).read_text();obj=lambda m:json.JSONDecoder().raw_decode(s[s.index(m)+len(m):])[0];r=obj('const AF321_RIGS=');r.update(obj('Object.assign(AF321_RIGS,'));a=s.index('const AF321=(()=>{');b=s.index('\n})();',a)+len('\n})();');block=s[a:b].replace('return {RIGS,STYLE,register','return {build,weightsAt,af318SkinBegin,RIGS,STYLE,register');Path(__file__).with_name(variant+'.cjs').write_text('const AF321_RIGS='+json.dumps(r,separators=(',',':'))+';\n'+block+'\nmodule.exports=AF321;')
