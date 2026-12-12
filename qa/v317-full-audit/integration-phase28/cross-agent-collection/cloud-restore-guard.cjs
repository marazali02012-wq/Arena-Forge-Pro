'use strict';
// Reversible candidate, exact RC1.2 HTML only. No network or live DB.
const fs=require('node:fs'),crypto=require('node:crypto'),assert=require('node:assert/strict');
const base='40c5bc0017bde06d0f73fe704282cc500dd4f326236685a88f81dd2e55e6888e';
const edits=[
 ["    return Array.isArray(rows)&&rows[0]?rows[0]:null;",`    if(!Array.isArray(rows)||rows.length>1)throw new Error('Bulut kayıt listesi geçersiz; yerel kayıt korundu.');
    if(!rows.length)return null;
    const head=rows[0];
    if(!head||!Number.isSafeInteger(head.save_revision)||head.save_revision<1||!Number.isSafeInteger(head.level)||head.level<1||!Number.isSafeInteger(head.coins)||head.coins<0)
      throw new Error('Bulut kayıt özeti geçersiz; yerel kayıt korundu.');
    return head;`],
 ["    const row=Array.isArray(rows)?rows[0]:null;\n    if(!row){setStatus('Bu hesap için henüz bulut yedeği yok. Önce “Buluta yedekle” düğmesine bas.');return;}",`    if(!Array.isArray(rows)||rows.length>1|| (rows.length===1&&!rows[0]))throw new Error('Bulut kayıt listesi geçersiz; yerel kayıt korundu.');
    const row=rows[0];
    if(!row){setStatus('Bu hesap için henüz bulut yedeği yok. Önce “Buluta yedekle” düğmesine bas.');return;}`],
 ["    const ok=skipConfirm===true||confirm('DİKKAT: Buluttaki kayıt bu cihazdaki ilerlemenin yerine geçecek.",`    if(!Number.isSafeInteger(row.save_revision)||row.save_revision<1||!Number.isSafeInteger(row.level)||row.level<1||!Number.isSafeInteger(row.coins)||row.coins<0||remote.level!==row.level||remote.credits!==row.coins)
      throw new Error('Bulut kayıt sürümü, seviye veya kredi tutarsız. Yerel kayıt değiştirilmedi.');
    const ok=skipConfirm===true||confirm('DİKKAT: Buluttaki kayıt bu cihazdaki ilerlemenin yerine geçecek.`]
];
const hash=s=>crypto.createHash('sha256').update(s).digest('hex');
function transform(src,reverse=false){
 if(!reverse)assert.equal(hash(src),base,'wrong RC1.2 input');
 for(const [a,b] of edits){const [from,to]=reverse?[b,a]:[a,b];assert.equal(src.split(from).length,2,'anchor not unique');src=src.replace(from,()=>to);}
 if(reverse)assert.equal(hash(src),base,'reverse did not restore exact RC1.2');
 return src;
}
module.exports={transform,hash,base};
if(require.main===module){const [mode,input,output]=process.argv.slice(2);assert.ok(['apply','reverse'].includes(mode));fs.writeFileSync(output,transform(fs.readFileSync(input,'utf8'),mode==='reverse'),{flag:'wx',mode:0o600});}
