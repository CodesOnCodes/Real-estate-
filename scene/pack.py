# Converts finished renders in scene/renders/ into the images and hotspot data used by website/.
import re,json,os,sys,glob
import numpy as np
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageFilter
W=os.path.dirname(os.path.abspath(__file__))+'/renders/'; site=os.path.join(W,'..','..','website'); out=site+'/tour'; os.makedirs(out+'/building',exist_ok=True)
os.makedirs(out+'/shoreline',exist_ok=True)
hot={pre+m[0]:[float(m[1]),float(m[2])] for log,pre in(('doll.log',''),('s_doll.log','shoreline-')) for m in re.findall(r'HOT (\w+) (\S+) (\S+)',open(W+log).read())}
box={}
for l in [l for f in sorted(glob.glob(W+'tower*.log')) for l in open(f)]:
    if l.startswith('BOX'): tag,f,*v=l.split(); box.setdefault(tag,[None]*60)[int(f)]=[float(x) for x in v]
I=lambda f:Image.open(W+f).convert('RGB')
def web(im,path,q): im.save(site+'/'+path+'.webp',quality=q,method=5)
def dusk(im,t):   # evening haze: lifts the darkest greens to deep blue as night falls
    x=np.asarray(im,'float32')/255; s=(1-x.max(2,keepdims=True))**5*t
    return Image.fromarray((np.clip(x*(1+1.3*s)+s*np.array([.03,.062,.115],'float32'),0,1)*255+.5).astype('uint8'))
do=[]; ONLY=sys.argv[1:]   # name parts to redo, for example: pack.py tower film
def part(name): return not ONLY or name in ONLY
def space(name,path):   # how far everything is in every frame, all in one small picture, and where the camera stood; see website/frames.js
    z=np.load(W+f'flow_{name}.npz'); d=z['d']; n,h,w=d.shape; e=np.pad(d,((0,0),(1,1),(1,1)),'edge'); d=np.min([e[:,i:i+h,j:j+w] for i in range(3) for j in range(3)],0);   # near things reach one step over their edge
    cols=8; rows=-(-n//cols); v=np.round(np.clip(np.log2(np.maximum(d,1))/20,0,1)*2047).astype(int)*32; im=np.zeros((rows*h,cols*w,3),'uint8')
    for k in range(n): y,x=k//cols*h,k%cols*w; im[y:y+h,x:x+w,0]=v[k]>>8; im[y:y+h,x:x+w,1]=v[k]&255
    Image.fromarray(im).save(site+'/'+path+'.webp',lossless=True,method=6); return dict(cols=cols,rows=rows,w=w,h=h,lens=float(z['lens']),cam=[[round(float(x),4) for x in c] for c in z['cam']])
if part('tower'):
    for k in range(60): do.append((lambda k:web(I(f't_{k:02d}.png'),f'tour/building/{k:02d}',74),k))
if part('rooms'):
    for pre,d,rooms in(('','',('living','kitchen','bedroom','bathroom','terrace')),('s_','shoreline/',('living','kitchen','bedroom','bathroom','balcony'))):
        do.append((lambda a:web(I(a[0]+'doll.png'),f'tour/{a[1]}plan',84),(pre,d)))
        for r in rooms:   # full size, a phone size, and a light one that shows first
            def room(a):
                im=I(a[0]); web(im,a[1],82); web(im.resize((4096,2048),Image.LANCZOS),a[1]+'_m',80); web(im.resize((2048,1024),Image.LANCZOS),a[1]+'_s',72)
            do.append((room,(f'{pre}{r}.png',f'tour/{d}{r}')))
s=open(out+'/index.html').read()
s=re.sub(r'/\*PLAN\*/.*?;\n',lambda m:'/*PLAN*/'+json.dumps(hot)+';\n',s); s=re.sub(r'/\*BOX\*/.*?;\n',lambda m:'/*BOX*/'+json.dumps(box)+';\n',s)
if part('tower'): s=re.sub(r'/\*SPACE\*/.*?/\*\*/',lambda m:'/*SPACE*/'+json.dumps({'tower':space('tower','tour/building/space')})+'/**/',s)
open(out+'/index.html','w').write(s)

# The website's own pictures: film frames (wide, and a tall crop for phones), room depth, facade and materials
for d in('/film/phone','/rooms','/images'): os.makedirs(site+d,exist_ok=True)
data={}
if part('film'):
    for pre,name,n in(('f_','flight',72),('e_','evening',16)):
        for k in range(n):
            def frame(a):
                im=I(a[0]); im=dusk(im,int(a[0][2:5])/15) if a[0][0]=='e' else im; w,h=im.size; web(im,'film/'+a[1],72); c=int(h*.62); web(im.crop(((w-c)//2,0,(w-c)//2+c,h)),'film/phone/'+a[1],72)
            do.append((frame,(f'{pre}{k:03d}.png',f'{name}_{k:03d}')))
        w,h=I(pre+'000.png').size; c=int(h*.62); data[name]=dict(space(name,f'film/{name}_space'),phone=[(w-c)//2/w,c/w])
        if name=='evening': data[name]['tone']=[[max(1,round(float(x),1)) for x in np.asarray(dusk(I(f'e_{k:03d}.png'),k/15).resize((1,8),Image.BOX),'float32').ravel()] for k in range(n)]   # how bright each eighth of the height is as night falls
for pre,to,rooms in(('','',('living','kitchen','bedroom','bathroom','terrace')),('s_','shoreline-',('living','kitchen','bedroom','bathroom','balcony'))):
    for r in rooms: Image.open(W+f'{pre}{r}_depth.png').save(site+f'/rooms/{to}{r}.png',optimize=True)
fa=Image.open(W+'facade.png').convert('RGBA'); g=I('f_067.png'); w,h=g.size; g=g.crop((int(w*.72),int(h*.2),int(w*.72)+int(h*.311),h)).resize(fa.size,Image.LANCZOS).filter(ImageFilter.GaussianBlur(26))   # the tower in focus, the hillside soft behind it
g.paste(fa,(0,0),fa); web(g,'images/facade',78)
for m in('walnut','marble','herringbone','oak','terrazzo','tile'): web(I(f'm_{m}.png'),f'images/{m}',80)
I('f_030.png').resize((1200,675)).crop((0,22,1200,652)).save(site+'/images/share.jpg',quality=86)
top=re.search(r'FACADE (\S+) (\S+)',open(W+'facade.log').read()); s=open(site+'/site.js').read()
if data: s=re.sub(r'/\*SPACE\*/.*?/\*\*/',lambda m:'/*SPACE*/'+json.dumps(data)+'/**/',s)
open(site+'/site.js','w').write(re.sub(r'/\*FACADE\*/.*?/\*\*/',f'/*FACADE*/[{top[1]},{top[2]}]/**/',s))

with ThreadPoolExecutor(3) as ex: list(ex.map(lambda j:j[0](j[1]),do))
