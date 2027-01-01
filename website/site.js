{
const $=i=>document.getElementById(i),all=(q,e=document)=>[...e.querySelectorAll(q)],cl=(v,a=0,b=1)=>Math.min(b,Math.max(a,v)),mix=(a,b,t)=>a+(b-a)*t;
const ease=(v,a=0,b=1)=>{const t=cl((v-a)/(b-a));return t*t*(3-2*t)},TAU=2*Math.PI,still=matchMedia('(prefers-reduced-motion:reduce)').matches;
const small=Math.min(screen.width,screen.height)<700||innerWidth<700,pad=(n,k)=>String(n).padStart(k,'0');

/* ---------- what the camera does. Metres and radians, matching the 3D scene; +y faces the sea ---------- */
const HOMES={
 penthouse:{film:4.6,rooms:[
  {name:'Terrace',src:'terrace',p:[-.6,5,1.6],from:[.2,1.1],to:[.1,-.5],yaw:[2.75,3.2]},
  {name:'Living room',src:'living',p:[.1,-1.35,1.55],from:[0,.6],to:[.2,.35],yaw:[1.9,.5]},
  {name:'Kitchen',src:'kitchen',p:[-2.6,-2,1.55],from:[.4,.2],to:[-.3,-.15],yaw:[1.35,2.05]},
  {name:'Bedroom',src:'bedroom',p:[6.3,1.7,1.55],from:[-.4,-.2],to:[.3,.3],yaw:[2.2,2.8]},
  {name:'Bathroom',src:'bathroom',p:[7.5,-3.65,1.55],from:[-.35,0],to:[.35,0],yaw:[2.35,1.6]}]},
 shoreline:{film:0,rooms:[
  {name:'Balcony',src:'shoreline/balcony',p:[.9,4.35,1.6],from:[.5,.1],to:[-.4,0],yaw:[.35,-1.2]},
  {name:'Living room',src:'shoreline/living',p:[.55,1.75,1.55],from:[-.1,.5],to:[.15,-.35],yaw:[-.35,-1.35]},
  {name:'Kitchen',src:'shoreline/kitchen',p:[.75,-2.15,1.55],from:[.1,.1],to:[-.2,-.1],yaw:[-1.35,-2.2]},
  {name:'Bedroom',src:'shoreline/bedroom',p:[5,2.2,1.55],from:[-.2,.3],to:[.2,-.2],yaw:[3.6,3.0]},
  {name:'Bathroom',src:'shoreline/bathroom',p:[5.15,-2.95,1.55],from:[-.35,.2],to:[.3,-.1],yaw:[.95,1.9]}]}};
const BEAT=1.35,WALK=.66;   // screens of scrolling per room, and where in it the walk to the next room starts

/* ---------- rooms: every pixel of a 360 render is placed at its measured distance, so the camera can move ---------- */
const DW=960,DH=480,W=small?720:DW,H=W/2,REACH=small?.2:.34,cv=document.createElement('canvas'),gl=cv.getContext('webgl2',{antialias:true,alpha:false,powerPreference:'high-performance'});
cv.tabIndex=0;cv.setAttribute('role','img');
let U;
if(gl){
 const sh=(t,s)=>{const o=gl.createShader(t);gl.shaderSource(o,s);gl.compileShader(o);return o},g=gl.createProgram();
 gl.attachShader(g,sh(gl.VERTEX_SHADER,`#version 300 es
 in vec3 a;in vec3 b;out vec3 t;uniform vec3 e;uniform vec4 r;uniform vec2 s;
 void main(){vec3 d=a-e;float f=d.x*r.y+d.y*r.x,x=d.x*r.x-d.y*r.y,q=f*r.z+d.z*r.w,z=d.z*r.z-f*r.w;t=b;gl_Position=vec4(x/s.x,z/s.y,q-.1,q);}`));
 gl.attachShader(g,sh(gl.FRAGMENT_SHADER,`#version 300 es
 precision highp float;in vec3 t;out vec4 o;uniform sampler2D m,n;uniform float k;void main(){vec3 c=texture(m,t.xy).rgb;if(t.z>0.)c=mix(c,texture(n,t.xy).rgb,min(1.,t.z*1.5));o=vec4(c,k);}`));
 gl.bindAttribLocation(g,0,'a');gl.bindAttribLocation(g,1,'b');gl.linkProgram(g);gl.useProgram(g);U={};for(const k of['e','r','s','k'])U[k]=gl.getUniformLocation(g,k);
 gl.uniform1i(gl.getUniformLocation(g,'n'),1);gl.enable(gl.DEPTH_TEST);gl.depthFunc(gl.LEQUAL);
}
const V='?v=2',SPACE=/*SPACE*/{"flight": {"cols": 8, "rows": 9, "w": 256, "h": 144, "lens": 28.0, "cam": [[-215.0, 450.0, 13.0, 0.4296, -0.8993, 0.0819], [-193.394, 432.868, 14.01, 0.4064, -0.9097, 0.0847], [-172.091, 415.348, 14.816, 0.3813, -0.9203, 0.088], [-150.772, 397.849, 15.634, 0.3529, -0.9312, 0.0916], [-129.121, 380.777, 16.675, 0.3197, -0.9427, 0.0951], [-106.887, 364.503, 18.121, 0.28, -0.955, 0.0979], [-83.927, 349.333, 20.104, 0.2324, -0.9675, 0.0995], [-59.728, 336.324, 22.517, 0.174, -0.9797, 0.0997], [-34.592, 325.266, 25.187, 0.1052, -0.9896, 0.0986], [-9.165, 314.947, 28.091, 0.029, -0.995, 0.0961], [16.111, 304.337, 31.232, -0.0526, -0.9943, 0.0922], [40.791, 292.482, 34.622, -0.1376, -0.9867, 0.0869], [64.256, 278.456, 38.263, -0.2241, -0.9713, 0.0802], [85.598, 261.443, 42.118, -0.3103, -0.9479, 0.0722], [105.097, 242.327, 46.069, -0.3969, -0.9157, 0.0625], [123.536, 222.364, 50.064, -0.4842, -0.8735, 0.0509], [140.448, 202.051, 54.037, -0.5686, -0.8217, 0.038], [155.775, 181.402, 58.007, -0.6487, -0.7607, 0.0239], [169.443, 160.335, 62.003, -0.7232, -0.6906, 0.009], [181.274, 138.772, 66.049, -0.791, -0.6118, -0.0067], [190.962, 116.663, 70.16, -0.8509, -0.5249, -0.0228], [198.048, 94.044, 74.337, -0.9019, -0.4302, -0.0394], [202.132, 71.142, 78.481, -0.9429, -0.3283, -0.0559], [204.008, 48.349, 82.361, -0.9729, -0.22, -0.0716], [204.242, 25.843, 86.054, -0.9905, -0.1068, -0.0865], [203.09, 3.662, 89.634, -0.9949, 0.0093, -0.1006], [200.654, -18.21, 93.163, -0.9855, 0.1259, -0.1137], [196.925, -39.786, 96.692, -0.9625, 0.2404, -0.1258], [191.793, -61.048, 100.271, -0.9265, 0.3504, -0.1368], [185.038, -81.898, 103.952, -0.8787, 0.4541, -0.147], [176.294, -102.09, 107.789, -0.8204, 0.55, -0.1566], [165.016, -121.065, 111.831, -0.7526, 0.6371, -0.1664], [150.539, -137.696, 116.035, -0.6766, 0.7148, -0.1772], [133.378, -151.451, 119.985, -0.5938, 0.7823, -0.1879], [114.801, -162.917, 123.662, -0.5066, 0.8392, -0.1976], [95.42, -172.548, 127.128, -0.4167, 0.8854, -0.2062], [75.497, -180.626, 130.439, -0.3254, 0.9212, -0.2134], [55.142, -187.291, 133.636, -0.234, 0.9472, -0.2193], [34.385, -192.559, 136.757, -0.1435, 0.9639, -0.2242], [13.23, -196.309, 139.831, -0.0542, 0.9721, -0.2282], [-8.306, -198.221, 142.881, 0.0335, 0.9722, -0.2317], [-30.061, -197.613, 145.916, 0.1198, 0.9645, -0.2354], [-51.395, -193.027, 148.879, 0.2048, 0.9488, -0.2404], [-70.926, -183.431, 151.359, 0.2879, 0.925, -0.248], [-88.34, -170.833, 153.351, 0.3689, 0.8933, -0.2567], [-103.917, -156.565, 154.978, 0.4482, 0.8536, -0.2655], [-117.941, -141.259, 156.328, 0.526, 0.8052, -0.2739], [-130.613, -125.211, 157.451, 0.6018, 0.7475, -0.2813], [-142.036, -108.542, 158.38, 0.6747, 0.6799, -0.2873], [-152.204, -91.264, 159.124, 0.7433, 0.6022, -0.2914], [-160.944, -73.315, 159.672, 0.8061, 0.5141, -0.2933], [-167.736, -54.596, 159.977, 0.8609, 0.4161, -0.2926], [-170.927, -35.076, 159.857, 0.9054, 0.31, -0.29], [-168.827, -15.7, 159.086, 0.9366, 0.1998, -0.2879], [-163.462, 2.513, 157.933, 0.9546, 0.0863, -0.2851], [-156.236, 19.459, 156.575, 0.9594, -0.0311, -0.2804], [-147.867, 35.26, 155.1, 0.95, -0.1517, -0.2729], [-138.712, 50.067, 153.546, 0.9254, -0.2738, -0.2619], [-128.934, 63.999, 151.929, 0.885, -0.3946, -0.2471], [-118.554, 77.121, 150.248, 0.8289, -0.5107, -0.2283], [-107.463, 89.359, 148.483, 0.7585, -0.6184, -0.2054], [-95.095, 100.014, 146.555, 0.6765, -0.7146, -0.1781], [-79.791, 103.615, 144.369, 0.5968, -0.7877, -0.1528], [-65.197, 99.951, 142.441, 0.5345, -0.8343, -0.1353], [-52.725, 93.468, 140.861, 0.4821, -0.8675, -0.1222], [-41.913, 86.243, 139.516, 0.431, -0.8956, -0.1105], [-32.247, 79.124, 138.315, 0.3742, -0.9221, -0.0981], [-23.193, 72.725, 137.159, 0.3028, -0.9495, -0.0822], [-14.928, 66.639, 136.04, 0.2182, -0.9738, -0.0634], [-9.758, 58.684, 135.297, 0.1638, -0.9849, -0.0569], [-7.143, 50.33, 134.877, 0.1403, -0.9881, -0.063], [-4.0, 43.0, 134.4, 0.0924, -0.9936, -0.0647]], "phone": [0.325625, 0.34875]}, "evening": {"cols": 8, "rows": 2, "w": 256, "h": 144, "lens": 28.0, "cam": [[-95.0, 322.0, 42.0, 0.2912, -0.9565, 0.0184], [-87.071, 323.257, 43.312, 0.2676, -0.9634, 0.0149], [-79.168, 324.651, 44.64, 0.2436, -0.9698, 0.0112], [-71.271, 326.075, 45.972, 0.2194, -0.9756, 0.0076], [-63.358, 327.418, 47.294, 0.1951, -0.9808, 0.004], [-55.413, 328.58, 48.595, 0.1706, -0.9853, 0.0004], [-47.428, 329.472, 49.863, 0.1461, -0.9893, -0.0031], [-39.407, 330.029, 51.089, 0.1215, -0.9926, -0.0064], [-31.361, 330.238, 52.268, 0.0968, -0.9953, -0.0097], [-23.308, 330.182, 53.411, 0.072, -0.9973, -0.0128], [-15.254, 329.941, 54.527, 0.0472, -0.9988, -0.0159], [-7.203, 329.579, 55.625, 0.0223, -0.9996, -0.0189], [0.847, 329.153, 56.714, -0.0026, -0.9998, -0.0219], [8.897, 328.714, 57.802, -0.0275, -0.9993, -0.0249], [16.947, 328.312, 58.894, -0.0524, -0.9982, -0.0279], [25.0, 328.0, 60.0, -0.0771, -0.9965, -0.0308]], "phone": [0.325625, 0.34875], "tone": [[183.0, 197.0, 211.0, 177.0, 188.0, 195.0, 98.0, 110.0, 88.0, 75.0, 86.0, 58.0, 77.0, 85.0, 49.0, 101.0, 103.0, 79.0, 112.0, 160.0, 165.0, 113.0, 163.0, 178.0], [182.0, 196.0, 211.0, 174.0, 185.0, 191.0, 93.0, 105.0, 83.0, 72.0, 84.0, 58.0, 74.0, 83.0, 48.0, 97.0, 100.0, 77.0, 109.0, 157.0, 163.0, 110.0, 160.0, 176.0], [178.0, 194.0, 210.0, 167.0, 179.0, 185.0, 86.0, 99.0, 78.0, 69.0, 80.0, 56.0, 71.0, 79.0, 47.0, 92.0, 95.0, 74.0, 104.0, 153.0, 160.0, 103.0, 155.0, 173.0], [173.0, 189.0, 208.0, 158.0, 170.0, 178.0, 79.0, 91.0, 73.0, 64.0, 75.0, 53.0, 66.0, 74.0, 45.0, 86.0, 89.0, 70.0, 95.0, 146.0, 156.0, 93.0, 148.0, 169.0], [165.0, 184.0, 205.0, 148.0, 161.0, 170.0, 71.0, 83.0, 68.0, 58.0, 69.0, 51.0, 60.0, 69.0, 43.0, 78.0, 82.0, 66.0, 84.0, 138.0, 151.0, 81.0, 139.0, 163.0], [156.0, 176.0, 201.0, 135.0, 150.0, 161.0, 62.0, 75.0, 62.0, 52.0, 63.0, 48.0, 54.0, 63.0, 41.0, 70.0, 75.0, 62.0, 71.0, 127.0, 144.0, 66.0, 128.0, 157.0], [144.0, 168.0, 197.0, 121.0, 137.0, 151.0, 53.0, 66.0, 57.0, 45.0, 57.0, 46.0, 47.0, 57.0, 40.0, 62.0, 67.0, 58.0, 57.0, 115.0, 136.0, 50.0, 115.0, 148.0], [131.0, 158.0, 192.0, 106.0, 125.0, 141.0, 44.0, 58.0, 54.0, 38.0, 51.0, 44.0, 39.0, 51.0, 39.0, 54.0, 61.0, 56.0, 42.0, 102.0, 128.0, 36.0, 102.0, 139.0], [116.0, 146.0, 186.0, 92.0, 113.0, 133.0, 36.0, 51.0, 50.0, 31.0, 45.0, 43.0, 31.0, 44.0, 38.0, 47.0, 56.0, 54.0, 31.0, 89.0, 119.0, 29.0, 90.0, 129.0], [100.0, 135.0, 181.0, 78.0, 102.0, 126.0, 29.0, 45.0, 48.0, 25.0, 41.0, 42.0, 25.0, 40.0, 37.0, 43.0, 52.0, 53.0, 26.0, 79.0, 112.0, 24.0, 81.0, 121.0], [85.0, 124.0, 175.0, 66.0, 92.0, 119.0, 24.0, 41.0, 46.0, 21.0, 37.0, 41.0, 22.0, 37.0, 37.0, 43.0, 51.0, 52.0, 23.0, 73.0, 107.0, 19.0, 74.0, 115.0], [71.0, 114.0, 169.0, 56.0, 84.0, 113.0, 21.0, 38.0, 46.0, 19.0, 35.0, 40.0, 20.0, 35.0, 37.0, 42.0, 51.0, 52.0, 20.0, 69.0, 104.0, 15.0, 69.0, 109.0], [60.0, 106.0, 163.0, 47.0, 76.0, 107.0, 19.0, 36.0, 46.0, 18.0, 33.0, 40.0, 19.0, 33.0, 37.0, 42.0, 50.0, 53.0, 18.0, 65.0, 101.0, 13.0, 65.0, 106.0], [51.0, 100.0, 159.0, 41.0, 71.0, 103.0, 18.0, 35.0, 46.0, 17.0, 32.0, 41.0, 18.0, 32.0, 38.0, 42.0, 50.0, 53.0, 17.0, 63.0, 100.0, 12.0, 62.0, 103.0], [46.0, 96.0, 156.0, 38.0, 68.0, 101.0, 17.0, 35.0, 47.0, 17.0, 32.0, 42.0, 18.0, 33.0, 40.0, 42.0, 51.0, 54.0, 17.0, 62.0, 99.0, 12.0, 61.0, 102.0], [45.0, 95.0, 156.0, 37.0, 67.0, 100.0, 17.0, 35.0, 48.0, 17.0, 33.0, 43.0, 18.0, 33.0, 41.0, 43.0, 52.0, 56.0, 17.0, 62.0, 100.0, 11.0, 60.0, 103.0]]}}/**/;   // raise V whenever pictures change, because browsers keep them for a year
const img=src=>new Promise((ok,no)=>{const i=new Image();i.onload=()=>ok(i);i.onerror=no;i.src=src});
const worker=gl&&new Worker('mesh.js'),jobs={};let job=0;if(worker)worker.onmessage=e=>{jobs[e.data.id][e.data.bad?1:0](e.data);delete jobs[e.data.id]};
function mesh(m,pic){   // depth picture to a surface in metres around the camera, worked out in mesh.js
 const c=document.createElement('canvas');c.width=DW;c.height=DH;const x=c.getContext('2d',{willReadFrequently:true});x.drawImage(m,0,0);const px=x.getImageData(0,0,DW,DH).data,id=++job;c.width=W;c.height=H;x.imageSmoothingQuality='high';x.drawImage(pic,0,0,W,H);const col=x.getImageData(0,0,W,H).data;
 return new Promise((ok,no)=>{jobs[id]=[ok,no];worker.postMessage({id,px,col,DW,DH,W,H},[px.buffer,col.buffer])})}
const live=[],chores=[],later=f=>new Promise((ok,no)=>{chores.push(()=>{try{ok(f())}catch(e){no(e)}});wake()});   // work for the graphics card, done one small piece per screen refresh
const url=p=>new URL(p,document.baseURI).href;
async function picture(src,strips,mine){   // decoded in the background, then handed to the graphics card in strips
 const g=await Frames.ask(src,{decode:true,strips}),most=gl.getParameter(gl.MAX_TEXTURE_SIZE);if(g.w>most){g.s.forEach(m=>m.close());throw Error('too large')}
 let t;await later(()=>{t=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,t);gl.texStorage2D(gl.TEXTURE_2D,Math.floor(Math.log2(g.w))+1,gl.RGB8,g.w,g.h);
  for(const[k,v]of[[gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR],[gl.TEXTURE_WRAP_S,gl.REPEAT],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE]])gl.texParameteri(gl.TEXTURE_2D,k,v);const an=gl.getExtension('EXT_texture_filter_anisotropic');if(an)gl.texParameterf(gl.TEXTURE_2D,an.TEXTURE_MAX_ANISOTROPY_EXT,4)});
 for(let i=0;i<strips;i++)await later(()=>{if(mine()){gl.bindTexture(gl.TEXTURE_2D,t);gl.texSubImage2D(gl.TEXTURE_2D,0,0,g.h/strips*i,gl.RGB,gl.UNSIGNED_BYTE,g.s[i])}g.s[i].close()});
 await later(()=>{if(mine()){gl.bindTexture(gl.TEXTURE_2D,t);gl.generateMipmap(gl.TEXTURE_2D)}});if(!mine()){gl.deleteTexture(t);throw Error('left')}return t}
