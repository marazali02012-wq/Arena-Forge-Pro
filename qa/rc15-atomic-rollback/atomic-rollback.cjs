'use strict';
// QA generator only: produces SQL; never connects to a database.
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const pins={'rollback-journals.sql':'22c4307cfbf8b08bdd0274e6814355d44d3300b6','rollback.sql':'0ab69f5250480bf99d71978146d7a78aa1c51d6e','rc15-rollback-guard.cjs':'06a432ef9fe66730166d56127c2919497f1fb53a'};
function body(sql){
 if(typeof sql!=='string'||(sql.match(/^BEGIN;[ \t]*$/gm)||[]).length!==1||(sql.match(/^COMMIT;[ \t]*$/gm)||[]).length!==1||!/^COMMIT;\s*$/.test(sql.slice(sql.lastIndexOf('\nCOMMIT;')+1)))throw Error('unexpected transaction envelope');
 const out=sql.replace(/^BEGIN;[ \t]*$/m,'').replace(/^COMMIT;[ \t]*$/m,'');
 if(/^\s*(?:BEGIN|COMMIT|ROLLBACK|START TRANSACTION|END|ABORT)\s*;/im.test(out))throw Error('unexpected transaction boundary');
 return out.trim();
}
function compose(journals,core){return 'BEGIN;\n'+body(journals)+'\n'+body(core)+'\nCOMMIT;\n'}
function generate(dir,digest){
 if(!/^[a-f0-9]{64}$/.test(digest||''))throw Error('invalid baseline digest');
 const verified={};
 for(const [name,pin] of Object.entries(pins)){
  const file=path.resolve(dir,name),raw=fs.readFileSync(file);
  if(crypto.createHash('sha1').update('blob '+raw.length+'\0').update(raw).digest('hex')!==pin)throw Error('source changed: '+name+'; re-audit');
  verified[name]=raw.toString('utf8');
 }
 const m={exports:{}};
 new Function('require','module','exports',verified['rc15-rollback-guard.cjs'])(require,m,m.exports);
 const g=m.exports;
 const guarded=g.guarded(verified['rollback.sql'],digest,g.query,g.settings);
 return compose(verified['rollback-journals.sql'],guarded);
}
module.exports={compose,generate};
if(require.main===module){if(process.argv.length!==4)throw Error('usage: atomic-rollback.cjs RC1_DIR BASELINE_SHA256');process.stdout.write(generate(process.argv[2],process.argv[3]))}
