import sys
import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lib.py')).read())
import json
a=sys.argv[sys.argv.index('--')+1:]; F0,F1,STEP,W,H,SPP=map(int,a[:6]); OUT=a[6]
NF=34; FH=3.7; BASE=9.0; P=3.4; HX,HY=19,12.5
def hazed(m,k=1/8500,col=(.62,.66,.70)):
    # aerial perspective: fade to the sky colour with distance
    t=m.node_tree; N=t.nodes.new; L=t.links.new; o=t.nodes['Material Output']; c=N('ShaderNodeCameraData'); q=N('ShaderNodeMath'); q.operation='MULTIPLY'; q.inputs[1].default_value=-k; x=N('ShaderNodeMath'); x.operation='EXPONENT'; y=N('ShaderNodeMath'); y.operation='SUBTRACT'; y.inputs[0].default_value=1
    e=N('ShaderNodeEmission'); e.label='haze'; e.inputs[0].default_value=(*col,1); e.inputs[1].default_value=.42; s=N('ShaderNodeMixShader'); L(c.outputs['View Distance'],q.inputs[0]); L(q.outputs[0],x.inputs[0]); L(x.outputs[0],y.inputs[1]); L(y.outputs[0],s.inputs[0]); L(t.nodes['Principled BSDF'].outputs[0],s.inputs[1]); L(e.outputs[0],s.inputs[2]); L(s.outputs[0],o.inputs[0]); return m
WHITE=mat('white',(.8,.785,.76),.45); GL=mat('gl',(.05,.07,.08),.02); SOFF=mat('soff',rough=.4,tex='oak_veneer_01',scale=2.5,mul=(.75,.6,.46)); CORE=mat('core',(.35,.3,.26),.7); FL=mat('fl',(.42,.32,.23),.4)
BRZ=mat('brz',(.32,.22,.13),.35,.9); STN=mat('stn',rough=.4,tex='rectangular_paving',scale=5,mul=(1.25,1.2,1.12),sat=.5); GLASS2=thin('g2',(.70,.79,.81),1.45); RAIL=thin('rail',(.93,.97,.97),1.45)
def outline(f,off=0,wave=1,n=220):
    # superellipse plate whose edge ripples smoothly from floor to floor
    pts=[]
    for i in range(n):
        t=2*math.pi*i/n; c,s=math.cos(t),math.sin(t); x=HX*math.copysign(abs(c)**(2/P),c); y=HY*math.copysign(abs(s)**(2/P),s)
        w=wave*(1.15*math.sin(3*t+f*.21)+.75*math.sin(5*t-f*.13+1)); l=math.hypot(x/HX**2,y/HY**2); nx,ny=x/HX**2/l,y/HY**2/l
        pts.append((x+nx*(off+w),y+ny*(off+w)))
    return pts
def slab(pts,z0,z1,m,m2=None,bev=0,smooth=False):
    n=len(pts); vs=[(x,y,z0) for x,y in pts]+[(x,y,z1) for x,y in pts]; fs=[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]+[tuple(range(n))[::-1],tuple(range(n,2*n))]
    e=D.meshes.new('s'); e.from_pydata(vs,[],fs); e.materials.append(m); e.materials.append(m2 or m); e.polygons[n].material_index=1
    for i in range(n): e.polygons[i].use_smooth=True
    o=link(D.objects.new('s',e))
    if bev: b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=2; b.limit_method='ANGLE'; b.angle_limit=.9
    return o
def skin(pts,z0,z1,m,step=1):
    q=pts[::step]; n=len(q); e=D.meshes.new('k'); e.from_pydata([(x,y,z0) for x,y in q]+[(x,y,z1) for x,y in q],[],[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]); e.materials.append(m); [setattr(p,'use_smooth',step==1) for p in e.polygons]; return link(D.objects.new('k',e))
wall=outline(0,-2.6,0,88); inner=outline(0,-3.1,0,88)
warm=[emit('w%d'%i,c,s) for i,(c,s) in enumerate((((1,.66,.36),9),((1,.74,.47),6),((1,.6,.3),12),((1,.82,.6),5)))]; DIM=mat('dimc',(.5,.47,.43),.8); CUR=mat('curt',(.75,.71,.64),.85); FURN=[mat('fu%d'%i,c,.7) for i,c in enumerate(((.5,.44,.36),(.16,.1,.07),(.6,.57,.5),(.3,.13,.06)))]
R=random.Random(11)
def ang(f): return math.radians(-1.15*(NF-1-min(f,NF-1)))
def twist(old,f):
    e=link(D.objects.new('fl',None))
    for o in[o for o in D.objects if o not in old and o is not e]: o.parent=e
    e.rotation_euler=(0,0,ang(f))
