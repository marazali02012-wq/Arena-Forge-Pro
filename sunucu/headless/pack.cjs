'use strict';
// Build step (offline, never on Render): turn the pinned referee into a small script bundle.
// The output is derived from private source. Keep it out of every public repository.
const fs=require('fs'),crypto=require('crypto'),path=require('path');
const {extract}=require('./vm-referee.cjs');
const REFEREE='35ebb6a9a465aabe3f062fb00fbceb32c11d3098cb1a628bd27c5ec83798403b';
const [src,outDir]=process.argv.slice(2);
if(!src||!outDir)throw Error('usage: node pack.cjs referee.html OUT_DIR');
const raw=fs.readFileSync(src);
if(crypto.createHash('sha256').update(raw).digest('hex')!==REFEREE)throw Error('wrong referee build');
fs.mkdirSync(outDir,{recursive:true,mode:0o700});
const sources={four:raw.toString('utf8'),arena:require('../duel/referee.cjs').compile(src)};
for(const [mode,html] of Object.entries(sources)){
 const scripts=extract(html);
 const body=JSON.stringify({referee:REFEREE,mode,scripts});
 const file=path.join(outDir,mode+'.engine.json');
 fs.writeFileSync(file,body,{mode:0o600});
 console.log(mode,file,body.length,crypto.createHash('sha256').update(body).digest('hex'));
}