async function open(r){   // a light picture first, so the room appears at once, then the full one
 if(r.job)return r.job;const turn=r.turn=(r.turn||0)+1,mine=()=>r.turn===turn&&!!r.job;return r.job=(async()=>{await 0;
  const low=`tour/${r.src}_s.webp${V}`,dep=`rooms/${r.src.replace('/','-')}.png${V}`;
  const shape=window.OffscreenCanvas?new Promise((ok,no)=>{const id=++job;jobs[id]=[ok,no];worker.postMessage({id,depth:url(dep),pic:url(low),DW,DH,W,H})}):Promise.all([img(low),img(dep)]).then(([m,d])=>mesh(d,m));
  const[g,t]=await Promise.all([shape,picture(low,4,mine)]);await later(()=>{});if(!mine()){gl.deleteTexture(t);return}
  const u=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,u);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,W,H,0,gl.RGBA,gl.UNSIGNED_BYTE,new Uint8Array(g.fill.buffer));
  gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.REPEAT);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE);
  const a=gl.createVertexArray();gl.bindVertexArray(a);const b=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferData(gl.ARRAY_BUFFER,g.o,gl.STATIC_DRAW);
  gl.enableVertexAttribArray(0);gl.vertexAttribPointer(0,3,gl.FLOAT,false,24,0);gl.enableVertexAttribArray(1);gl.vertexAttribPointer(1,3,gl.FLOAT,false,24,12);const ib=gl.createBuffer();gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,ib);gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,g.I,gl.STATIC_DRAW);gl.bindVertexArray(null);
  Object.assign(r,{t,u,a,b,ib,solid:g.solid,torn:g.torn,ready:true});live.push(r);wake();
  try{const full=await picture(`tour/${r.src}${small?'_m':''}.webp${V}`,16,mine);gl.deleteTexture(r.t);r.t=full;wake()}catch{}   // the light picture stays if this fails
 })().catch(()=>{if(r.turn===turn){r.job=null;r.failed=(r.failed||0)+1}})}
