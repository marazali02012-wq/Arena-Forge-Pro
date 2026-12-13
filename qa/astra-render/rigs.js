// Exercise available backing meshes without switching any live unit's renderer.
()=>{
 const A=lab.engine,c=document.createElement('canvas'),g=c.getContext('2d');
 c.width=c.height=240;
 const rows=[];
 for(const id of gait.types()){
   const K=A.get(id);
   if(!K?.mesh)continue;
   const scale=70/K.Hs;
   const row={id,frames:0,maxError:0,stance:0,visible:true};
   for(const dir of [-1,1]){
     const st=A.newState(),key={_af321:st,lane:0};
     for(let n=0;n<16;n++){
       const X=120+dir*(n-8),t=n/60;
       st.lastT=t;
       const M=A.pose(K,st,{t,dt:1/60,X,k:scale,facing:dir,vCss:60,pxCss:70,
         eng:false,hits:0,hp:100,flash:0,cd:.3,period:1,hitAt:-9,flight:.12,lunge:0});
       const V=A.view(K,X,170,scale,dir*K.rig.f);
       g.clearRect(0,0,240,240);
       A.begin();
       const ok=A.skin2D(g,K,M,V,1,null,null,key,[st.P.cx,st.P.cy]);
       row.frames+=Number(ok);
       if(key._qa?.plant){
         row.stance++;
         row.maxError=Math.max(row.maxError,Math.abs(key._qa.err));
       }
       if(n===15)row.visible&&=g.getImageData(0,0,240,240).data.some((v,i)=>i%4===3&&v>128);
     }
   }
   rows.push(row);
 }
 return rows;
}
