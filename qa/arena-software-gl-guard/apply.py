from pathlib import Path
import sys,hashlib
a,b=map(Path,sys.argv[1:]);s=a.read_bytes()
assert hashlib.sha256(s).hexdigest()=='1a9991638ddc1802f6105fa6137f207ea3d8da96c3dc87777f4cafb8a3c85771'
def sub(x,y,n=1):
 global s
 x=x.encode();assert s.count(x)==n,(x,s.count(x))
 s=s.replace(x,y.encode(),n)
sub('function glInit(){\n  if(glTried)return !!gl;glTried=true;',
'''function glInit(){
  // The forced Canvas path must not allocate a GL context while posing a sprite.
  if(window.__AF321_FORCE_2D===true)return false;
  if(glTried)return !!gl;glTried=true;''')
sub("    if(!gl)throw new Error('WebGL yok');",
"""    if(!gl)throw new Error('WebGL yok');
    // Prefer the existing fallback only for positively identified software WebGL.
    // Missing renderer hints and physical GPU drivers retain their original behavior.
    let rendererName='';
    try{
      const info=gl.getExtension('WEBGL_debug_renderer_info');
      rendererName=String((info&&gl.getParameter(info.UNMASKED_RENDERER_WEBGL))||gl.getParameter(gl.RENDERER)||'');
    }catch(_){}
    const software=/swiftshader|llvmpipe|softpipe|lavapipe|software rasterizer/i.test(rendererName);
    diag.rendererKind=software?'software':rendererName?'other':'unknown';
    if(software){diag.gl=false;diag.glError='software-webgl-canvas';gl=null;glCanvas=null;return false;}""")
sub("if(AF321.hasGL()&&af321Mode==='gl')","if(af321Mode==='gl'&&!window.__AF321_FORCE_2D&&AF321.hasGL())",2)
b.write_bytes(s);print(hashlib.sha256(s).hexdigest())