function keep(h,want){   // hold only the rooms near the camera in memory
 for(const r of[...live])if(!want.includes(r)){gl.deleteTexture(r.t);gl.deleteTexture(r.u);gl.deleteBuffer(r.b);gl.deleteBuffer(r.ib);gl.deleteVertexArray(r.a);r.ready=false;r.job=null;live.splice(live.indexOf(r),1)}
 for(const r of want)if(!r.job&&(r.failed||0)<3)open(r);
 for(const r of h.rooms)if(r.job&&!r.ready&&!want.includes(r)){r.turn++;r.job=null}}
function paint(r,eye,yaw,pitch,k){
 const a=cv.clientWidth/cv.clientHeight||1;let h=a>1?.62:.78,e=eye.map((v,i)=>v-r.p[i]);// close moves are real; a longer walk is finished with a slight zoom, because surfaces hidden from the render position can't be shown
 const l=Math.hypot(e[0],e[1]),c=REACH*Math.tanh(l/REACH),ahead=l?(e[0]*Math.sin(yaw)+e[1]*Math.cos(yaw))/l:0;if(l){e[0]*=c/l;e[1]*=c/l}h/=cl(1+(l-c)*ahead*.2,.82,1.5);
 gl.bindVertexArray(r.a);gl.activeTexture(gl.TEXTURE1);gl.bindTexture(gl.TEXTURE_2D,r.u);gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,r.t);gl.uniform3f(U.e,...e);gl.uniform4f(U.r,Math.cos(yaw),Math.sin(yaw),Math.cos(pitch),Math.sin(pitch));gl.uniform2f(U.s,a>1?h*Math.min(a,2.1):h*a,a>2.1?h*2.1/a:h);gl.uniform1f(U.k,k);
 gl.clear(gl.DEPTH_BUFFER_BIT);
 const all3=()=>{gl.drawElements(gl.TRIANGLES,r.solid,gl.UNSIGNED_INT,0);gl.depthRange(.999985,1);gl.drawElements(gl.TRIANGLES,r.torn,gl.UNSIGNED_INT,r.solid*4);gl.depthRange(0,1)};   // the torn pieces only fill gaps that are left
 if(k<1){gl.colorMask(false,false,false,false);all3();gl.colorMask(true,true,true,true);gl.enable(gl.BLEND);gl.blendFunc(gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA)}
 all3();gl.disable(gl.BLEND)}

