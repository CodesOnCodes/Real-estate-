# Converts finished renders in scene/renders/ into the images and hotspot data used by tour/.
import re,json,os
from PIL import Image
W=os.path.dirname(os.path.abspath(__file__))+'/renders/'; out=os.path.join(W,'..','..','tour'); os.makedirs(out+'/building',exist_ok=True)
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
