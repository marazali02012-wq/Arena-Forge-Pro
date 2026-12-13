const fs=require('node:fs'),crypto=require('node:crypto'),path=require('node:path');
const src=process.env.AFP_FOUR_HTML;
const dir=process.argv[2];
fs.mkdirSync(dir,{mode:0o700});
const duel=require('../../duel/referee.cjs').compile(src);
for(const [k,s] of [['arena',duel],['four',fs.readFileSync(src)]]){
 const data=require('../../lean327.cjs')(s);
 fs.writeFileSync(path.join(dir,k+'.html'),data,{mode:0o600,flag:'wx'});
 console.log(k,crypto.createHash('sha256').update(data).digest('hex'));
}