/* ---------- films: rendered frames, chosen by how far the page has scrolled ---------- */
function film(box,name,count){
 const c=box.querySelector('.film'),src=i=>`film/${small?'phone/':''}${name}_${pad(i,3)}.webp${V}`,F=SPACE[name];
 const play=Frames(c,{count,url:src,small,wake,crop:small&&F?F.phone:null,space:F&&{...F,src:`film/${name}_space.webp${V}`},place:(w,h,iw,ih)=>{const z=Math.max(w/iw,h/ih);return[(w-iw*z)/2,(h-ih*z)/2,iw*z,ih*z]}});
 if(play)return{c,load:play.load,draw:(p,rest)=>play.draw(p*(count-1),rest)};
 const x=c.getContext('2d'),f=[],s={c,at:0,go:false};let shown=-1,q=[];
 for(const st of[count,16,8,4,2,1])for(let i=0;i<count;i+=st)if(!q.includes(i))q.push(i);if(!q.includes(count-1))q.splice(3,0,count-1);
 const one=async()=>{while(q.length){const i=q.shift();try{const m=await img(src(i));await m.decode?.().catch(()=>{});f[i]=m;shown=-1;wake()}catch{}}};
 s.load=()=>{if(s.go)return;s.go=true;for(let i=0;i<6;i++)one()};
 s.draw=p=>{s.at=p;const w=Math.round(c.clientWidth*Math.min(2,devicePixelRatio||1)),h=Math.round(c.clientHeight*Math.min(2,devicePixelRatio||1));if(!w)return;
  const n=Math.round(p*(count-1));let k=-1;for(let d=0;d<count&&k<0;d++)k=f[n-d]?n-d:f[n+d]?n+d:-1;if(k<0||(k===shown&&c.width===w&&c.height===h))return;shown=k;
  if(c.width!==w||c.height!==h){c.width=w;c.height=h}const m=f[k],z=Math.max(w/m.width,h/m.height);x.imageSmoothingQuality='high';x.drawImage(m,(w-m.width*z)/2,(h-m.height*z)/2,m.width*z,m.height*z)};
 return s}

