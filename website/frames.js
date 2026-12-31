// Plays rendered frames as one continuous movement. The page knows how far every part of a frame was from the camera and where the camera
// stood, so between two frames it places both of them in space, looks at them from a point in between, and lets near things cover far ones.
{
const base=document.currentScript.src.replace(/[^/]*$/,''),jobs=new Map(),pool=[0,1].map(()=>{const w=new Worker(base+'load.js');w.onmessage=e=>{const j=jobs.get(e.data.id);jobs.delete(e.data.id);e.data.bad?j[1](Error(e.data.bad)):j[0](e.data)};return w});
let id=0;const lane=u=>{let h=0;for(const c of u)h=h*31+c.charCodeAt(0)|0;return pool[Math.abs(h)%pool.length]};   // a picture always goes to the same worker, which keeps its download
const ask=(url,o={})=>new Promise((ok,no)=>{const n=++id;jobs.set(n,[ok,no]);lane(url).postMessage({id:n,url:new URL(url,document.baseURI).href,...o})});
const VS=`#version 300 es
in vec2 a;out vec2 v;uniform vec4 c;void main(){v=c.xy+vec2(a.x*.5+.5,.5-a.y*.5)*c.zw;gl_Position=vec4(a,0.,1.);}`,FS=`#version 300 es
precision highp float;precision highp sampler2D;in vec2 v;out vec4 o;uniform sampler2D A,B,F;uniform float t;uniform vec4 g,cr;uniform vec2 s,ta,tb;uniform vec3 oa,ob;uniform mat3 ra,rb,rt;uniform vec3 l[8];
float far(vec2 q,vec2 c){return texture(F,(c+clamp(q,g.zw,1.-g.zw))*g.xy).r;}   // one over the distance
vec2 see(vec2 q,float w,vec3 e,mat3 m){vec3 d=(e*w+m*normalize(vec3((q*2.-1.)*s*vec2(1.,-1.),-1.)))*rt;return vec2(d.x,-d.y)/max(-d.z,1e-4)/s*.5+.5;}   // where that spot is seen from the point in between
vec4 find(vec2 u,vec2 c,vec3 e,mat3 m){   // which spot of a frame is seen at u: its place, how near it is, and how well it fits
 vec4 k=vec4(u,0.,9.);for(int i=0;i<3;i++){vec2 q=u+vec2(i==1?-.035:i==2?.035:0.,0.);vec2 p=u+q-see(q,far(q,c),e,m);p+=u-see(p,far(p,c),e,m);p+=u-see(p,far(p,c),e,m);float w=far(p,c),z=length((u-see(p,w,e,m))*vec2(1.78,1.));
  if(z<.0016?(k.w>=.0016||w>k.z*1.05):z<k.w)k=vec4(p,w,z);}return k;}
vec2 pic(vec2 q){return vec2((q.x-cr.x)/cr.y,q.y);}float on(vec2 p){return step(0.,min(p.x,p.y))*step(max(p.x,p.y),1.);}
void main(){vec2 u=clamp(v,0.,1.);if(t<=0.){o=vec4(texture(A,u).rgb,1.);return;}vec2 q=vec2(cr.x+u.x*cr.y,u.y);
 vec4 a=find(q,ta,oa,ra),b=find(q,tb,ob,rb);vec2 x=pic(a.xy),y=pic(b.xy);float i=on(x)*(1.-smoothstep(.001,.004,a.w)),j=on(y)*(1.-smoothstep(.001,.004,b.w)),n=(a.z+1e-6)/(b.z+1e-6);
 i*=(1.-t)*smoothstep(.75,.9,n)+1e-4;j*=t*smoothstep(.75,.9,1./n)+1e-4;if(i+j<1e-4){i=a.z<b.z?1.:0.;j=1.-i;}
 float h=clamp(u.y*8.-.5,0.,7.);vec3 e=mix(l[int(h)],l[min(7,int(h)+1)],fract(h));   // when the light changes, both frames are brought to the light in between
 o=vec4((texture(A,x).rgb*mix(vec3(1.),e,t)*i+texture(B,y).rgb*mix(1./e,vec3(1.),t)*j)/(i+j),1.);}`;
const unit=a=>{const l=Math.hypot(...a);return a.map(x=>x/l)},basis=f=>{const[x,y,z]=f=unit(f),r=unit([y,-x,0]);return[...r,r[1]*z,-r[0]*z,r[0]*y-r[1]*x,-x,-y,-z]};   // right, up, back
// o: count, url(i), space:{src,cols,rows,w,h,lens,cam}, crop:[left,width] part of the wide frame that these pictures show, loop, place(w,h,iw,ih) -> [x,y,w,h] of the picture on the canvas, wake()
window.Frames=(cv,o)=>{
 const n=o.count,gl=cv.getContext('webgl2',{alpha:false,antialias:false,powerPreference:'high-performance'});if(!gl)return null;
 const sh=(t,s)=>{const x=gl.createShader(t);gl.shaderSource(x,s);gl.compileShader(x);return x},p=gl.createProgram();gl.attachShader(p,sh(gl.VERTEX_SHADER,VS));gl.attachShader(p,sh(gl.FRAGMENT_SHADER,FS));gl.bindAttribLocation(p,0,'a');gl.linkProgram(p);gl.useProgram(p);
 gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);gl.enableVertexAttribArray(0);gl.vertexAttribPointer(0,2,gl.FLOAT,false,0,0);
 const U={};for(const k of['A','B','F','t','g','c','cr','s','ta','tb','oa','ob','ra','rb','rt','l'])U[k]=gl.getUniformLocation(p,k);gl.uniform1i(U.A,0);gl.uniform1i(U.B,1);gl.uniform1i(U.F,2);
 const have=new Uint8Array(n),tex=new Map(),busy=new Set(),due=[],MAX=o.small?9:15;let flow=null,dir=1,want=0,iw=16,ih=9,go=false,lost=false,done=0,q=0,off=0,ease=1,lap=0,slow=0,fast=0;
 const wrap=i=>o.loop?((i%n)+n)%n:Math.min(n-1,Math.max(0,i)),gap=(a,b)=>{const d=Math.abs(a-b);return o.loop?Math.min(d,n-d):d};
 const texture=()=>{const t=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,t);for(const[k,v]of[[gl.TEXTURE_MIN_FILTER,gl.LINEAR],[gl.TEXTURE_MAG_FILTER,gl.LINEAR],[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE]])gl.texParameteri(gl.TEXTURE_2D,k,v);return t};
 const seek=()=>{   // decode the frames just ahead of the movement, never more than three at a time
  for(let d=0;d<MAX-3&&busy.size<3;d++){const i=wrap(want+(d<2?d:d%3===2?-dir*Math.ceil(d/3):dir*Math.ceil(d*2/3)));if(!have[i]||tex.has(i)||busy.has(i))continue;busy.add(i);
   ask(o.url(i),{keep:true,decode:true}).then(r=>{due.push([i,r]);o.wake()}).catch(()=>{}).finally(()=>busy.delete(i))}};
 const upload=()=>{const j=due.shift();if(!j)return false;const[i,r]=j;if(tex.has(i)){r.m.close();return due.length>0}
  gl.activeTexture(gl.TEXTURE3);let t;if(tex.size>=MAX){let far=-1;for(const k of tex.keys())if(far<0||gap(k,want)>gap(far,want))far=k;t=tex.get(far);tex.delete(far);gl.bindTexture(gl.TEXTURE_2D,t)}else t=texture();
  gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,r.m);iw=r.w;ih=r.h;r.m.close();tex.set(i,t);return due.length>0};
 const near=()=>{let b=-1;for(const k of tex.keys())if(b<0||gap(k,q)<gap(b,q))b=k;return b};
 cv.addEventListener('webglcontextlost',e=>{e.preventDefault();lost=true});
 return{canvas:cv,
  load(){if(go)return;go=true;const l=[],s=o.start??0;l.push(s);for(const st of[8,4,2,1])for(let i=0;i<n;i+=st){const k=wrap(s+i);if(!l.includes(k))l.push(k)}
   const one=async()=>{while(l.length){const i=l.shift();try{await ask(o.url(i),{keep:true});have[i]=1;done++;seek();o.wake();o.progress?.(done/n)}catch{}}};one().then(()=>o.full?.());for(let i=0;i<(o.small?4:6);i++)one();
   if(o.space)ask(o.space.src,{numbers:true}).then(r=>{gl.activeTexture(gl.TEXTURE2);flow=texture();gl.pixelStorei(gl.UNPACK_ALIGNMENT,1);gl.texImage2D(gl.TEXTURE_2D,0,gl.R16F,r.w,r.h,0,gl.RED,gl.FLOAT,r.n);o.wake()}).catch(()=>{})},
  // pos: frame number, may lie between two frames. rest: true when nothing is pushing it, so it glides onto the nearest sharp frame. Returns true while still moving.
  draw(pos,rest){
   if(lost)return false;let more=false;
   const step=pos-(this.last??pos);if(Math.abs(step)>1e-4)dir=Math.sign(step);this.last=pos;
   const to=rest?Math.round(pos)-pos:0;off+=(to-off)*.14;if(Math.abs(to-off)<.004)off=to;else more=true;q=pos+off;   // ease onto a real frame at rest, and back off it when movement resumes
   want=wrap(dir>0?Math.floor(q):Math.ceil(q));seek();more=upload()||more;
   const now=performance.now(),d=now-lap;lap=now;   // on a slow device, draw fewer pixels while moving; resting frames are always full size
   if(this.at%1&&d<400){if(d>24){fast=0;if(++slow>2&&ease>.36){ease*=.75;slow=0}}else{slow=Math.max(0,slow-.25);if(++fast>150&&ease<1){ease=Math.min(1,ease/.75);fast=-600}}}
   const moving=q-Math.floor(q)>.002&&!!flow,D=Math.min(o.small?2:1.5,devicePixelRatio||1)*(moving?ease:1),w=Math.round(cv.clientWidth*D),h=Math.round(cv.clientHeight*D);if(!w)return more;if(cv.width!==w||cv.height!==h){cv.width=w;cv.height=h}
   const a=wrap(Math.floor(q)),b=wrap(Math.floor(q)+1);let t=q-Math.floor(q),A=a,B=b;
   if(t<.002)t=0;if(!tex.has(a)||(t>0&&(!tex.has(b)||!flow))){const k=near();if(k<0)return true;A=B=k;t=0;if(have[a]&&have[b])more=true}
   const[x,y,W,H]=o.place(w,h,iw,ih);this.at=t?q:A;
   gl.viewport(0,0,w,h);gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,tex.get(A));gl.activeTexture(gl.TEXTURE1);gl.bindTexture(gl.TEXTURE_2D,tex.get(B));if(flow){gl.activeTexture(gl.TEXTURE2);gl.bindTexture(gl.TEXTURE_2D,flow)}
   gl.uniform1f(U.t,t);gl.uniform4f(U.c,-x/W,-y/H,w/W,h/H);
   if(t){const f=o.space,P=f.cam[A],Q=f.cam[B],e=[0,1,2].map(i=>P[i]+(Q[i]-P[i])*t),k=18/f.lens;gl.uniform4f(U.g,1/f.cols,1/f.rows,.5/f.w,.5/f.h);gl.uniform4f(U.cr,...(o.crop||[0,1]),0,0);gl.uniform2f(U.s,k,k*9/16);gl.uniform3fv(U.l,Array.from({length:24},(_,i)=>f.tone?f.tone[B][i]/f.tone[A][i]:1));
    gl.uniform2f(U.ta,A%f.cols,Math.floor(A/f.cols));gl.uniform2f(U.tb,B%f.cols,Math.floor(B/f.cols));gl.uniform3f(U.oa,P[0]-e[0],P[1]-e[1],P[2]-e[2]);gl.uniform3f(U.ob,Q[0]-e[0],Q[1]-e[1],Q[2]-e[2]);
    gl.uniformMatrix3fv(U.ra,false,basis(P.slice(3)));gl.uniformMatrix3fv(U.rb,false,basis(Q.slice(3)));gl.uniformMatrix3fv(U.rt,false,basis([3,4,5].map(i=>P[i]+(Q[i]-P[i])*t)))}
   gl.drawArrays(gl.TRIANGLES,0,3);return more}}};
window.Frames.ask=ask;
}
