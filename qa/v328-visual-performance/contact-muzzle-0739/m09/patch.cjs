const fs=require('node:fs'),a=require('node:assert/strict'),crypto=require('node:crypto');
const [input,output]=process.argv.slice(2);
const old=`    af285Dmg(u,t,u.atk*.7,true,'#ffd9a0');
    if(af285Stun(u,t,.6))t._af285Dizzy=t.stunUntil;
    af285Emit('hammer_smash',u,{x0:t.x,life:.45});`;
const next=`    const contactX=t.x,contactLane=t.lane,shield=t.absorb||0,ice=t._af264Ice||0;
    const dealt=af285Dmg(u,t,u.atk*.7,true,'#ffd9a0');
    const stunned=af285Stun(u,t,.6);
    if(stunned)t._af285Dizzy=t.stunUntil;
    if(dealt>0||stunned||(t.absorb||0)<shield||(t._af264Ice||0)<ice)
      afM09HammerContact.set(c,{x:contactX,lane:contactLane});
    af285Emit('hammer_smash',u,{x0:t.x,life:.45});`;
const x=`    if(gate)x=gate.x;`;
const y=`    if(gate)x=gate.x;
    const hammer=u.heroType==='af37_cuce_savasci'&&e.s===8&&when==='impact';
    const hammerContact=hammer&&afM09HammerContact.get(c);
    if(hammer&&!hammerContact)continue;
    if(hammerContact)x=hammerContact.x;`;
const lane='lane: frost ? contact.lane : gate ? gate.lane : beat ? c.lane : u.lane,';
const edit=[
 [`AF285_CONVERTED.add('af37_cuce_savasci');`,`const afM09HammerContact=new WeakMap();
AF285_CONVERTED.add('af37_cuce_savasci');`],
 [old,next],[x,y],[lane,'lane: hammerContact ? hammerContact.lane : frost ? contact.lane : gate ? gate.lane : beat ? c.lane : u.lane,']
];
function apply(s,rev){for(const [p,q] of edit){const [o,n]=rev?[q,p]:[p,q];a(s.indexOf(o)>=0&&s.indexOf(o)===s.lastIndexOf(o));s=s.replace(o,n);}return s;}
const src=fs.readFileSync(input,'utf8'),rev=process.argv.includes('--reverse'),out=apply(src,rev);
const sha=s=>crypto.createHash('sha256').update(s).digest('hex');
a.equal(sha(rev?out:src),'c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743');
a.equal(apply(out,!rev),src);fs.writeFileSync(output,out,{flag:'wx'});console.log(sha(out));
