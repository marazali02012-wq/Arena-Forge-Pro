// RC wrapper: run Astra's kolosus/native.test.cjs unchanged except its exact p0 hash pin -> RC final hash.
const fs=require('fs'),path=require('path'),Module=require('module'),crypto=require('crypto');
const file=process.argv[2],html=process.env.AFP_HTML;
let code=fs.readFileSync(file,'utf8');const pin='345b71040e8859850ba5beacf18626a6066fb2fdb05974b0d9683eb3571b9393';
if(code.split(pin).length!==2)throw Error('pin not found once');
const rc=crypto.createHash('sha256').update(fs.readFileSync(html)).digest('hex');
if(rc!=='50bd17e865f7e82f5f4db4e9ad7aded102eb0970fe8a0856c2598ee1a222da96')throw Error('wrong pinned RC package');
code=code.replace(pin,rc);const m=new Module(file,module);m.filename=file;m.paths=Module._nodeModulePaths(path.dirname(file)).concat((process.env.NODE_PATH||'').split(':'));m._compile(code,file);
