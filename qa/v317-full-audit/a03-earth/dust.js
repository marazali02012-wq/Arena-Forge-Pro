    ctx.strokeStyle='#453022';ctx.lineWidth=Math.max(1,w*.015);
    ctx.beginPath();
    ctx.moveTo(-w*.50,1);ctx.lineTo(-w*.29,-3);ctx.lineTo(-w*.22,2);
    ctx.lineTo(-w*.08,-1);ctx.lineTo(w*.15,4);ctx.lineTo(w*.39,0);
    ctx.moveTo(w*.15,4);ctx.lineTo(w*.24,7);ctx.lineTo(w*.36,7);
    ctx.stroke();
    ctx.drawImage(image,(frame%4)*128,Math.floor(frame/4)*128,128,128,-w/2,-h*112/128,w,h);
    const alpha=ctx.globalAlpha;
    for(let i=0;i<4;i++){
      const life=(p*3+i*.27)%1;
      const dx=w*(.04+.39*life)+w*i*.025,dy=-h*(.10+.46*Math.sin(life*Math.PI));
      ctx.globalAlpha=alpha*(1-life)*.72;
      ctx.fillStyle=i%2?'#c39a73':'#80634d';
      ctx.beginPath();
      ctx.ellipse(dx,dy,2+life*4,1+life*2,0,0,Math.PI*2);
      ctx.fill();
    }
