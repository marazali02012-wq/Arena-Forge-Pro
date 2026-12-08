from pathlib import Path
import sys,hashlib
src, dst = map(Path,sys.argv[1:3])
s=src.read_bytes()
assert hashlib.sha256(s).hexdigest()=='bec808764cd6a2eb734a62771a59eb60156dd6935b283e0df1e4b0f37c7245f8'
old="""function af310ArcherVisualDX(u,px){
  if(!playing||!u||u._afBattleGhost||u.hp<=0||u.heroType!=='af37_orman_okcu'||!u._af214GroupMember||u._afSkeletonCloneSide!==1||!u._af290Group)return 0;
  const front=units.find(v=>v!==u&&v.hp>0&&v.heroType===u.heroType&&v.team===u.team&&v.lane===u.lane&&v._af290Group===u._af290Group&&v._afSkeletonCloneSide===-1);"""
new="""function af310ArcherVisualDX(u,px){
  if(!playing||!u||u._afBattleGhost||u.hp<=0||u.heroType!=='af37_orman_okcu'||!u._af214GroupMember||u._afSkeletonCloneSide!==1)return 0;
  const key=u._af290Group||u.af310BowGroup;
  if(!key)return 0;
  const front=units.find(v=>v!==u&&v.hp>0&&v.heroType===u.heroType&&v.team===u.team&&v.lane===u.lane&&(v._af290Group||v.af310BowGroup)===key&&v._afSkeletonCloneSide===-1);"""
entry="      if(u._afTgt?.hp>0)item.attackTargetId=af330Uid(u._afTgt);"
tx=r"""      // Read-only formation identity for the second client's archer art; not a combat group.
      if(item.type==='af37_orman_okcu'&&u._af214GroupMember===true&&(u._afSkeletonCloneSide===1||u._afSkeletonCloneSide===-1)){
        const m=/^group-(?:ally|enemy)-(\d{1,8})$/.exec(u._af290Group||'');
        if(m&&Number(m[1])>0)item.af310BowGroup=Number(m[1]);
      }
"""+entry
read="      u.af291Captor=clamp(raw.af291Captor,0,100000000,0);"
rx="""      u.af310BowGroup=u.heroType==='af37_orman_okcu'&&raw._af214GroupMember===true&&
        (raw._afSkeletonCloneSide===1||raw._afSkeletonCloneSide===-1)&&Number.isSafeInteger(raw.af310BowGroup)&&
        raw.af310BowGroup>0&&raw.af310BowGroup<=99999999?raw.af310BowGroup:0;
"""+read
changes=[(old,new),(entry,tx),(read,rx)]
b=s
for a,c in changes:
 assert b.count(a.encode())==1,a
 b=b.replace(a.encode(),c.encode(),1)
r=b
for a,c in reversed(changes):
 assert r.count(c.encode())==1
 r=r.replace(c.encode(),a.encode(),1)
assert r==s
dst.write_bytes(b)
print(hashlib.sha256(b).hexdigest())
