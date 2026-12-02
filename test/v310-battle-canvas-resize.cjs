'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const {createServer} = require('node:http');
const {chromium} = require('playwright');

const [source, out, expected, art = null, geometry = null] = process.argv.slice(2);
const marker = '})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const probe = `
window.af310CanvasQA=(()=>{
  const sample=()=>{
    const positions=[[.2,.32],[.34,.46],[.49,.57],[.63,.49],[.78,.58]];
    const rgb=positions.map(([x,y])=>Array.from(ctx.getImageData(Math.floor(canvas.width*x),Math.floor(canvas.height*y),1,1).data));
    return {width:canvas.width,height:canvas.height,visible:getComputedStyle(canvas).visibility,
      alpha:ctx.globalAlpha,rgb,lit:rgb.some(p=>p[3]>0&&Math.max(...p.slice(0,3))>45),
      time:elapsed,errors:window.__afDrawErrors||0};
  };
  return {
    begin(){
      window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;
      try{startGame('arena');}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false;}
      if(!playing)throw Error('arena did not start');
    },
    ready(key){return playing&&window.__AFPBattleSceneFrameReady&&sample().lit&&(!key||AFP295_STATE.activeKey===key);},
    stop(){if(af316Raf)cancelAnimationFrame(af316Raf);},
    sample,
    portalColumns(){
      const w=canvas.width,h=canvas.height;
      function columns(side){
        const left=Math.floor(w*(side===0?.048:.885)),width=Math.floor(w*.067);
        return AF_LANE_CENTERS.map(lane=>{
          const top=Math.floor(h*(lane-.065)),height=Math.floor(h*.062);
          const rgba=ctx.getImageData(left,top,width,height).data;
          let weight=0,total=0;
          for(let i=0;i<rgba.length;i+=4){
            const separation=side===0?rgba[i+2]-rgba[i]:rgba[i]-rgba[i+2];
            const saturated=Math.max(0,separation-47);
            weight+=saturated;
            total+=saturated*(left+(i/4)%width);
          }
          return weight>0?total/weight/w:null;
        });
      }
      return [columns(0),columns(1)];
    },
    viaResizeEvent(){window.dispatchEvent(new Event('resize'));return sample();},
    repaint(){draw(0);return sample();}
  };
})();
`;
async function run() {
  const html=fs.readFileSync(source,'utf8');
  assert.equal(html.split(marker).length,2);
  const instrumented=html.replace(marker,probe+marker);
  const server=createServer((req,res)=>{
    res.writeHead(200,{'Content-Type':'text/html; charset=utf-8'});
    res.end(instrumented);
  });
  await new Promise(resolve=>server.listen(0,'127.0.0.1',resolve));
  let browser;
  try {
    browser=await chromium.launch({args:['--no-sandbox']});
    const page=await browser.newPage({viewport:{width:740,height:360}});
    const errors=[];
    page.on('pageerror',error=>errors.push(String(error)));
    await page.addInitScript(()=>localStorage.setItem('afpFtueOffV1','1'));
    await page.route(/https?:\/\/(?!127\.0\.0\.1)/,route=>route.abort());
    await page.goto('http://127.0.0.1:'+server.address().port,{waitUntil:'load',timeout:120000});
    await page.waitForFunction(()=>window.afp309BootReady&&window.af310CanvasQA,{},{timeout:90000});
    const guest=page.locator('button[data-act=guest]').first();
    await guest.click();
    await guest.waitFor({state:'hidden'});
    await page.evaluate(()=>window.af310CanvasQA.begin());
    await page.waitForFunction(key=>window.af310CanvasQA.ready(key),art,{timeout:60000});
    await page.evaluate(()=>window.af310CanvasQA.stop());
    const before=await page.evaluate(()=>window.af310CanvasQA.repaint());
    assert.ok(before.lit&&before.visible==='visible','battle canvas must start visible');
    const columnsBefore=geometry==='aligned'?await page.evaluate(()=>window.af310CanvasQA.portalColumns()):null;
    await page.screenshot({path:path.join(out,'before.png')});
    const sameSize=await page.evaluate(()=>window.af310CanvasQA.viaResizeEvent());
    await page.screenshot({path:path.join(out,'same-size.png')});
    await page.evaluate(()=>window.af310CanvasQA.repaint());
    await page.setViewportSize({width:800,height:360});
    const changedSize=await page.evaluate(()=>window.af310CanvasQA.viaResizeEvent());
    await page.screenshot({path:path.join(out,'changed-size.png')});
    const recovered=await page.evaluate(()=>window.af310CanvasQA.repaint());
    await page.screenshot({path:path.join(out,'recovered.png')});
    const columnsAfter=geometry==='aligned'?await page.evaluate(()=>window.af310CanvasQA.portalColumns()):null;
    const results={before,sameSize,changedSize,recovered,columnsBefore,columnsAfter,errors};
    fs.writeFileSync(path.join(out,'results.json'),JSON.stringify(results,null,2));
    assert.ok(recovered.lit&&changedSize.width>before.width);
    if(geometry==='aligned'){
      for(const columns of [columnsBefore,columnsAfter]){
        for(const x of columns){
          assert.ok(x.every(Number.isFinite),'each portal must be visibly colored');
          assert.ok(Math.max(...x)-Math.min(...x)<=.006,'three portals must share one column');
        }
      }
    }
    assert.equal(sameSize.time,before.time);
    assert.equal(changedSize.time,before.time);
    assert.equal(recovered.errors,before.errors);
    assert.deepEqual(errors,[]);
    assert.equal(sameSize.lit,expected==='visible','same-size resize lost battlefield');
    assert.equal(changedSize.lit,expected==='visible','viewport resize lost battlefield');
    console.log('BATTLE_RESIZE',expected,JSON.stringify(results));
  }finally{
    await browser?.close();
    server.close();
  }
}
fs.mkdirSync(out,{recursive:true});
run().catch(error=>{console.error(error);process.exitCode=1;});
