   // Melt faces are bright where they look toward the pool; all x coordinates stay inside its real radius.
   const flare=(.59+.41*energy)*fade;
   ctx.globalAlpha=flare;
   for(let j=0;j<9;j++){
    const x=-.76+j*.174,z=.43+.10*Math.sin(j*2.09),t=x+.105,w=x+.133;
    const P=A(x,.018,z),Q=A(t,.044+energy*.038,z-.17),R=A(w,.013,z-.112),S=A(x+.041,.014,z+.09);
    poly(j%2?'#ff9133':'#ffb84a',[P,Q,R,S]);
    const J=A(x+.047,.030,z-.054),K=A(t-.022,.055+energy*.04,z-.169);
    poly(energy>.26?'#ffea9d':'#ffd182',[P,J,K,Q]);
   }