for f in range(NF+1):
    z=BASE+f*FH; top=f==NF; pent=f==NF-1
    mark=set(D.objects); o=outline(f,0,.75); slab(o,z-.34,z,WHITE,SOFF,.05)
    if top: twist(mark,f); break
    h=FH-.34
    slab(wall,z,z+.02,FL); skin(wall,z,z+h,GLASS2,1)
    r=[(x,y) for x,y in outline(f,-.12,.75)]; skin(r,z,z+1.08,RAIL); 
    c=D.curves.new('h','CURVE'); c.dimensions='3D'; c.bevel_depth=.035; s=c.splines.new('POLY'); s.points.add(len(r)-1); s.use_cyclic_u=True
    for p,(x,y) in zip(s.points,r): p.co=(x,y,z+1.1,1)
    c.materials.append(BRZ); link(D.objects.new('h',c))
    vs=[];fs=[]
    for i,(x,y) in enumerate(wall[::2]):   # slim bronze mullions
        t=math.atan2(y,x); k=len(vs); d=.05; vs+= [(x+dx,y+dy,zz) for zz in(z,z+h) for dx,dy in((-d,-d),(d,-d),(d,d),(-d,d))]; fs+=[(k,k+1,k+5,k+4),(k+1,k+2,k+6,k+5),(k+2,k+3,k+7,k+6),(k+3,k,k+4,k+7)]
    e=D.meshes.new('m'); e.from_pydata(vs,[],fs); e.materials.append(BRZ); link(D.objects.new('m',e))
    box(-7,-4.2,z,7,4.2,z+h,CORE,0)
    # rooms: partitions, lights, curtains and furniture seen through the glass
    for x in(-10.5,-3.6,3.6,10.5):
        box(x-.08,4.2,z,x+.08,9.4,z+h,WHITE,0); box(x-.08,-9.4,z,x+.08,-4.2,z+h,WHITE,0)
    for sx in(-1,1): box(min(sx*7,sx*16),-.08,z,max(sx*7,sx*16),.08,z+h,WHITE,0)
    for x0,x1 in((-15,-10.6),(-10.3,-3.8),(-3.4,3.4),(3.8,10.3),(10.6,15)):
        for sy in(-1,1):
            lit=pent or R.random()<.62; m=R.choice(warm) if lit else DIM; y0,y1=sorted((sy*4.6,sy*8.6))
            for q in range(2): xm=x0+(x1-x0)*(.3+.4*q); box(xm-.5,y0+1,z+h-.05,xm+.5,y1-.6,z+h-.02,m,0)
            if R.random()<.8: xm=R.uniform(x0+1.2,x1-1.2); box(xm-1.1,sy*6.6-.45,z+.05,xm+1.1,sy*6.6+.45,z+.45,R.choice(FURN),.08); box(xm-1.1,sy*6.2-.12,z+.4,xm+1.1,sy*6.2+.12,z+.85,R.choice(FURN),.08)
            if R.random()<.55:
                a0=R.uniform(x0,x1-1.6); wd=R.uniform(.8,2.4); n=int(wd*12); yy=sy*9.25
                e=D.meshes.new('c'); e.from_pydata([(min(a0+wd*i/n,x1),yy+.07*math.sin(i*1.3),zz) for i in range(n+1) for zz in(z+.02,z+h)],[],[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n)]); e.materials.append(CUR); link(D.objects.new('c',e))
    for sx in(-1,1):
        for sy in(-1,1):
            m=R.choice(warm) if pent or R.random()<.6 else DIM; xx=sorted((sx*8.5,sx*14.5)); yy=sorted((sy*1,sy*3.6)); box(xx[0]+1.5,yy[0],z+h-.05,xx[1]-1.5,yy[1],z+h-.02,m,0)
    twist(mark,f)