/* ---------- stages ---------- */
const stages=all('.stage').map(el=>{
 const id=el.dataset.stage,h=HOMES[id],fly=h.film,n=h.rooms.length,len=fly+n*BEAT;el.style.height=(len+1)*100+'vh';
 const s={el,h,fly,n,len,glass:el.querySelector('.glass'),caps:all('.cap',el),nav:el.querySelector('.rooms'),cue:el.querySelector('.cue'),p:null,look:0,tip:0,film:fly?film(el,'flight',72):null};
 el.querySelector('.mark').style.top=fly?(fly+.12)*100+'vh':0;
 s.nav.append(...h.rooms.map((r,i)=>{const b=document.createElement('button');b.textContent=r.name;b.onclick=()=>scrollTo({top:el.offsetTop+(fly+(i+(i?.12:.1))*BEAT)*innerHeight,behavior:still?'auto':'smooth'});return b}));
 return s});
const near=(a,b)=>{let d=(b-a)%TAU;if(d>Math.PI)d-=TAU;if(d<-Math.PI)d+=TAU;return a+d};
function camera(h,q){   // q counts rooms; returns the eye in the home, the direction, and how far into the next room we are
 const i=Math.min(h.rooms.length-1,Math.floor(q)),r=h.rooms[i],nx=h.rooms[i+1],t=q-i,d=cl(t/(nx?WALK:1)),w=nx?ease(t,WALK,1):0;
 const a=r.p.map((v,k)=>v+(k<2?mix(r.from[k],r.to[k],d):0));let yaw=mix(r.yaw[0],r.yaw[1],ease(d));
 if(!nx||!w)return{i,eye:a,yaw,w:0};
 const b=nx.p.map((v,k)=>v+(k<2?nx.from[k]:0));return{i,eye:still?a:a.map((v,k)=>mix(v,b[k],w)),yaw:still?yaw:mix(yaw,near(yaw,nx.yaw[0]),w),w:ease(w,.34,.66)}}
