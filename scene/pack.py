# Converts finished renders in scene/renders/ into the images and hotspot data used by tour/.
import re,json,os
from PIL import Image
W=os.path.dirname(os.path.abspath(__file__))+'/renders/'; out=os.path.join(W,'..','..','tour'); os.makedirs(out+'/building',exist_ok=True)
hot={m[0]:[float(m[1]),float(m[2])] for m in re.findall(r'HOT (\w+) (\S+) (\S+)',open(W+'doll.log').read())}
box={int(l.split()[1]):[float(x) for x in l.split()[2:]] for l in open(W+'tower.log') if l.startswith('BOX')}
I=lambda f:Image.open(W+f).convert('RGB')
for k in range(36): I(f't_{k:02d}.png').save(out+f'/building/{k:02d}.jpg',quality=88,optimize=True)
I('doll.png').save(out+'/plan.jpg',quality=90)
for r in('living','kitchen','bedroom','bathroom','terrace'): I(r+'.png').save(out+f'/{r}.jpg',quality=90,optimize=True)
s=open(out+'/index.html').read()
s=re.sub(r'/\*PLAN\*/.*?;\n',lambda m:'/*PLAN*/'+json.dumps(hot)+';\n',s); s=re.sub(r'/\*BOX\*/.*?;\n',lambda m:'/*BOX*/'+json.dumps([box[k] for k in range(36)])+';\n',s)
open(out+'/index.html','w').write(s)