TOP=BASE+NF*FH
# roof garden, plant screen
slab(outline(NF,-3,.6),TOP,TOP+.03,STN); box(-8,-4.6,TOP,8,4.6,TOP+2.9,BRZ,.05)
for k in range(66): box(-8.2+k*.25,-4.75,TOP,-8.12+k*.25,-4.6,TOP+3.4,BRZ,0); box(-8.2+k*.25,4.6,TOP,-8.12+k*.25,4.75,TOP+3.4,BRZ,0)
skin(outline(NF,-.15,.9),TOP,TOP+1.1,RAIL)
mark=set(D.objects)
# columns at the base and tall lobby
for i,(x,y) in enumerate(outline(0,-1.6,0,18)): cyl(x,y,0,BASE-.3,.42,WHITE)
skin(outline(0,-4,0,60),0,BASE-.34,GLASS2); box(-6,-3.6,0,6,3.6,BASE,SOFF,0); slab(outline(0,-4.2,0,60),0,.03,STN)
for k in range(6): box(-11+k*4,-7.2,BASE-.5,-8.4+k*4,7.2,BASE-.45,warm[0],0)
twist(mark,0)
TOWER=list(D.objects)
exec(open(B+'resort.py').read())
# sky, sun
w=D.worlds.new('w'); S.world=w; w.use_nodes=True; t=w.node_tree; N=t.nodes.new; e=N('ShaderNodeTexEnvironment'); e.image=D.images.load(A+'h/kloppenheim_06_puresky.hdr'); mp=N('ShaderNodeMapping'); c=N('ShaderNodeTexCoord'); mp.inputs['Rotation'].default_value=(0,0,math.radians(-100)); t.links.new(c.outputs['Generated'],mp.inputs[0]); t.links.new(mp.outputs[0],e.inputs[0]); b=t.nodes['Background']; t.links.new(e.outputs[0],b.inputs[0]); b.inputs[1].default_value=.62
l=D.lights.new('sun','SUN'); l.energy=3.4; l.angle=.01; l.color=(1,.70,.45); o=link(D.objects.new('sun',l)); az=math.radians(-36+100); o.rotation_euler=V((-math.cos(az),-math.sin(az),-.42)).to_track_quat('-Z','Y').to_euler()
C=D.cameras.new('c'); o=link(D.objects.new('c',C)); S.camera=o; C.lens=25; C.clip_end=30000; C.clip_start=1
S.render.engine='CYCLES'; c=S.cycles; c.samples=SPP; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.adaptive_threshold=.06; c.adaptive_min_samples=5; c.max_bounces=4; c.diffuse_bounces=2; c.glossy_bounces=3; c.transparent_max_bounces=12; c.use_light_tree=False; c.denoising_prefilter='FAST'; c.denoising_quality='BALANCED'; c.sample_clamp_indirect=5; c.caustics_reflective=False; c.caustics_refractive=False
S.render.resolution_x,S.render.resolution_y=W,H; S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'; S.view_settings.exposure=.42; S.render.use_persistent_data=True
S.render.image_settings.file_format='PNG'
from bpy_extras.object_utils import world_to_camera_view as wc
FR=60   # views round the tower, 6 degrees apart
def aim(f): t=math.pi/2+2*math.pi*f/FR; r=285; o.location=(r*math.cos(t),r*math.sin(t),100); o.rotation_euler=(V((0,0,57))-o.location).to_track_quat('-Z','Y').to_euler(); bpy.context.view_layer.update()
for f in range(F0,F1,STEP):
    aim(f)
    for tag,fl in(('BOX',NF-1),('BOX12',11)):   # screen outline of each apartment that can be opened
        a=ang(fl); ps=[(x*math.cos(a)-y*math.sin(a),x*math.sin(a)+y*math.cos(a),z) for z in(BASE+fl*FH-.35,BASE+(fl+1)*FH) for x,y in outline(fl,0,.75)[::4]]; v=[wc(S,o,V(p)) for p in ps]; print(tag,f,*[round(k,4) for k in(min(p.x for p in v),1-max(p.y for p in v),max(p.x for p in v),1-min(p.y for p in v))],flush=True)
    if SPP: S.render.filepath=f'{B}renders/{OUT}{f:02d}.png'; bpy.ops.render.render(write_still=True)   # 0 samples: outlines only
