{
 const st=key._af321;
 const foot=(i)=>{
   const f=K.rig[i?'fR':'fL'],o=SH[i]*6;
   return [M[o]*f[0]+M[o+2]*f[1]+M[o+4],M[o+1]*f[0]+M[o+3]*f[1]+M[o+5]];
 };
 const feet=[foot(0),foot(1)];
 if(!e._qa)e._qa=feet;
 const i=st.p<.5?0:1;
 const tr=ctx.getTransform();
 const bias=tr.e/(tr.d*e.q/V[3])-V[4];
 const err=(e._qa[i][0]-feet[i][0])*V[0]+bias;
 key._qa={err,bias,plant:st.wW>.85&&st.p%0.5<st.sf,stamp:e.time};
}
