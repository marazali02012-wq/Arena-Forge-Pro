'use strict';
// Claude 14.12.2026 · final 327-M client HTML: stock RC1.5 package 94a8747f → managed client (sunucu/rc1/client.cjs)
// → Doruk atomic stage+seal save (r3 = Dot r2 + scope fix; awaiting Dot's approval). Each step is pinned; writes a new file only.
// usage: node yayin/rc1/build-327m.cjs STOCK_index.html OUT.html
const fs=require('node:fs'),{createHash}=require('node:crypto');
const h=s=>createHash('sha256').update(s).digest('hex');
const {patch:managed}=require('../../sunucu/rc1/client.cjs'),doruk=require('./doruk-atomic-reward-r3.cjs');
const stock=fs.readFileSync(process.argv[2],'utf8');
if(h(stock)!=='94a8747f45e986498c8d38d91d1d527a26df0fb700a7c5883f64591a3afc21da')throw Error('wrong stock RC1.5 package');
const out=doruk(managed(stock));
fs.writeFileSync(process.argv[3],out,{flag:'wx',mode:0o600});
console.log(h(out));