let mx=0,my=0,px=0,py=0;addEventListener('pointermove',e=>{if(e.pointerType==='mouse'){mx=e.clientX/innerWidth-.5;my=e.clientY/innerHeight-.5;wake()}},{passive:true});
let hold=null;cv.addEventListener('pointerdown',e=>{hold=[e.clientX,e.clientY];cv.setPointerCapture(e.pointerId)});
cv.addEventListener('pointermove',e=>{if(!hold||!on)return;on.look-=(e.clientX-hold[0])*(small?.0045:.0026);if(e.pointerType==='mouse')on.tip=cl(on.tip+(e.clientY-hold[1])*.0018,-.6,.6);hold=[e.clientX,e.clientY];wake()});
for(const k of['pointerup','pointercancel'])cv.addEventListener(k,()=>hold=null);
cv.addEventListener('keydown',e=>{const k={ArrowLeft:-.15,ArrowRight:.15}[e.key];if(k&&on){e.preventDefault();on.look+=k;wake()}});
let on=null;
function fade(c,k,dy){c.style.opacity=k;c.style.transform=still?'':`translateY(${dy}px)`;c.style.visibility=k<.01?'hidden':''}
function stage(s,now){
 const r=s.el.getBoundingClientRect(),v=innerHeight,near_=r.top<v*1.6&&r.bottom>-v*.6;if(!near_){if(on===s)on=null;return false}
 const to=cl(-r.top/v,0,s.len);s.p=s.p===null||still||Math.abs(to-s.p)>3?to:s.p+(to-s.p)*.14;const moving=Math.abs(to-s.p)>.0006;if(!moving)s.p=to;else if(!hold){s.look*=.95;s.tip*=.95}
 const f=s.fly?cl(s.p/s.fly):1,into=s.fly?ease(s.p,s.fly-.32,s.fly+.02):1,q=cl((s.p-s.fly)/BEAT,0,s.n-.001);
 let busy=false;if(s.film){s.film.load();s.film.c.style.visibility=into>=1?'hidden':'';if(into<1)busy=s.film.draw(cl(s.p/(s.fly-.05)),!moving)}
 let cam=camera(s.h,q),drawn=false;
 if(gl&&s.p>s.fly-1.6&&r.top<v&&r.bottom>0){
  if(on!==s){on=s;s.glass.append(cv);cv.setAttribute('aria-label',`Inside ${s.nav.getAttribute('aria-label').split(' ')[0]}. Drag sideways or use the left and right arrow keys to look around.`)}
  const R=s.h.rooms,c=R[cam.i],x=R[cam.i+1];keep(s.h,[c,x,!small&&R[cam.i-1]].filter(Boolean));
  const d=Math.min(small?2:1.75,devicePixelRatio||1)*sharp,w=Math.round(cv.clientWidth*d),h=Math.round(cv.clientHeight*d);if(cv.width!==w||cv.height!==h){cv.width=w;cv.height=h}gl.viewport(0,0,w,h);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);
  const T=now/1000,sw=still?0:1,yaw=cam.yaw+s.look+px*.16,cy=Math.cos(yaw),sy=Math.sin(yaw),side=(Math.sin(T*.31)*.05+px*.22)*sw,fwd=(Math.sin(T*.23)*.06)*sw,eye=[cam.eye[0]+cy*side+sy*fwd,cam.eye[1]-sy*side+cy*fwd,cam.eye[2]-py*.12*sw],pitch=-.1+s.tip-py*.06;
  if(c.ready){paint(c,eye,yaw,pitch,1);drawn=true}if(x?.ready&&(cam.w>0||!c.ready)){paint(x,eye,yaw,pitch,c.ready?cam.w:1);drawn=true}
  s.glass.style.opacity=drawn?into:0;
 }else if(on!==s)s.glass.style.opacity=0;
 for(const c of s.caps){let k=0,dy=0;
  if(c.dataset.at)k=1-ease(s.p,.25,.75),dy=-s.p*60;
  else if(c.dataset.film){const[a,b]=c.dataset.film.split(',').map(Number),m=.035;k=ease(f,a,a+m)*(1-ease(f,b-m,b));dy=(1-ease(f,a,a+m*1.5))*36}
  else{const i=+c.dataset.room,t=q-i,first=!i&&s.fly?ease(s.p,s.fly-.02,s.fly+.12):!i?1:ease(t,.0,.1);k=(t>=0||!i?first:0)*(i<s.n-1?1-ease(t,WALK-.04,WALK+.1):1);dy=(1-first)*36}
  fade(c,k,dy)}
 s.nav.classList.toggle('on',into>.9);if(s.tab!==cam.i){s.tab=cam.i;const b=s.nav.children[cam.i];s.nav.scrollTo({left:b.offsetLeft-(s.nav.clientWidth-b.offsetWidth)/2,behavior:still?'auto':'smooth'})}[...s.nav.children].forEach((b,i)=>{b.setAttribute('aria-current',cam.i===i);b.style.setProperty('--p',cl((q-i)*1.02))});
 if(s.cue)s.cue.style.opacity=1-ease(s.p,.05,.4);
 return moving||busy||(on===s&&!still&&r.top<v&&r.bottom>0&&s.p>s.fly-1.6)}

