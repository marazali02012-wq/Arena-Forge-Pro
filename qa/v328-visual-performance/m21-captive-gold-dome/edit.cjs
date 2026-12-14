'use strict';
const grant="const afM21GrantReceipt=new WeakSet();";
const mark=`af285DomeOn(t,'gold');
    afM21GrantReceipt.add(c);`;
const mark2="af285DomeOn(a,'gold');n++;}";
const own="  const im=af285DomeImg(u._af285DomeC|0);if(!im)return;";
const other="      if(v===u||(v._af285DomeC|0)!==1||!(v._af285Dome>0)||v._af285DomeB>0&&elapsed-v._af285DomeB>=.42)continue;";
module.exports=[
 {old:grant,new:grant+"\nconst afM21DomeReceipts=new WeakMap();\nfunction afM21DomeOn(u){\n  af285DomeOn(u,'gold');\n  if(u._af285Dome===elapsed&&(u._af285DomeC|0)===1)afM21DomeReceipts.set(u,[u._af285Dome,u.absorbUntil,u._af285DomeM]);\n}\nfunction afM21DomeCaptured(u){\n  if(!(u._afp177CaptiveBy||u._afp177CaptiveUntil>elapsed)||(u._af285DomeC|0)!==1)return false;\n  const r=afM21DomeReceipts.get(u);\n  return !!r&&r[0]===u._af285Dome&&r[1]===u.absorbUntil&&r[2]===u._af285DomeM&&(u.absorb||0)<=r[2];\n}"},
 {old:mark,new:mark.replace("af285DomeOn(t,'gold')","afM21DomeOn(t)")},
 {old:mark2,new:mark2.replace("af285DomeOn(a,'gold')","afM21DomeOn(a)")},
 {old:own,new:"  if(afM21DomeCaptured(u))return;\n"+own},
 {old:other,new:other.replace("if(v===u||","if(v===u||afM21DomeCaptured(v)||")}
];
