from pathlib import Path
import hashlib,sys
src=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(src).hexdigest()=='5f11ee98d4519d43a46b8df90bee6265b993506f764ac3de39b0986e0d9ada23'
def rep(a,b):
 global src
 a,b=a.encode(),b.encode()
 assert src.count(a)==1,(a,src.count(a))
 src=src.replace(a,b)
rep("""function af285GuardianPending(){
  const level=""","""function afHeroicDarkBossPending(){
  if(gameMode!=='duel'||af35MatchKind!=='dark'||!af263DuelBossDef()||af36Run.bossKilled)return false;
  return !af36Run.bossSpawned||units.some(u=>u.team==='enemy'&&u.isBoss&&u.hp>0);
}
function af285GuardianPending(){
  if(afHeroicDarkBossPending())return true;
  const level=""")
rep("showNotice(guardian?'Rakip portalı kalkanlı. Önce muhafızı yen.':",
    "showNotice(guardian?(afHeroicDarkBossPending()?'Rakip portalı kalkanlı. Önce Karanlık Geçit bossunu yen.':'Rakip portalı kalkanlı. Önce muhafızı yen.'):")
rep("endGame(false,'Süre doldu. Muhafız hâlâ ayakta.',{title:'MUHAFIZ YENİLEMEDİ'});",
    """const dark=afHeroicDarkBossPending();
      endGame(false,dark?'Süre doldu. Karanlık Geçit bossu hâlâ ayakta.':'Süre doldu. Muhafız hâlâ ayakta.',{title:dark?'BOSS YENİLEMEDİ':'MUHAFIZ YENİLEMEDİ'});""")
rep("(gameMode==='duel'?'Düello portallarının ortak canı tükendi.':'Portalların düştü.",
    "(gameMode==='duel'&&!window.__AFPDisguisedArena?'Düello portallarının ortak canı tükendi.':'Portalların düştü.")
Path(sys.argv[2]).write_bytes(src)
