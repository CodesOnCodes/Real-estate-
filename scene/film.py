# Renders the two moving shots on the website: the flight to the tower, and the evening shot where the lights come on.
# Usage: film.py -- <flight|evening> <first> <last+1> <step> <width> <height> <samples> <file prefix>
import sys,os
ARGS=sys.argv[sys.argv.index('--')+1:]
sys.argv=['tower.py','--','0','0','1',*ARGS[4:]]   # builds the scene, renders nothing
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'tower.py')).read())
mode=ARGS[0]; f0,f1,st=map(int,ARGS[1:4]); pre=ARGS[7]
COUNT={'flight':72,'evening':16}[mode]
# camera position, look-at point; the tower is at 0,0 and +y is the sea
KEYS={'flight':[((-215,450,13),(0,0,54)),((-85,350,20),(0,0,56)),((85,262,42),(0,0,62)),((200,85,76),(0,0,66)),((158,-130,114),(0,20,76)),((-45,-195,148),(0,45,88)),((-170,-45,160),(0,25,104)),((-98,98,147),(0,0,121)),((-22,72,137),(0,0,131)),((-4,43,134.4),(0,0,131.6))],
 'evening':[((-95,322,42),(0,10,48)),((-40,330,51),(0,8,49)),((25,328,60),(0,5,50))]}[mode]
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
HAZE=[n for m in D.materials if m.node_tree for n in m.node_tree.nodes if n.label=='haze']; GV=GLASSV.node_tree.nodes['Principled BSDF'].inputs; GV['Emission Color'].default_value=(1,.58,.27,1); BULBS=[m.node_tree.nodes['Emission'].inputs[1] for m in(LAMP,FIRE)]
def dusk(n):   # 0 is golden hour, 1 is night
    k=n*n*(3-2*n); mix=lambda a,b:a+(b-a)*k
    SUN.energy=3.4*max(0,1-n*1.7)**1.5; back.inputs[1].default_value=math.exp(mix(math.log(.62),math.log(.085))); tint.inputs[1].default_value=(mix(1,.42),mix(1,.62),mix(1,1.25)); S.view_settings.exposure=mix(.42,.95)
    for q in HAZE: q.inputs[1].default_value=.42*math.exp(mix(0,math.log(.07/.62)))*mix(1,.75); q.inputs[0].default_value=(mix(.70,.26),mix(.74,.41),mix(.80,.80),1)
    POOLGLOW.default_value=mix(.08,.5); GV['Emission Strength'].default_value=mix(0,2.2)
    for l,w in NIGHT: l.data.energy=w*smooth(n,.35,.8); l.hide_render=n<=.35
    for b,(d0,d1) in zip(BULBS,((14,40),(30,45))): b.default_value=mix(d0,d1)
    for q,s in lamps: q.default_value=s*mix(1,.62)
o=S.camera; C.clip_start=.2
C.lens=28; S.cycles.use_light_tree=mode=='evening'
def aim(f): u=even(f/(COUNT-1)); o.location=spline([k[0] for k in KEYS],u); at=spline([k[1] for k in KEYS],u); o.rotation_euler=(at-o.location).to_track_quat('-Z','Y').to_euler(); bpy.context.view_layer.update()
for f in (range(f0,f1,st) if st else []):
    aim(f); dusk(f/(COUNT-1) if mode=='evening' else 0); S.render.filepath=f'{B}renders/{pre}{f:03d}.png'; bpy.ops.render.render(write_still=True)
