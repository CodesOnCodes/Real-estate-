// Background worker: turns a room's depth picture into a 3D surface.
// Where one thing stands in front of another, the surface is cut, and the part hidden behind it is filled in from its surroundings.
const GAP=.03,DEEP=60,FAR=1500;
const read=async(url,w,h)=>{const m=await createImageBitmap(await(await fetch(url)).blob(),{colorSpaceConversion:'none',premultiplyAlpha:'none'}),c=new OffscreenCanvas(w,h).getContext('2d',{willReadFrequently:true});c.imageSmoothingQuality='high';c.drawImage(m,0,0,w,h);m.close();return c.getImageData(0,0,w,h).data};
onmessage=async({data:{id,px,col,depth,pic,DW,DH,W,H}})=>{
 try{if(depth)[px,col]=await Promise.all([read(depth,DW,DH),read(pic,W,H)])}catch(e){return postMessage({id,bad:String(e)})}
 const N=W*H,V=new Float32Array(N);   // 1/distance: nearer is larger
 for(let y=0;y<H;y++)for(let x=0;x<W;x++){const k=(((y+.5)/H*DH|0)*DW+((x+.5)/W*DW|0))*4;V[y*W+x]=Math.max(1/FAR,(px[k]*256+px[k+1])/65535/.35)}
 const go=[[1,0],[-1,0],[0,1],[0,-1]],at=(x,y)=>y*W+(x+W)%W;
 // grow every front edge by two steps so it carries its own soft outline; only one against sky and sea, where a wider rim would show
 let F=V;for(let g=0;g<2;g++){const V=F;F=V.slice();for(let y=1;y<H-1;y++)for(let x=0;x<W;x++){const p=y*W+x;let m=V[p];for(const[a,b]of go){const q=V[at(x+a,y+b)];if(q-V[p]>GAP&&q>m&&(!g||V[p]>.05))m=q}F[p]=m}}
 // spread what lies behind each edge inwards, repeating the strip beside the edge so nothing out of place appears
 const from=new Int32Array(N).fill(-1),when=new Int8Array(N).fill(-1);const own=new Uint8Array(N);let edge=[];
 // surfaces that sit directly behind something keep their own colour there, so nothing further away shows through
 let rim=[];for(let y=1;y<H-1;y++)for(let x=0;x<W;x++){const p=y*W+x;for(const[a,b]of go)if(F[at(x+a,y+b)]-F[p]>GAP){own[p]=1;rim.push(p);break}}
 for(let n=0;n<4;n++){const next=[];for(const p of rim){const x=p%W,y=p/W|0;if(y<2||y>H-3)continue;for(const[a,b]of go){const q=at(x+a,y+b);if(!own[q]&&Math.abs(F[q]-F[p])<GAP){own[q]=1;next.push(q)}}}rim=next}

 for(let y=1;y<H-1;y++)for(let x=0;x<W;x++){const p=y*W+x;for(const[a,b]of go){const q=at(x+a,y+b);if(F[q]-F[p]>GAP&&!own[q]){if(from[q]<0)edge.push(q);if(from[q]<0||F[p]>F[from[q]])from[q]=p}}}
 for(let n=0;n<DEEP&&edge.length;n++){const next=[];for(const p of edge){const x=p%W,y=p/W|0,s=from[p];for(const[a,b]of go){if(y+b<1||y+b>H-2)continue;const q=at(x+a,y+b);if(own[q]||F[q]-F[s]<=GAP)continue;if(from[q]<0){from[q]=s;when[q]=n;next.push(q)}else if(when[q]===n&&F[s]>F[from[q]])from[q]=s}}edge=next}
 // colour the hidden parts by blending in from every side, so no seam or repeat shows
 const C=new Float32Array(N*3),hid=[];for(let p=0;p<N;p++){const s=from[p]<0?p:from[p];for(let c=0;c<3;c++)C[p*3+c]=col[s*4+c];if(from[p]>=0)hid.push(p)}
 const B1=p=>from[p]>=0?F[from[p]]:F[p],near=new Int32Array(hid.length*4).fill(-1);
 hid.forEach((p,i)=>{const x=p%W,y=p/W|0;go.forEach(([a,b],k)=>{if(y+b<0||y+b>=H)return;const q=at(x+a,y+b);if(Math.abs(B1(q)-B1(p))<GAP)near[i*4+k]=q})});
 for(let n=0;n<160;n++)for(let j=0;j<hid.length;j++){const i=n&1?hid.length-1-j:j,p=hid[i]*3;let r=0,g=0,b=0,m=0;for(let k=0;k<4;k++){const q=near[i*4+k]*3;if(q>=0){r+=C[q];g+=C[q+1];b+=C[q+2];m++}}
  if(m){C[p]+=(r/m-C[p])*1.6;C[p+1]+=(g/m-C[p+1])*1.6;C[p+2]+=(b/m-C[p+2])*1.6}}
 const fill=new Uint8ClampedArray(N*4);for(let p=0;p<N;p++){fill[p*4]=C[p*3];fill[p*4+1]=C[p*3+1];fill[p*4+2]=C[p*3+2];fill[p*4+3]=255}
 const w=W+1,h=H+2,o=new Float32Array(w*h*12),B=new Float32Array(w*h),A=new Float32Array(w*h),band=new Uint8Array(w*h);let n=0;
 for(let L=0;L<2;L++)for(let j=-1;j<=H;j++){const y=Math.min(H-1,Math.max(0,j)),v=Math.min(1,Math.max(0,(j+.5)/H)),la=(.5-v)*Math.PI,cz=Math.cos(la),sz=Math.sin(la);
  for(let i=0;i<=W;i++){const p=y*W+i%W,k=(j+1)*w+i,b=L&&from[p]>=0,i0=b?F[from[p]]:F[p],r=1/i0,u=(i+.5)/W,a=(u-.5)*2*Math.PI;
   if(L){B[k]=i0;band[k]=b?1:0}else A[k]=i0;
   o[n++]=Math.sin(a)*cz*r;o[n++]=Math.cos(a)*cz*r;o[n++]=sz*r;o[n++]=u;o[n++]=v;o[n++]=b?1:0}}
 const M=w*h,to=new Int32Array(M).fill(-1);let used=M;const E=new Uint32Array(W*(h-1)*6),Z=new Uint32Array(W*(h-1)*6);let e=0,z=0;const R=new Uint32Array(W*(h-1)*6);let r=0;
 const cut=(G,a,b,c)=>Math.max(G[a],G[b],G[c])-Math.min(G[a],G[b],G[c])>GAP;
 for(let y=0;y<h-1;y++)for(let x=0;x<W;x++){const i=y*w+x;for(const[a,b,c]of[[i,i+1,i+w],[i+1,i+w+1,i+w]]){
  if(cut(A,a,b,c)){Z[z++]=a;Z[z++]=b;Z[z++]=c}else{E[e++]=a;E[e++]=b;E[e++]=c}
  if((band[a]||band[b]||band[c])&&!cut(B,a,b,c)){for(const v of[a,b,c]){if(to[v]<0){o.copyWithin(used*6,(v+M)*6,(v+M)*6+6);to[v]=used++}R[r++]=to[v]}}}}
 const I=new Uint32Array(e+r+z);I.set(E.subarray(0,e));I.set(R.subarray(0,r),e);I.set(Z.subarray(0,z),e+r);
 const O=o.slice(0,used*6);postMessage({id,o:O,I,fill,solid:e+r,torn:z},[O.buffer,I.buffer,fill.buffer])};
