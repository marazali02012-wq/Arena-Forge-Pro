const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const s=fs.readFileSync(process.argv[2],'utf8');const g=s.indexOf('<script id="AFP_GUIDE">'),i=s.indexOf('const STEPS={',g),j=s.indexOf('\n};',i)+3;
assert(g>=0&&i>g&&j>i);
const x=vm.runInNewContext(s.slice(i,j)+'\nSTEPS[1].view("home").text');
assert(!/portal|zafer/i.test(x),'chest guide incorrectly claims a specific match outcome');
assert(/sand[ıi][kğ].*haz[ıi]r/i.test(x)&&x.includes('SANDIKLAR'),x);console.log(x);