/* ---------- the lift down, and evening ---------- */
const dive=$('descent'),face=dive.querySelector('img');let fl=null;
// how far down the picture floors 34 and 12 sit, set when the picture was rendered
const TOP=/*FACADE*/[0.093,0.907]/**/;
function lift(){const r=dive.getBoundingClientRect(),v=innerHeight;if(r.top>v||r.bottom<0)return false;const to=cl(-r.top/(r.height-v));fl=fl===null||still?to:fl+(to-fl)*.12;const p=ease(fl,.06,.9),h=face.offsetHeight;
 if(h){const y=mix(TOP[0],TOP[1],p)*h-v/2;face.style.transform=`translate(${(dive.clientWidth-face.offsetWidth)/2}px,${-cl(y,0,Math.max(0,h-v))}px)`}$('floor').textContent=Math.round(mix(34,12,p));return Math.abs(to-fl)>.0005}
const eve=$('evening'),night=film(eve,'evening',16);let ev=null;
function dusk(){const r=eve.getBoundingClientRect(),v=innerHeight;if(r.top>v*2.5||r.bottom<0)return false;night.load();const to=cl((-r.top+v*.35)/(r.height-v*.65));ev=ev===null||still?to:ev+(to-ev)*.12;const rest=Math.abs(to-ev)<=.0005;return night.draw(ev,rest)||!rest}

