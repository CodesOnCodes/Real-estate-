# Renders the two moving shots on the website: the flight to the tower, and the evening shot where the lights come on.
# Usage: film.py -- <flight|evening> <first> <last+1> <step> <width> <height> <samples> <file prefix>
import sys,os
ARGS=sys.argv[sys.argv.index('--')+1:]
sys.argv=['tower.py','--','0','0','1',*ARGS[4:]]   # builds the scene, renders nothing
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'tower.py')).read())
mode=ARGS[0]; f0,f1,st=map(int,ARGS[1:4]); pre=ARGS[7]
COUNT={'flight':96,'evening':28}[mode]
# camera position, look-at point; the tower is at 0,0 and +y is the sea
KEYS={'flight':[((-165,440,9),(0,0,60)),((-70,335,18),(0,0,63)),((70,235,40),(0,0,70)),((190,70,74),(0,0,78)),((150,-125,112),(0,20,88)),((-45,-185,146),(0,30,100)),((-165,-40,158),(0,10,112)),((-95,95,146),(0,0,122)),((-22,72,137),(0,0,131)),((-4,43,134.4),(0,0,131.6))],
 'evening':[((-215,250,20),(0,0,64)),((-150,262,30),(0,0,66)),((-75,262,44),(0,0,68))]}[mode]
def spline(P,u):
    n=len(P)-1; u=max(0,min(1,u))*n; i=min(n-1,int(u)); t=u-i; g=lambda k:V(P[k]) if 0<=k<=n else (2*V(P[0])-V(P[1]) if k<0 else 2*V(P[n])-V(P[n-1]))
    a,b,c,d=(g(i+k) for k in(-1,0,1,2)); return .5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3)
# even speed along the path, easing down at the end of the flight
N_=600; pts=[spline([k[0] for k in KEYS],i/N_) for i in range(N_+1)]
run=[0]
for i in range(N_): run.append(run[-1]+(pts[i+1]-pts[i]).length/(40+min(260,math.hypot(*pts[i][:2]))))
def even(s):
    s*=run[-1]; i=next((i for i in range(N_) if run[i+1]>=s),N_-1); return (i+(s-run[i])/max(1e-9,run[i+1]-run[i]))/N_
sky=S.world.node_tree; back=sky.nodes['Background']; env=next(n for n in sky.nodes if n.type=='TEX_ENVIRONMENT'); tint=sky.nodes.new('ShaderNodeVectorMath'); tint.operation='MULTIPLY'; sky.links.new(env.outputs[0],tint.inputs[0]); sky.links.new(tint.outputs[0],back.inputs[0])
SUN=D.objects['sun'].data; lamps=[(m.node_tree.nodes['Emission'].inputs[1],s) for m,s in zip(warm,(9,6,12,5))]
for x0,x1 in((-20000,-3590),(3590,20000)): box(x0,-20000,-3,x1,2100,-1.78,SEA,0)   # carry the sea round the headland to the horizon
HAZE=[n for m in(SAND,GRASS,FAR,SEA,ASPH) for n in m.node_tree.nodes if n.type=='EMISSION']
def dusk(n):   # 0 is golden hour, 1 is night
    k=n*n*(3-2*n); mix=lambda a,b:a+(b-a)*k
    SUN.energy=2.1*max(0,1-n*1.7)**1.5; back.inputs[1].default_value=math.exp(mix(math.log(.62),math.log(.045))); tint.inputs[1].default_value=(mix(1,.42),mix(1,.62),mix(1,1.25)); S.view_settings.exposure=mix(.35,.95)
    for q in HAZE: q.inputs[1].default_value=.42*math.exp(mix(0,math.log(.045/.62)))*mix(1,.75); q.inputs[0].default_value=(mix(.62,.26),mix(.66,.41),mix(.70,.80),1)
    for q,s in lamps: q.default_value=s*mix(1,.62)
o=S.camera; C.clip_start=.2
for f in range(f0,f1,st):
    s=f/(COUNT-1); u=even(s); o.location=spline([k[0] for k in KEYS],u); at=spline([k[1] for k in KEYS],u); o.rotation_euler=(at-o.location).to_track_quat('-Z','Y').to_euler()
    C.lens=30 if mode=='flight' else 32
    dusk(s if mode=='evening' else 0); S.render.filepath=f'{B}renders/{pre}{f:03d}.png'; bpy.ops.render.render(write_still=True)
