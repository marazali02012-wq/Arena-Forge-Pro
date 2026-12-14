'use strict';
// Exact RC1.5 QA client: stock -> managed client -> Dot's independently verified scoped Doruk R3 -> R4 result display.
// Usage: node yayin/rc1/build-327m.cjs STOCK_index.html OUT.html
const fs=require('node:fs'),{createHash}=require('node:crypto');
const h=s=>createHash('sha256').update(s).digest('hex');
const {patch:managed}=require('../../sunucu/rc1/client.cjs');
const doruk=require('../../qa/dot-rc15-independent-audit/doruk-atomic-reward-601-r3.cjs');
const resultFix=require('../../qa/dot-rc15-independent-audit/doruk-result-601-r4.cjs');
const stock=fs.readFileSync(process.argv[2],'utf8');
if(h(stock)!=='94a8747f45e986498c8d38d91d1d527a26df0fb700a7c5883f64591a3afc21da')throw Error('wrong stock RC1.5 package');
const mid=managed(stock);
if(h(mid)!=='bde23bbdc67d641790646c434cac67abfea3357e4966c1ead09f76eff2140d88')throw Error('wrong managed RC1.5 base');
const r3=doruk(mid);
if(h(r3)!=='1ea980703be1f7db37f93bbd89c9a4dbb24bbd88bbe8acf4c147257724b6654e')throw Error('wrong Doruk R3 candidate output');
const out=resultFix(r3);
if(h(out)!=='c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743')throw Error('wrong Doruk R4 candidate output');
fs.writeFileSync(process.argv[3],out,{flag:'wx',mode:0o600});
console.log(h(out));
