const {openJournal}=require('./receipt.cjs');
const fs=require('node:fs'),os=require('node:os'),assert=require('node:assert/strict');
require('node:test')('restart and second writer preserve winner and ordered roster',t=>{
 const dir=fs.mkdtempSync(os.tmpdir()+'/colossus-');
 const open=()=>openJournal(dir+'/result.db');
 const players=['a','b','c','d'],first=open(),other=open();
 t.after(()=>{other.close();fs.rmSync(dir,{recursive:true})});
 assert.equal(first.commit('match',players,'A').applied,true);
 first.close();
 const restarted=open();
 assert.equal(restarted.commit('match',players,'A').applied,false);
 restarted.close();
 assert.throws(()=>other.commit('match',players,'B'),/conflicting/);
 assert.throws(()=>other.commit('match',players.toReversed(),'A'),/conflicting/);
 assert.throws(()=>other.commit('other',['a','b','a','d'],'draw'),/invalid/);
 assert.equal(other.commit('other',players,'draw').applied,true);
});
