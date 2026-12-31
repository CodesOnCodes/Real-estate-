import sys
import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lib.py')).read())
import json
a=sys.argv[sys.argv.index('--')+1:]; F0,F1,STEP,W,H,SPP=map(int,a[:6]); OUT=a[6]
NF=34; FH=3.7; BASE=9.0; P=3.4; HX,HY=19,12.5
def hazed(m,k=1/8500,col=(.62,.66,.70)):
    # aerial perspective: fade to the sky colour with distance
    t=m.node_tree; N=t.nodes.new; L=t.links.new; o=t.nodes['Material Output']; c=N('ShaderNodeCameraData'); q=N('ShaderNodeMath'); q.operation='MULTIPLY'; q.inputs[1].default_value=-k; x=N('ShaderNodeMath'); x.operation='EXPONENT'; y=N('ShaderNodeMath'); y.operation='SUBTRACT'; y.inputs[0].default_value=1
    e=N('ShaderNodeEmission'); e.inputs[0].default_value=(*col,1); e.inputs[1].default_value=.42; s=N('ShaderNodeMixShader'); L(c.outputs['View Distance'],q.inputs[0]); L(q.outputs[0],x.inputs[0]); L(x.outputs[0],y.inputs[1]); L(y.outputs[0],s.inputs[0]); L(t.nodes['Principled BSDF'].outputs[0],s.inputs[1]); L(e.outputs[0],s.inputs[2]); L(s.outputs[0],o.inputs[0]); return m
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
# land: a headland with a beach on the +y side
def shore(x): return 62+9*math.sin(x*.011+.6)+5*math.sin(x*.031)+3*math.sin(x*.07+2)
def hgt(x,y):
    d=shore(x)-y; h=-2.6+min(d,26)*.085 if d<26 else -.39+min((d-26)*.05,.39)
    r=max(0,-y-330)/1000; hill=max(0,r)**1.15*210*(.62+.62*noise.noise(V((x*.0011,y*.0013,3)))+.2*noise.noise(V((x*.004,y*.004,5)))+.09*noise.noise(V((x*.011,y*.011,8))))+ (38*noise.noise(V((x*.006,y*.006,1)))*min(1,r*3)); side=max(0,abs(x)-420)/1000
    return h+max(0,hill)+ (0 if d<60 else side*36*(.5+noise.noise(V((x*.003,y*.003,7)))))
xs=sorted({round(math.copysign(abs(u)**2.2*3600,u),2) for u in[i/150 for i in range(-150,151)]}); ys=sorted({round(-math.copysign(abs(u)**2.2*3600,u)+20,2) for u in[i/150 for i in range(-26,151)]})
vs=[(x,y,hgt(x,y)) for x in xs for y in ys]; n=len(ys); e=D.meshes.new('land'); e.from_pydata(vs,[],[(i*n+j,(i+1)*n+j,(i+1)*n+j+1,i*n+j+1) for i in range(len(xs)-1) for j in range(n-1)]); [setattr(p,'use_smooth',True) for p in e.polygons]
SAND=hazed(mat('sand',rough=.55,tex='coast_sand_01',scale=21,mul=(1.55,1.42,1.2),bump=.3,sat=.8)); GRASS=hazed(mat('grass',rough=.6,tex='leafy_grass',scale=5,mul=(.34,.52,.19),bump=.6,sat=.95)); FAR=hazed(mat('far',rough=.6,tex='aerial_grass_rock',scale=60,mul=(.17,.30,.10),bump=1,sat=1))
for m in(SAND,GRASS,FAR): e.materials.append(m)
for p in e.polygons:
    x,y,_=p.center; d=shore(x)-y; p.material_index=0 if d<27 else (1 if y>-260 and abs(x)<330 else 2)