/* ---------- page furniture ---------- */
const MAT=[['walnut','Walnut','Penthouse kitchen and doors'],['marble','Marble','Penthouse bathroom'],['herringbone','Oak herringbone','Penthouse floors'],['oak','Pale oak','Shoreline joinery'],['terrazzo','Terrazzo','Shoreline worktops'],['tile','Glazed green tile','Shoreline shower']];
$('swatches').innerHTML=MAT.map(([f,n,w])=>`<div class="sw" style="background-image:url(images/${f}.webp${V})"><p><b>${n}</b>${w}</p></div>`).join('');
const PAIR=[{id:'penthouse',name:'Penthouse',img:'tour/plan.webp?v=2',g:'#8f8a84',d:[['Floor','34'],['Size','About 135 m²'],['Bedrooms','1']],t:'Walnut, marble and brass in bright daylight, with a wide terrace facing the sea. Best for long lunches and a lot of guests.'},
 {id:'shoreline',name:'Shoreline',img:'tour/shoreline/plan.webp?v=2',g:'#8a8580',d:[['Floor','12'],['Size','About 80 m²'],['Bedrooms','1']],t:'Pale oak, sage green and terrazzo at golden hour, with a corner balcony. Best for two people who like their evenings outside.'}];
$('pair').innerHTML=PAIR.map(h=>`<article class="home" id="home-${h.id}"><a class="model" style="--g:${h.g}" href="tour/index.html#${h.id}" aria-label="Open the ${h.name} floor plan"><img src="${h.img}" alt="${h.name} seen from above with the roof off" loading="lazy"></a><div><h3>${h.name}</h3><dl>${h.d.map(([a,b])=>`<div><dt>${a}</dt><dd>${b}</dd></div>`).join('')}</dl><p>${h.t}</p><a class="btn" href="tour/index.html#${h.id}">Choose a room</a></div></article>`).join('');
if(!still)for(const m of all('.model')){m.onpointermove=e=>{const b=m.getBoundingClientRect();m.style.setProperty('--ry',((e.clientX-b.left)/b.width-.5)*9+'deg');m.style.setProperty('--rx',(.5-(e.clientY-b.top)/b.height)*7+'deg')};m.onpointerleave=()=>{m.style.setProperty('--rx','0deg');m.style.setProperty('--ry','0deg')}}
const C=window.SITE||{};if(C.name){$('brand').textContent=C.name;document.querySelector('footer .big').textContent=C.name}
if(C.email){all('[data-contact]').forEach(e=>e.hidden=false);
 const link=(href,t)=>{const a=document.createElement('a');a.href=href;a.textContent=t;return a};$('direct').append(link('mailto:'+C.email,C.email));if(C.phone)$('direct').append(document.createElement('br'),link('tel:'+C.phone.replace(/[^+\d]/g,''),C.phone));
 $('ask').onsubmit=e=>{e.preventDefault();location.href=`mailto:${C.email}?subject=${encodeURIComponent('Viewing request: '+$('which').value)}&body=${encodeURIComponent($('note').value+'\n\n'+$('who').value)}`;$('sent').textContent=`If your email app didn't open, write to ${C.email}.`}}

/* ---------- one loop, asleep when nothing moves ---------- */
let run=false,last=0,before=0,slow=0,sharp=1;
function pace(now){const d=now-before;before=now;if(d>4&&d<120)slow+=(d-slow)*.05;if(slow>25&&sharp>.6&&!chores.length){sharp-=.1;slow=16}}   // on a slow device, draw rooms with fewer pixels and keep them moving
function wake(){if(!run){run=true;requestAnimationFrame(tick)}}
function tick(now){pace(now);chores.shift()?.();px+=(mx-px)*.06;py+=(my-py)*.06;let go=Math.abs(mx-px)+Math.abs(my-py)>.002;for(const s of stages)go=stage(s,now)||go;go=lift()||go;go=dusk()||go;
 const y=scrollY,d=y-last;if(Math.abs(d)>4){$('top').classList.toggle('away',d>0&&y>innerHeight*.6);last=y}
 $('top').classList.toggle('solid',['materials','homes','viewing'].some(i=>{const b=$(i).getBoundingClientRect();return b.height&&b.top<60&&b.bottom>60}));
 go=go||chores.length>0;run=go;if(go)requestAnimationFrame(tick)}
for(const k of['scroll','resize','load'])addEventListener(k,wake,{passive:true});document.addEventListener('visibilitychange',wake);wake();
}
