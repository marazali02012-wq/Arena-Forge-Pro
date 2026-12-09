from pathlib import Path
import hashlib,sys
source,dest=map(Path,sys.argv[1:3])
x=source.read_bytes()
assert hashlib.sha256(x).hexdigest()=='1a487731ae145893ec6dcf94d1ac52675419b853f5545b0a1892f7f4698c98a9'
marker=b'</head>'
assert x.count(marker)==1
root='#battlePrepOverlay'*14
css=f"""<style id="af317-deck-room">
@media (orientation:landscape) and (min-width:700px) and (max-height:400px){{
{root}{{--d4-top:37px;--d4-coll:82px;--d4-foot:34px;--d4-gap:4px;}}
{root} .hmdDeckShell{{grid-template-columns:minmax(0,.28fr) minmax(0,.72fr)!important;}}
{root} #hmdCommanderName{{font-size:clamp(9px,1.43vw,12px)!important;white-space:nowrap!important;overflow:hidden!important;text-overflow:ellipsis!important;max-width:100%!important;}}
{root} .hmdActiveDeckPanel{{padding:15px 9px 3px!important;}}
{root} #hmdDeckSlots{{row-gap:7px!important;column-gap:12px!important;padding:4px 3px 1px 12px!important;}}
{root} #hmdDeckSlots>.hmdDeckSlot{{aspect-ratio:.94!important;}}
{root} .hmdCollectionPanel{{padding-top:1px!important;padding-bottom:1px!important;gap:2px!important;}}
{root} #hmdPoolGrid{{height:64px!important;padding-top:4px!important;padding-bottom:3px!important;}}
{root} #hmdPoolGrid>.hmdPoolCard{{height:57px!important;min-height:57px!important;flex-basis:46px!important;width:46px!important;min-width:46px!important;}}
}}
</style>
""".encode()
y=x.replace(marker,css+marker,1);assert y.replace(css,b'',1)==x
dest.write_bytes(y);print(hashlib.sha256(y).hexdigest())
