"""QA-only Echo settlement receipt UI fix. Exact reversible edits, no economy rule changes."""
import hashlib,sys,pathlib
BASES={'f67d6ec5d22a1ca8e5185166ff6266ab6b0f232d5fa61c85e27a4fc20717c29e','a210e0a485a74e3f230c08a88f881e245df6d1a1797c2dc165330862dc6ef4b4'}
EDITS=[
("    r.active=false;r.waiting=false;r.bossUnit=null;r.enemies.clear();", "    r.settlement=af203Settlement;\n    r.active=false;r.waiting=false;r.bossUnit=null;r.enemies.clear();"),
("sec:Math.round(elapsed),gain:{cups:arguments[2]?.__serverTrophy?.delta??(a.cups-b.cups)", "sec:Math.round(elapsed),echoSettlement:gameMode==='echo'?af203Run?.settlement:null,gain:{cups:arguments[2]?.__serverTrophy?.delta??(a.cups-b.cups)"),
("return {ok:true,win:won,credits:won?35+at*3:0,dust:won?2+(at%5===0?2:0):0,stage:", "return {ok:true,win:won,credits:won?Math.max(0,profile.credits-prevCredits):0,dust:won?2+(at%5===0?2:0):0,stage:"),
(" const a=start,b=readProfile(),g=(info&&info.gain)||{};\n if(!a||!b){", " const a=start,b=readProfile(),g=(info&&info.gain)||{};\n const echo=info?.mode==='echo'?info.echoSettlement:null;\n if((!a||!b)&&echo){return {cups:0,tp:0,season:0,tiles:echo.ok&&echo.win?[['coins','Kredi',num(echo.credits)],['potion','Yankı Özü',num(echo.dust)]].filter(t=>t[2]>0):[],modeKey:'echo'};}\n if(!a||!b){"),
("{const ed=num(b.afpEchoV1&&b.afpEchoV1.dust)-num(a.afpEchoV1&&a.afpEchoV1.dust);if(ed>0)", "{const ed=echo?(echo.ok&&echo.win?num(echo.dust):0):num(b.afpEchoV1&&b.afpEchoV1.dust)-num(a.afpEchoV1&&a.afpEchoV1.dust);if(ed>0)"),
("(isWin()?'Bu zaferde ek ödül yok':'Bu maçta ödül yok')", "(info?.mode==='echo'&&info.echoSettlement?.ok===false&&isWin()?'Kayıt başarısız; etkinlik ödülü verilmedi':isWin()?'Bu zaferde ek ödül yok':'Bu maçta ödül yok')")]
def apply(raw):
 assert hashlib.sha256(raw).hexdigest() in BASES
 s=raw.decode('utf8')
 for old,new in EDITS:
  assert s.count(old)==1 and new not in s,old[:80]
  s=s.replace(old,new)
 r=s
 for old,new in reversed(EDITS):
  assert r.count(new)==1
  r=r.replace(new,old)
 assert r.encode('utf8')==raw
 return s.encode('utf8')
if __name__=='__main__':
 x=apply(pathlib.Path(sys.argv[1]).read_bytes());f=pathlib.Path(sys.argv[2]);assert not f.exists();f.write_bytes(x);print(len(x),hashlib.sha256(x).hexdigest())
