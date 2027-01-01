// Background worker: downloads and decodes pictures so scrolling never waits for them.
const kept=new Map();
const get=async(url,keep)=>{let b=kept.get(url);if(!b){const r=await fetch(url);if(!r.ok)throw Error(r.status);b=await r.blob();if(keep)kept.set(url,b)}return b};
onmessage=async({data:{id,url,keep,decode,strips,numbers}})=>{
 try{
  const b=await get(url,keep);if(!decode&&!numbers)return postMessage({id});
  if(numbers){   // distances, kept as 16-bit steps of a doubling scale; handed back as one over the distance
   const m=await createImageBitmap(b,{colorSpaceConversion:'none',premultiplyAlpha:'none'}),w=m.width,h=m.height,x=new OffscreenCanvas(w,h).getContext('2d');x.drawImage(m,0,0);const p=x.getImageData(0,0,w,h).data,n=new Float32Array(w*h);for(let i=0;i<n.length;i++)n[i]=2**(-(p[i*4]*256+p[i*4+1])/65535*20);return postMessage({id,n,w,h},[n.buffer])}
  const m=await createImageBitmap(b);if(!strips)return postMessage({id,m,w:m.width,h:m.height},[m]);
  const w=m.width,h=m.height,s=[];for(let i=0;i<strips;i++)s.push(await createImageBitmap(m,0,h/strips*i,w,h/strips));m.close();postMessage({id,s,w,h},s)
 }catch(e){postMessage({id,bad:String(e)})}};
