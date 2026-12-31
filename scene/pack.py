# Converts finished renders in scene/renders/ into the images and hotspot data used by website/.
import re,json,os
from PIL import Image
W=os.path.dirname(os.path.abspath(__file__))+'/renders/'; site=os.path.join(W,'..','..','website'); out=site+'/tour'; os.makedirs(out+'/building',exist_ok=True)
os.makedirs(out+'/shoreline',exist_ok=True)
hot={pre+m[0]:[float(m[1]),float(m[2])] for log,pre in(('doll.log',''),('s_doll.log','shoreline-')) for m in re.findall(r'HOT (\w+) (\S+) (\S+)',open(W+log).read())}
box={}
for l in open(W+'tower.log'):
    if l.startswith('BOX'): tag,f,*v=l.split(); box.setdefault(tag,[None]*36)[int(f)]=[float(x) for x in v]
I=lambda f:Image.open(W+f).convert('RGB')
for k in range(36): I(f't_{k:02d}.png').save(out+f'/building/{k:02d}.jpg',quality=88,optimize=True)
for pre,d,rooms in(('','/',('living','kitchen','bedroom','bathroom','terrace')),('s_','/shoreline/',('living','kitchen','bedroom','bathroom','balcony'))):
    I(pre+'doll.png').save(out+d+'plan.jpg',quality=90)
    for r in rooms: I(pre+r+'.png').save(out+d+r+'.jpg',quality=90,optimize=True)
s=open(out+'/index.html').read()
s=re.sub(r'/\*PLAN\*/.*?;\n',lambda m:'/*PLAN*/'+json.dumps(hot)+';\n',s); s=re.sub(r'/\*BOX\*/.*?;\n',lambda m:'/*BOX*/'+json.dumps(box)+';\n',s)
open(out+'/index.html','w').write(s)

# The website's own pictures: film frames (wide, and a tall crop for phones), room depth, facade and materials
for d in('/film/phone','/rooms','/images'): os.makedirs(site+d,exist_ok=True)
for pre,name,n in(('f_','flight',96),('e_','evening',28)):
    for k in range(n):
        im=I(f'{pre}{k:03d}.png'); w,h=im.size; im.save(site+f'/film/{name}_{k:03d}.jpg',quality=80,optimize=True,progressive=True)
        c=int(h*.62); im.crop(((w-c)//2,0,(w+c)//2,h)).save(site+f'/film/phone/{name}_{k:03d}.jpg',quality=78,optimize=True,progressive=True)
for pre,to,rooms in(('','',('living','kitchen','bedroom','bathroom','terrace')),('s_','shoreline-',('living','kitchen','bedroom','bathroom','balcony'))):
    for r in rooms: Image.open(W+f'{pre}{r}_depth.png').save(site+f'/rooms/{to}{r}.png',optimize=True)
I('facade.png').save(site+'/images/facade.jpg',quality=82,optimize=True)
for m in('walnut','marble','herringbone','oak','terrazzo','tile'): I(f'm_{m}.png').save(site+f'/images/{m}.jpg',quality=84,optimize=True)
I('e_012.png').resize((1200,675)).crop((0,22,1200,652)).save(site+'/images/share.jpg',quality=86)
top=re.search(r'FACADE (\S+) (\S+)',open(W+'facade.log').read()); s=open(site+'/site.js').read()
open(site+'/site.js','w').write(re.sub(r'/\*FACADE\*/.*?/\*\*/',f'/*FACADE*/[{top[1]},{top[2]}]/**/',s))