link(D.objects.new('land',e))
SEA=hazed(mat('sea',(.012,.075,.095),.09)); t=SEA.node_tree; N=t.nodes.new; c=N('ShaderNodeTexCoord'); p=t.nodes['Principled BSDF']; L=t.links.new; prev=None
for sc,dist,st in((.035,1.6,.5),(.22,.35,.5),(1.3,.05,.35)):
    q=N('ShaderNodeTexNoise'); q.inputs['Scale'].default_value=sc; q.inputs['Detail'].default_value=5; u=N('ShaderNodeBump'); u.inputs['Strength'].default_value=st; u.inputs['Distance'].default_value=dist; L(c.outputs['Object'],q.inputs[0]); L(q.outputs[0],u.inputs['Height'])
    if prev: L(prev.outputs[0],u.inputs['Normal'])
    prev=u
L(prev.outputs[0],p.inputs['Normal'])
# shallow water colour and surf near the beach, stored per vertex
sx=[x for x in xs]; sv=[];sc=[]; off=[-6,0,1.2,2.6,4,7,12,20,34,60,110,240,700,2500,9000]
for x in sx:
    for k in off: sv.append((x,shore(x)-9+k,-1.75)); 
m2=len(off); e=D.meshes.new('sea'); e.from_pydata(sv,[],[(i*m2+j,(i+1)*m2+j,(i+1)*m2+j+1,i*m2+j+1) for i in range(len(sx)-1) for j in range(m2-1)]); at=e.color_attributes.new('dep','FLOAT_COLOR','POINT')
for i,v in enumerate(sv):
    k=off[i%m2]; s=min(1,max(0,k)/75); at.data[i].color=(.16*(1-s)+.008*s,.36*(1-s)+.06*s,.34*(1-s)+.09*s,1)
e.materials.append(SEA); link(D.objects.new('sea',e)); vc=N('ShaderNodeVertexColor'); vc.layer_name='dep'; L(vc.outputs[0],p.inputs['Base Color'])
box(-20000,shore(0)+2000,-3,20000,20000,-1.76,SEA,0)
FOAM=mat('foam',(.85,.88,.88),.6); t=FOAM.node_tree; N=t.nodes.new; L=t.links.new; q=N('ShaderNodeTexNoise'); q.inputs['Scale'].default_value=.45; q.inputs['Detail'].default_value=9; c=N('ShaderNodeTexCoord'); L(c.outputs['Object'],q.inputs[0]); r=N('ShaderNodeMapRange'); r.inputs[1].default_value=.47; r.inputs[2].default_value=.62; L(q.outputs[0],r.inputs[0]); L(r.outputs[0],t.nodes['Principled BSDF'].inputs['Alpha'])
for k0,k1,ph in((-1.5,2.2,0),(6,8.5,2),(15,17,4)):
    v=[]; X=[-700+i*4 for i in range(351)]
    for x in X: w=1.6*math.sin(x*.05+ph)+2*noise.noise(V((x*.03,ph,0))); v+=[(x,shore(x)-9+k0+w,-1.73),(x,shore(x)-9+k1+w*1.2,-1.73)]
    e=D.meshes.new('foam'); e.from_pydata(v,[],[(2*i,2*i+2,2*i+3,2*i+1) for i in range(350)]); e.materials.append(FOAM); link(D.objects.new('foam',e))
