from pathlib import Path
import sys
src=Path(sys.argv[1]).read_bytes()
def sub(a,b):
 global src
 a,b=a.encode(),b.encode()
 assert src.count(a)==1,a
 src=src.replace(a,b)
# Reject expensive software WebGL only: retain real GPU and existing Canvas path.
sub("if(!gl)throw new Error('WebGL yok');", """if(!gl)throw new Error('WebGL yok');
    try{
      const ext=gl.getExtension('WEBGL_debug_renderer_info');
      const name=ext?gl.getParameter(ext.UNMASKED_RENDERER_WEBGL):gl.getParameter(gl.RENDERER);
      if(/swiftshader|llvmpipe|lavapipe|software rasterizer|microsoft basic render/i.test(name||'')){
        diag.softwareGL=true;
        const lose=gl.getExtension('WEBGL_lose_context');if(lose)lose.loseContext();
        gl=null;glCanvas=null;diag.gl=false;return false;
      }
    }catch(_){}""")
# Allow low mode and adaptive resolution to actually reach 1:1 instead of getting stuck at 1.5x.
sub("const DPR_STEPS=[2.5,2.25,2,1.75,1.5];let dprLevel=0;", "const DPR_STEPS=[2.5,2.25,2,1.75,1.5,1.25,1];let dprLevel=0;")
sub("function preferredDPR(){const dev=Math.max(1.5,window.devicePixelRatio||1);return Math.max(1.5,Math.min(dev,DPR_STEPS[dprLevel]));}", """function preferredDPR(low=false){
  const dev=Math.max(1,window.devicePixelRatio||1);
  return Math.min(dev,DPR_STEPS[dprLevel],low?1.25:2.5);
}""")
sub("function degradeDPR(){if(dprLevel<DPR_STEPS.length-1){dprLevel++;return true;}return false;}", """function degradeDPR(low=false){
  const before=preferredDPR(low);
  while(dprLevel<DPR_STEPS.length-1){dprLevel++;if(preferredDPR(low)<before-.01)return true;}
  return false;
}""")
# Capture real long gaps too (but ignore time spent in background/between battles).
sub("if(iv>0&&iv<250)af321IvEma=af321IvEma?af321IvEma+(iv-af321IvEma)*.05:iv;",
    "if(iv>0&&iv<1000){const frameGap=Math.min(150,iv);af321IvEma=af321IvEma?af321IvEma+(frameGap-af321IvEma)*.05:frameGap;}")
sub("?AF321.preferredDPR():Math.min", "?AF321.preferredDPR(LOW_POWER_DEVICE):Math.min")
sub("if(AF321.degradeDPR()){", "if(AF321.degradeDPR(LOW_POWER_DEVICE)){")
sub("DPR',AF321.preferredDPR());", "DPR',AF321.preferredDPR(LOW_POWER_DEVICE));")
Path(sys.argv[2]).write_bytes(src)
