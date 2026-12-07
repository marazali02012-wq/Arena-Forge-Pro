from pathlib import Path
import hashlib, sys

src, dst = map(Path, sys.argv[1:])
raw = src.read_bytes()
allowed = {
    "eb8c33ed20e50ef01ac65431a21b3ae9b1036fdb16db80757f10719b1c5a1433",
    "fba8489ce35a9a104d56a5dcf45ec0c3c3fcbaf0d0768f83560859be74a374ae",
}
assert hashlib.sha256(raw).hexdigest() in allowed, "Unexpected game source"
style = b"#af207Mount{position:absolute;inset:0;overflow:hidden}"
fixed = b"#af207Mount{position:absolute;top:0;right:0;bottom:0;left:0;inset:0;overflow:hidden}"
marker = b" const resources=[\n  ['road','Kupa Yolu','trophy'"
sub = rb""" // Chrome/WebView predating inset or dynamic viewport units uses equivalent legacy layout properties.
 let homeStyle=styleText;
 if(!CSS.supports('inset','0px'))homeStyle=homeStyle.replace(/(^|[;{])(\s*)inset\s*:\s*([^;{}]+)(?=[;}])/g,function(all,pre,ws,value){
   var parts=[],token='',depth=0;
   for(var i=0;i<value.length;i++){var ch=value.charAt(i);if(ch==='(')depth++;if(ch===')')depth--;if(/\s/.test(ch)&&!depth){if(token){parts.push(token);token='';}}else token+=ch;}
   if(token)parts.push(token);
   if(!parts.length||parts.length>4)return all;
   var top=parts[0],right=parts[1]||top,bottom=parts[2]||top,left=parts[3]||right;
   return pre+ws+'top:'+top+';right:'+right+';bottom:'+bottom+';left:'+left;
 });
 if(!CSS.supports('height','100dvh'))homeStyle=homeStyle.replace(/(\d)dvh\b/g,'$1vh');
 // The reference home container fills the viewport; its older-WebView legacy units are equivalent.
 if(!CSS.supports('width','1cqw'))homeStyle=homeStyle.replace(/(\d)cqw\b/g,'$1vw');
 if(!CSS.supports('height','1cqh'))homeStyle=homeStyle.replace(/(\d)cqh\b/g,'$1vh');
""" + marker
needle = b" root.innerHTML='<style>'+styleText+'</style><svg"
outneedle = b" root.innerHTML='<style>'+homeStyle+'</style><svg"
cut = b'<script id="af207-home-ui">'
a,b = raw.split(cut)
b,c = b.split(b'</script>',1)
assert a.count(style)==1 and b.count(marker)==1 and b.count(needle)==1
q = a.replace(style,fixed,1)+cut+b.replace(marker,sub,1).replace(needle,outneedle,1)+b'</script>'+c
assert q.replace(fixed,style,1).replace(sub,marker,1).replace(outneedle,needle,1)==raw
dst.write_bytes(q)
print(hashlib.sha256(q).hexdigest())
