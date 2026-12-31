// Background worker: turns a room's depth picture into a 3D surface.
// Where one thing stands in front of another, the surface is cut, and the part hidden behind it is filled in from its surroundings.
const GAP=.03,DEEP=60,FAR=1500;
onmessage=({data:{id,px,DW,DH,W,H}})=>{
 const N=W*H,V=new Float32Array(N);   // 1/distance: nearer is larger
 for(let y=0;y<H;y++)for(let x=0;x<W;x++){const k=(((y+.5)/H*DH|0)*DW+((x+.5)/W*DW|0))*4;V[y*W+x]=Math.max(1/FAR,(px[k]*256+px[k+1])/65535/.35)}
 const go=[[1,0],[-1,0],[0,1],[0,-1]],at=(x,y)=>y*W+(x+W)%W;
 // grow every front edge by two steps so it carries its own soft outline
 let F=V;for(let g=0;g<2;g++){const V=F;F=V.slice();for(let y=1;y<H-1;y++)for(let x=0;x<W;x++){const p=y*W+x;let m=V[p];for(const[a,b]of go){const q=V[at(x+a,y+b)];if(q-V[p]>GAP&&q>m)m=q}F[p]=m}}
 // spread what lies behind each edge inwards, repeating the strip beside the edge so nothing out of place appears
 const from=new Int32Array(N).fill(-1),src=new Int32Array(N).fill(-1),when=new Int8Array(N).fill(-1);const own=new Uint8Array(N);let edge=[];
 // surfaces that sit directly behind something keep their own colour there, so nothing further away shows through
 let rim=[];for(let y=1;y<H-1;y++)for(let x=0;x<W;x++){const p=y*W+x;for(const[a,b]of go)if(F[at(x+a,y+b)]-F[p]>GAP){own[p]=1;rim.push(p);break}}
 for(let n=0;n<4;n++){const next=[];for(const p of rim){const x=p%W,y=p/W|0;if(y<2||y>H-3)continue;for(const[a,b]of go){const q=at(x+a,y+b);if(!own[q]&&Math.abs(F[q]-F[p])<GAP){own[q]=1;next.push(q)}}}rim=next}

 for(let y=1;y<H-1;y++)for(let x=0;x<W;x++){const p=y*W+x;for(const[a,b]of go){const q=at(x+a,y+b);if(F[q]-F[p]>GAP&&!own[q]){if(from[q]<0)edge.push(q);if(from[q]<0||F[p]>F[from[q]])from[q]=p}}}
 for(let n=0;n<DEEP&&edge.length;n++){const next=[];for(const p of edge){const x=p%W,y=p/W|0,s=from[p];for(const[a,b]of go){if(y+b<1||y+b>H-2)continue;const q=at(x+a,y+b);if(own[q]||F[q]-F[s]<=GAP)continue;if(from[q]<0){from[q]=s;when[q]=n;next.push(q)}else if(when[q]===n&&F[s]>F[from[q]])from[q]=s}}edge=next}
 for(let p=0;p<N;p++){const s=from[p];if(s<0)continue;const sx=s%W,sy=s/W|0;let dx=sx-p%W;if(dx>W/2)dx-=W;if(dx<-W/2)dx+=W;const dy=sy-(p/W|0),far=Math.hypot(dx,dy)||1,back=(1+Math.abs((far+5)%10-5))/far,my=Math.round(sy+dy*back),mx=Math.round(sx+dx*back),m=my>0&&my<H-1?at(mx+W,my):s;src[p]=Math.abs(F[m]-F[s])<GAP*.7&&from[m]<0?m:s}
 const w=W+1,h=H+2,o=new Float32Array(w*h*12),B=new Float32Array(w*h),A=new Float32Array(w*h),band=new Uint8Array(w*h);let n=0;
 for(let L=0;L<2;L++)for(let j=-1;j<=H;j++){const y=Math.min(H-1,Math.max(0,j)),v=Math.min(1,Math.max(0,(j+.5)/H)),la=(.5-v)*Math.PI,cz=Math.cos(la),sz=Math.sin(la);
  for(let i=0;i<=W;i++){const p=y*W+i%W,k=(j+1)*w+i,b=L&&from[p]>=0,i0=b?F[from[p]]:F[p],r=1/i0,u=(i+.5)/W,a=(u-.5)*2*Math.PI;let U=u,T=v;
   if(L){B[k]=i0;band[k]=b?1:0;if(b){U=(src[p]%W+.5)/W;T=((src[p]/W|0)+.5)/H;while(U-u>.5)U--;while(u-U>.5)U++}}else A[k]=i0;
   o[n++]=Math.sin(a)*cz*r;o[n++]=Math.cos(a)*cz*r;o[n++]=sz*r;o[n++]=U;o[n++]=T;o[n++]=b?1:0}}
 const M=w*h,E=new Uint32Array(W*(h-1)*6),Z=new Uint32Array(W*(h-1)*6);let e=0,z=0;const R=new Uint32Array(W*(h-1)*6);let r=0;
 // two fills that meet halfway come from different sides: give each such piece one side's colour
 const more=[],jump=(a,b)=>Math.abs(o[a*6+3]-o[b*6+3])*W>5||Math.abs(o[a*6+4]-o[b*6+4])*H>5;
 const cut=(G,a,b,c)=>Math.max(G[a],G[b],G[c])-Math.min(G[a],G[b],G[c])>GAP;
 for(let y=0;y<h-1;y++)for(let x=0;x<W;x++){const i=y*w+x;for(const[a,b,c]of[[i,i+1,i+w],[i+1,i+w+1,i+w]]){
  if(cut(A,a,b,c)){Z[z++]=a;Z[z++]=b;Z[z++]=c}else{E[e++]=a;E[e++]=b;E[e++]=c}
  if((band[a]||band[b]||band[c])&&!cut(B,a,b,c)){
   if(jump(a+M,b+M)||jump(b+M,c+M)||jump(a+M,c+M)){for(const k of[a+M,b+M,c+M]){R[r++]=2*M+more.length/6;more.push(o[k*6],o[k*6+1],o[k*6+2],o[(a+M)*6+3],o[(a+M)*6+4],1)}}else{R[r++]=a+M;R[r++]=b+M;R[r++]=c+M}}}}
 const I=new Uint32Array(e+r+z);I.set(E.subarray(0,e));I.set(R.subarray(0,r),e);I.set(Z.subarray(0,z),e+r);
 const O=new Float32Array(o.length+more.length);O.set(o);O.set(more,o.length);
 postMessage({id,o:O,I,solid:e+r,torn:z},[O.buffer,I.buffer])};
