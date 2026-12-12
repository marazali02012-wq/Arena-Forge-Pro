// RC wrapper: run Astra's kolosus/native.test.cjs unchanged except its exact p0 hash pin -> RC final hash.
const fs=require('fs'),path=require('path'),Module=require('module'),crypto=require('crypto');
const file=process.argv[2],html=process.env.AFP_HTML;
let code=fs.readFileSync(file,'utf8');const pin='345b71040e8859850ba5beacf18626a6066fb2fdb05974b0d9683eb3571b9393';
if(code.split(pin).length!==2)throw Error('pin not found once');
const rc=crypto.createHash('sha256').update(fs.readFileSync(html)).digest('hex');
if(rc!=='a02d7bb962c263f5c4e71d76149d4f9615b18883c9b6456adbfb0552570f409f')throw Error('wrong pinned RC package');
code=code.replace(pin,rc);const m=new Module(file,module);m.filename=file;m.paths=Module._nodeModulePaths(path.dirname(file)).concat((process.env.NODE_PATH||'').split(':'));m._compile(code,file);