# plaza, pool terrace, road
def blob(cx,cy,rx,ry,p,n=140,wob=0): return [(cx+rx*math.copysign(abs(math.cos(t))**(2/p),math.cos(t))*(1+wob*math.sin(3*t)),cy+ry*math.copysign(abs(math.sin(t))**(2/p),math.sin(t))*(1+wob*math.sin(2*t+1))) for t in[2*math.pi*i/n for i in range(n)]]
slab(blob(0,2,46,32,3),-.5,.06,STN)
POOL=mat('pool',(.05,.42,.5),.03); t=POOL.node_tree; q=t.nodes.new('ShaderNodeTexNoise'); q.inputs['Scale'].default_value=1.2; u=t.nodes.new('ShaderNodeBump'); u.inputs['Strength'].default_value=.25; u.inputs['Distance'].default_value=.08; c=t.nodes.new('ShaderNodeTexCoord'); t.links.new(c.outputs['Object'],q.inputs[0]); t.links.new(q.outputs[0],u.inputs['Height']); t.links.new(u.outputs[0],t.nodes['Principled BSDF'].inputs['Normal'])
for g,cx,cy,rx,ry in((1,-6,24.5,20,5.2),(2,27,20,6,5)): slab(blob(cx,cy,rx+.7,ry+.7,2.6,wob=.07),.0,.2,WHITE,bev=.04); slab(blob(cx,cy,rx,ry,2.6,wob=.07),.1,.215,POOL)
UMB=mat('umb',(.82,.78,.7),.8); TW=mat('tw',rough=.4,tex='oak_veneer_01',scale=2,mul=(.8,.65,.5))
def bed(x,y,rz):
    old=set(D.objects); box(-.35,-1,.25,.35,1,.34,TW,.01); cushion((0,.3,.42),(.66,1.3,.13),.05,UMB); cushion((0,-.66,.6),(.66,.75,.13),.05,UMB,rot=(-.7,0,0)); e=link(D.objects.new('b',None))
    for o in[o for o in D.objects if o not in old and o is not e]: o.parent=e
    e.location=(x,y,.05); e.rotation_euler=(0,0,rz)
for k in range(9):
    x=-25+k*4.7; bed(x-.8,32.2,0); bed(x+.8,32.2,0); cyl(x,31.6,.05,2.6,.035,TW,12); loft([(1.7,1.7,2.25,0),(1.1,1.1,2.5,0),(.05,.05,2.75,0)],UMB,(x,31.6,0),p=2,n=8,cap=False)
ASPH=hazed(mat('asph',rough=.45,tex='concrete_wall_008',scale=6,mul=(.28,.28,.29))); LINE=mat('line',(.75,.73,.68),.6)
def ribbon(fx,w,z,m,x0=-900,x1=900,st=6):
    X=list(range(x0,x1+1,st)); v=[]
    for x in X: v+=[(x,fx(x)-w/2,hgt(x,fx(x))+z),(x,fx(x)+w/2,hgt(x,fx(x))+z)]
    e=D.meshes.new('r'); e.from_pydata(v,[],[(2*i,2*i+2,2*i+3,2*i+1) for i in range(len(X)-1)]); e.materials.append(m); link(D.objects.new('r',e))
road=lambda x:-62-14*math.sin(x*.006); ribbon(road,13,.12,STN); ribbon(road,9,.16,ASPH); ribbon(road,.18,.18,LINE)
box(-4.5,-60,-.3,4.5,-28,.1,STN,0)
# trees: three scanned species, simplified and instanced
def master(i,ratio,sc):
    old=set(D.objects); bpy.ops.import_scene.gltf(filepath=A+f'm/{i}/model.gltf'); o=[o for o in D.objects if o not in old and o.type=='MESH'][0]; m=o.modifiers.new('d','DECIMATE'); m.ratio=ratio; me=D.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); h=o.dimensions.z
    me.transform(o.matrix_world); [D.objects.remove(q) for q in list(D.objects) if q not in old]; return me,sc
def cached(i,r,s):
    f=B+f'tree_{i}.blend'
    if not os.path.exists(f): me,_=master(i,r,s); me.name='tree_'+i; D.libraries.write(f,{me},fake_user=True); return me,s
    with D.libraries.load(f) as (a,t): t.meshes=[m for m in a.meshes if m.startswith('tree_')][:1]
    return t.meshes[0],s
MS=[cached('island_tree_01',.10,2.6),cached('island_tree_02',.14,3.0),cached('tree_small_02',.08,2.3)]
def tree(x,y,s,q,k=None):
    me,b=MS[q.randrange(3) if k is None else k]; o=link(D.objects.new('t',me)); o.location=(x,y,hgt(x,y)-.05 if math.hypot(x/46,(y-2)/32)>1 else .05); s*=b*q.uniform(.75,1.3); o.scale=(s,s,s*q.uniform(.9,1.15)); o.rotation_euler=(0,0,q.uniform(0,6.3))
