from pathlib import Path
import hashlib,sys
src,dst=map(Path,sys.argv[1:3]);assert src.resolve()!=dst.resolve() and not dst.exists()
a=src.read_bytes();assert hashlib.sha256(a).hexdigest()=='43f96a1fdce9a8bde6dbabefc44a23efa8987d777acfe0163b167f151be7bcfd'
old=b' // One-time recognition of legitimately redeemed v3.60.181 pass rewards.\n const sp=profile?.seasonPass;'
new=b' // One-time recognition of legitimately redeemed v3.60.181 pass rewards.\n // Archived rewards at levels 15/25 were replaced; a level claim alone is no longer proof of old ownership.\n if(t!==\'af37_golge_suikastci\' && profile?.unlocked?.[t]!==true)return false;\n const sp=profile?.seasonPass;'
assert a.count(old)==1;b=a.replace(old,new,1);assert b.count(new)==1 and b.replace(new,old,1)==a
dst.write_bytes(b);print(hashlib.sha256(b).hexdigest())