q=random.Random(5)
for k in range(46):
    t=2*math.pi*k/46; x,y=50*math.cos(t)*q.uniform(.96,1.12),2+35*math.sin(t)*q.uniform(.96,1.1)
    if y<30 and not(abs(x)<9 and y<0): tree(x,y,.8,q)
n=0
while n<15000:
    x=q.gauss(0,330) if n<2600 else q.uniform(-1900,1900); y=q.uniform(-420,40) if n<2600 else -250-1500*q.random()**1.3
    if shore(x)-y<32 or math.hypot(x/62,(y-2)/44)<1 or abs(y-road(x))<11 or (abs(x)<11 and -60<y<0) or noise.noise(V((x*.014,y*.014,2)))<-.3: continue
    tree(x,y,1.05,q); n+=1
# sky, sun
w=D.worlds.new('w'); S.world=w; w.use_nodes=True; t=w.node_tree; N=t.nodes.new; e=N('ShaderNodeTexEnvironment'); e.image=D.images.load(A+'h/kloppenheim_06_puresky.hdr'); mp=N('ShaderNodeMapping'); c=N('ShaderNodeTexCoord'); mp.inputs['Rotation'].default_value=(0,0,math.radians(-100)); t.links.new(c.outputs['Generated'],mp.inputs[0]); t.links.new(mp.outputs[0],e.inputs[0]); b=t.nodes['Background']; t.links.new(e.outputs[0],b.inputs[0]); b.inputs[1].default_value=.62
l=D.lights.new('sun','SUN'); l.energy=2.1; l.angle=.01; l.color=(1,.62,.36); o=link(D.objects.new('sun',l)); az=math.radians(-36+100); o.rotation_euler=V((-math.cos(az),-math.sin(az),-.32)).to_track_quat('-Z','Y').to_euler()
C=D.cameras.new('c'); o=link(D.objects.new('c',C)); S.camera=o; C.lens=30; C.clip_end=30000; C.clip_start=1
S.render.engine='CYCLES'; c=S.cycles; c.samples=SPP; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.adaptive_threshold=.03; c.max_bounces=7; c.diffuse_bounces=3; c.transparent_max_bounces=24; c.sample_clamp_indirect=5; c.caustics_reflective=False; c.caustics_refractive=False
S.render.resolution_x,S.render.resolution_y=W,H; S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'; S.view_settings.exposure=.35; S.render.use_persistent_data=True
S.render.image_settings.file_format='PNG'
from bpy_extras.object_utils import world_to_camera_view as wc
FR=36
for f in range(F0,F1,STEP):
    t=math.pi/2+2*math.pi*f/FR; r=236; o.location=(r*math.cos(t),r*math.sin(t),52); o.rotation_euler=(V((0,0,66))-o.location).to_track_quat('-Z','Y').to_euler(); bpy.context.view_layer.update()
    for tag,fl in(('BOX',NF-1),('BOX12',11)):   # screen outline of each apartment that can be opened
        a=ang(fl); ps=[(x*math.cos(a)-y*math.sin(a),x*math.sin(a)+y*math.cos(a),z) for z in(BASE+fl*FH-.35,BASE+(fl+1)*FH) for x,y in outline(fl,0,.75)[::4]]; v=[wc(S,o,V(p)) for p in ps]; print(tag,f,*[round(k,4) for k in(min(p.x for p in v),1-max(p.y for p in v),max(p.x for p in v),1-min(p.y for p in v))],flush=True)
    if SPP: S.render.filepath=f'{B}renders/{OUT}{f:02d}.png'; bpy.ops.render.render(write_still=True)   # 0 samples: outlines only
