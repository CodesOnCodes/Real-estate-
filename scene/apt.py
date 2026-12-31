import sys
import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lib.py')).read())
a=sys.argv[sys.argv.index('--')+1:]; mode,cam,W,H_,SPP,out=a[0],a[1],int(a[2]),int(a[3]),int(a[4]),a[5]; DOLL=cam=='doll'
TILE=mat('tile',rough=.2,tex='marble_01',scale=2.6,mul=(1.25,1.24,1.26),sat=.5,bump=.15)
KNIT=mat('knit',rough=.5,tex='poly_wool_herringbone',scale=.3,bump=.6,mul=(1.1,.86,.68)); LINEN=mat('linen',rough=.5,tex='rough_linen',scale=.35,mul=(1.5,1.35,1.15),sat=0,bump=.35)
VEL=mat('velvet',(.27,.2,.15),.75); VEL.node_tree.nodes['Principled BSDF'].inputs['Sheen Weight'].default_value=.6
TERRY=mat('terry',rough=.5,tex='curly_teddy_natural',scale=.12,mul=(1.02,1,.98),bump=.8,sat=.25); PORC=mat('porcelain',(.86,.85,.83),.07); PAPER=mat('paper',(.8,.76,.68),.9)
SCREEN=mat('screen',(.004,.004,.005),.09); DOOR=mat('door',rough=.3,tex='european_walnut_veneer_04',scale=1.2,mul=(.42,.34,.27),bump=.1,rot=(0,math.pi/2,0)); TEAK=mat('teak',rough=.4,tex='oak_veneer_01',scale=1.4,mul=(.85,.72,.58),bump=.3)
GLOW=emit('glow',(1,.8,.58),5); MIRROR=mat('mirror',(.93,.93,.93),.0,1); ODR=mat('outfab',rough=.5,tex='rough_linen',scale=.4,mul=(1.25,1.12,.95),sat=0,bump=.5)
X0,X1,Y0,Y1,Z=-4.6,4.6,-5.6,3.6,3.0
# shell
box(X0-.2,Y0-.2,-.2,X1+.2,Y1,0,FLOOR,0); box(4.8,-2.3,-.2,10.6,Y1,0,FLOOR,0); box(4.8,Y0-.2,-.2,10.6,-2.3,0,TILE,0)
for ix in (range(-4,9) if DOLL else range(-6,11)): box(ix*1.2+.002,Y1,-.2,ix*1.2+1.198,5.4,-.02,STONE,.002); box(ix*1.2+.002,5.403,-.2,ix*1.2+1.198,7.3,-.02,STONE,.002)
if not DOLL: box(X0-3,Y0-.2,Z+.18,13.2,Y1+1.6,Z+.45,CEIL,0); box(4.8,Y0,Z,10.4,Y1,Z+.1,CEIL,0)
d=.55  # tray ceiling with hidden light
if not DOLL:
  for q in((X0,Y0,X0+d,Y1),(X1-d,Y0,X1,Y1),(X0+d,Y0,X1-d,Y0+d+.5),(X0+d,Y1-d,X1-d,Y1)): box(q[0],q[1],Z,q[2],q[3],Z+.1,CEIL,.002)
if not DOLL:
  for q in((X0+d-.12,Y0+1.1,X0+d-.08,Y1-d),(X1-d+.08,Y0+1.1,X1-d+.12,Y1-d)): box(*q[:2],Z+.1,*q[2:],Z+.12,LED,0)
H=Z+(0 if DOLL else .2); box(X1,-1.2,0,4.8,Y1,H,WALL,0); box(X1,Y0-.2,0,4.8,-2.1,H,WALL,0); box(X1,-2.1,2.4,4.8,-1.2,H,WALL,0); box(X0-.2,Y0-.2,0,X0,Y1,H,WALL,0); box(X0-.2,Y0-.2,0,10.6,Y0,H,WALL,0)
box(X1-.015,Y0+.7,0,X1,-2.16,.09,CEIL,.002); box(X1-.015,-1.14,0,X1,Y1,.09,CEIL,.002)
for q in((X1-.02,-2.16,0,X1+.22,-2.09,2.46),(X1-.02,-1.21,0,X1+.22,-1.14,2.46),(X1-.02,-2.1,2.39,X1+.22,-1.2,2.46)): box(*q,WAL,.003)
def pane(x0,x1,y,z0,z1):
    e=D.meshes.new('pane'); e.from_pydata([(x0,y,z0),(x1,y,z0),(x1,y,z1),(x0,y,z1)],[],[(0,1,2,3)]); e.materials.append(GLASS); link(D.objects.new('pane',e))
# glazing
for k in range(5):
    x=X0+(X1-X0)*k/4; box(x-.025,Y1-.09,0,x+.025,Y1,Z,BLK,.002)
    if k<4: pane(x+.025,x+2.275,Y1-.05,.05,Z-.05)
box(X0,Y1-.09,0,X1,Y1,.05,BLK,.002); box(X0,Y1-.09,Z-.05,X1,Y1,Z+.1,BLK,.002)
for k in (range(1,9) if DOLL else range(11)): pane(-7.6+k*1.9+.01,-7.6+(k+1)*1.9-.01,7.15,0,1.08)
box(-4.8 if DOLL else -7.6,7.13,1.08,10.8 if DOLL else 13.3,7.172,1.1,BRASS,.003)
# curtains
def curtain(x0,x1,y,m,amp=.055,w=.15,ph=0):
    n=int((x1-x0)/w*14); vs=[];fs=[]
    for i in range(n+1):
        for j in range(13):
            z=.012+(Z-.03)*j/12; t=i/14*2*math.pi+ph; k=1-.25*j/12
            vs.append((x0+(x1-x0)*i/n+.02*math.sin(t*2)*k,y+amp*k*math.sin(t)+.02*noise.noise(V((i*.05,j*.2,ph))),z))
    for i in range(n):
        for j in range(12): q=i*13+j; fs.append((q,q+13,q+14,q+1))
    e=D.meshes.new('cur'); e.from_pydata(vs,[],fs); e.materials.append(m); [setattr(p,'use_smooth',True) for p in e.polygons]; link(D.objects.new('cur',e))
curtain(X0+.05,X0+1.25,Y1-.25,SHEER); curtain(X1-1.25,X1-.05,Y1-.25,SHEER,ph=1)
curtain(X0+.03,X0+.55,Y1-.42,WOOL,.05,.13); curtain(X1-.55,X1-.03,Y1-.42,WOOL,.05,.13,2)
# left feature wall: marble panel and walnut slats
y=-1.6
while y<Y1-.5:
    if not(.1<y<2.0): box(X0,y,0,X0+.045,y+.032,Z,WAL,.002)
    y+=.055
box(X0,-1.65,0,X0+.012,Y1-.45,Z,DARK,0); box(X0,.1,0,X0+.05,2.03,Z,MAR,.002)
model('modern_wooden_cabinet',(X0+.36,1.06,0),90)
model('ceramic_vase_01',(X0+.32,1.9,.68),20); model('brass_vase_01',(X0+.33,.2,.68),0,.7); model('horse_statue_01',(X0+.36,.55,.68),70,1.3)
# sofa facing left
sx=3.35
box(sx-.5,-.75,.06,sx+.52,2.55,.16,DARK,.01)
cushion((sx+.02,.9,.235),(1.06,3.36,.2),.06,BOU,.005)
hp=math.pi/2
for k in range(3):
    soft('seat',(sx-.09,-.02+k*.92,.43),(0,.02*(k-1),hp*(k%2)),(1,1,.40),BOU); soft('back',(sx+.27,-.02+k*.92,.73),(hp-.2,0,-hp),(.94,1.05,.62),BOU)
cushion((sx+.44,.9,.46),(.2,3.36,.52),.09,BOU,.01,seed=9)
for yy,k in((-.66,11),(2.46,12)): cushion((sx+.02,yy,.4),(1.04,.26,.5),.11,BOU,.015,seed=k)
soft('pillow',(sx+.0,2.05,.80),(hp-.35,.5,-hp-.35),(.95,.95,.8),RUST); soft('pillow2',(sx-.08,1.68,.74),(hp-.45,.15,-hp-.1),(.9,.9,.8),WOOL)
soft('pillow',(sx+.02,-.28,.80),(hp-.35,-.35,-hp+.3),(.95,.95,.8),WOOL); soft('lumbar',(sx-.1,.12,.70),(hp-.5,.06,-hp+.1),(.9,.9,.8),RUST)
t=soft('throw',(sx-.12,1.35,-.02),(0,0,hp),(.62,.8,1),KNIT); t.location=(sx-.55,1.2,-20)
cushion((1.15,.9,.012),(3.7,3.9,.03),.012,RUG,0,wr=.002)
model('coffee_table_round_01',(1.35,.9,.026),15,.95)
model('book_encyclopedia_set_01',(20,20,0)); model('wooden_bowl_01',(1.55,1.15,.49),30); model('brass_vase_03',(1.15,.65,.49),0); model('potted_plant_04',(1.12,1.08,.49),50,.8)
model('mid_century_lounge_chair',(-.95,1.95,.026),62); model('modern_arm_chair_01',(-.95,.0,.026),108); soft('lumbar',(-1.0,.02,.62),(math.pi/2-.35,0,math.radians(108)),(.62,.75,.7),RUST)
model('side_table_tall_01',(3.35,-1.25,0),0,.8); model('potted_plant_02',(3.35,-1.25,.61),40,.55)
model('potted_plant_01',(-3.75,2.65,0),30,1.25); model('potted_plant_01',(3.6,3.0,0),200,1.0)
# lived-in detail
def books(x,y,z,n,rz=0,seed=1):
    q=random.Random(seed); cs=[mat('bk%d%d'%(seed,i),c,.6) for i,c in enumerate(((.5,.46,.4),(.16,.1,.07),(.75,.72,.66),(.35,.13,.06),(.06,.08,.1)))]
    for i in range(n):
        w,d,h=.3-.02*i+q.uniform(-.01,.01),.22-.015*i,q.uniform(.022,.04); a=math.radians(rz+q.uniform(-7,7))
        for dx,dz,mm,ww,hh in((0,0,cs[(i+seed)%5],w,h),(.006,.003,PAPER,w-.004,h-.006)):
            o=box(-ww/2,-d/2+(.004 if dx else 0),0,ww/2,d/2+(.0015 if dx else 0),hh,mm,.0015); o.location=(x+dx*0,y,z+dz); o.rotation_euler=(0,0,a)
        z+=h
    return z
z=books(1.05,1.22,.49,3,20,1); books(X0+.36,1.45,.68,4,85,2); books(1.62,.72,.49,2,-30,3)
box(X0+.05,.33,1.02,X0+.085,1.8,1.86,SCREEN,.004)
pipe([(3.95,-.98,.02),(3.98,-1.0,1.2),(3.8,-.8,1.95),(3.3,-.35,2.08),(3.0,-.1,1.9)],.011,BRASS); cyl(3.95,-.98,0,.03,.15,MAR)
loft([(.03,.03,1.9,0),(.1,.1,1.87,0),(.17,.17,1.76,0),(.165,.165,1.76,0),(.095,.095,1.86,0)],BRASS,(3.0,-.1,0),cap=False); lamp((3.0,-.1,1.79),9)
box(X0,-3.55,0,X0+.03,-2.45,2.5,WAL,.004); box(X0+.02,-3.5,.01,X0+.05,-2.5,2.45,DOOR,.004); box(X0+.05,-2.66,.8,X0+.085,-2.63,1.7,BRASS,.004)
# art, right wall
ART=mat('art',rough=.8); t=ART.node_tree; N=t.nodes.new; c=N('ShaderNodeTexCoord'); n=N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=.9; n.inputs['Detail'].default_value=3; n.inputs['Distortion'].default_value=2.2; r=N('ShaderNodeValToRGB'); r.color_ramp.interpolation='EASE'
for p,q in((.42,(.68,.6,.5)),(.5,(.42,.17,.07)),(.53,(.75,.69,.6)),(.62,(.06,.075,.08))): r.color_ramp.elements.new(p).color=(*q,1)
r.color_ramp.elements[0].color=(.75,.7,.62,1); t.links.new(c.outputs['Object'],n.inputs['Vector']); t.links.new(n.outputs[0],r.inputs[0]); t.links.new(r.outputs[0],t.nodes['Principled BSDF'].inputs['Base Color'])
box(X1-.045,.0,1.25,X1-.002,1.8,2.5,WAL,.003); box(X1-.05,.03,1.28,X1-.03,1.77,2.47,ART,0)
# kitchen
kx=[-4.6+i*.766 for i in range(13)]
for i in range(12):
    if 3<=i<9: 
        box(kx[i]+.002,Y0,.1,kx[i+1]-.002,Y0+.62,.86,WAL,.002); box(kx[i]+.002,Y0,2.2,kx[i+1]-.002,Y0+.4,Z,WAL,.002)
    else: box(kx[i]+.002,Y0,.1,kx[i+1]-.002,Y0+.65,Z,WAL,.002)
box(X0,Y0,0,X1,Y0+.55,.1,DARK,0); box(kx[3],Y0,.86,kx[9],Y0+.64,.9,MAR,.002); box(kx[3],Y0,.9,kx[9],Y0+.02,2.2,MAR,0)
box(kx[3]+.03,Y0+.33,2.185,kx[9]-.03,Y0+.36,2.199,LED,0)
box(kx[9]+.05,Y0+.64,.95,kx[10]-.05,Y0+.662,1.5,BLK,.004); box(kx[9]+.05,Y0+.64,1.56,kx[10]-.05,Y0+.662,2.05,BLK,.004)
for z in(1.44,2.0): box(kx[9]+.12,Y0+.69,z,kx[10]-.12,Y0+.705,z+.015,BRASS,.004)
box(kx[5]+.1,Y0+.1,.9,kx[6]+.55,Y0+.55,.906,BLK,.002)
model('jug_01',(kx[4],Y0+.3,.9),30); model('ceramic_vase_03',(kx[7]+.5,Y0+.3,.9),10); model('wooden_bowl_01',(kx[8]+.1,Y0+.33,.9),80); model('brass_goblets',(kx[3]+.35,Y0+.3,.9),0)
def stool(x,y):
    cushion((x,y,.66),(.44,.42,.11),.05,BOU,.015,seed=x); cushion((x,y+.19,.8),(.42,.07,.22),.034,BOU,.01,(.12,0,0),seed=x+3)
    for a in(-1,1):
        for b in(-1,1):
            bpy.ops.mesh.primitive_cylinder_add(radius=.011,depth=.62,location=(x+a*.18,y+b*.17,.31),rotation=(-b*.05,a*.05,0)); bpy.context.object.data.materials.append(BRASS)
        box(x+a*.185-.007,y-.18,.2,x+a*.185+.007,y+.18,.214,BRASS)
    for b in(-1,1): box(x-.19,y+b*.176-.007,.2,x+.19,y+b*.176+.007,.214,BRASS)
iy=-3.35; box(-1.7,iy-.5,.9,1.7,iy+.5,.94,MAR,.003); box(-1.7,iy-.5,0,-1.66,iy+.5,.9,MAR,.003); box(1.66,iy-.5,0,1.7,iy+.5,.9,MAR,.003); box(-1.64,iy-.47,.08,1.64,iy+.18,.899,WAL,.002)
model('wooden_bowl_01',(.75,iy,.94),0,1.2); model('ceramic_vase_01',(-1.1,iy-.1,.94),40,.85)
for k in(-1,0,1): stool(k*1.0,iy+.62)
for k in(-1,0,1):
    model('modern_ceiling_lamp_01',(k*1.0,iy,Z+.18-1.33),0,1.14); l=D.lights.new('p','POINT'); l.energy=14; l.color=(1,.75,.48); l.shadow_soft_size=.08; o=link(D.objects.new('p',l)); o.location=(k,iy,1.95)
if not DOLL:
  for x in(-3.2,-1.1,1.1,3.2):
    for yy in(-1.6,.9): cyl(x,yy,Z+.172,Z+.182,.035,SPOT)
  for x,yy in((5.6,.6),(9.6,.6),(5.6,2.6),(9.6,2.6),(6.5,-4.9),(8.4,-3.4),(9.6,-3.4),(5.5,-3.2)): cyl(x,yy,Z-.005,Z+.004,.035,SPOT); lamp((x,yy,Z-.12),7 if yy>-2 else 13)
exec(open(B+'rooms2.py').read())
for m in D.materials:
    if 'ceiling_lamp' in m.name.lower() and m.use_nodes:
        q=m.node_tree.nodes.get('Principled BSDF')
        if q: q.inputs['Emission Color'].default_value=(1,.8,.58,1); q.inputs['Emission Strength'].default_value=.55
# light
w=D.worlds.new('w'); S.world=w; w.use_nodes=True; t=w.node_tree; N=t.nodes.new; e=N('ShaderNodeTexEnvironment'); e.image=D.images.load(A+'h/lighthouse_top.hdr'); b=t.nodes['Background']; t.links.new(e.outputs[0],b.inputs[0])
lp=N('ShaderNodeLightPath'); mr=N('ShaderNodeMapRange'); mr.inputs['To Min'].default_value=2.3; mr.inputs['To Max'].default_value=.5; t.links.new(lp.outputs['Is Camera Ray'],mr.inputs[0]); t.links.new(mr.outputs[0],b.inputs[1])
l=D.lights.new('sun','SUN'); l.energy=5; l.angle=.012; l.color=(1,.84,.64); o=link(D.objects.new('sun',l)); o.rotation_euler=V((.62,-1,-.62)).to_track_quat('-Z','Y').to_euler()

# camera
C=D.cameras.new('c'); o=link(D.objects.new('c',C)); S.camera=o
cams={ # position, look-at, lens, exposure
'living':((-3.7,-2.3,1.45),(1.9,2.0,.95),21,0),'bedroom':((9.6,3.0,1.5),(6.4,-1.4,.8),20,-.15),'bathroom':((5.1,-2.75,1.55),(9.0,-4.9,.9),19,.05),'terrace':((-6.6,4.3,1.6),(1,6.3,.8),21,-.9),'doll':((2.9,10.2,26.5),(2.9,.55,0),43,-.7),
'p_kitchen':((-2.6,-2.0,1.55),0,0,0),'p_living':((.1,-1.35,1.55),0,0,0),'p_terrace':((-.6,5.0,1.6),0,0,-.85),'p_bedroom':((6.3,1.7,1.55),0,0,-.1),'p_bathroom':((7.5,-3.65,1.55),0,0,.05)}
p,q,f,xp=cams[cam]; o.location=p; C.clip_start=.03; C.clip_end=20000
if cam[:2]=='p_': C.type='PANO'; C.panorama_type='EQUIRECTANGULAR'; o.rotation_euler=(math.pi/2,0,0)
else: C.lens=f; o.rotation_euler=(V(q)-V(p)).to_track_quat('-Z','Y').to_euler()
if DOLL:
    from bpy_extras.object_utils import world_to_camera_view as wc
    S.render.resolution_x,S.render.resolution_y=W,H_; bpy.context.view_layer.update()
    for n,pt in(('kitchen',(-1.6,-2.6,.9)),('living',(1.2,.9,.4)),('terrace',(-.6,5.4,.2)),('bedroom',(7.5,-.3,.6)),('bathroom',(7.8,-3.9,.4))): v=wc(S,o,V(pt)); print('HOT',n,round(v.x,4),round(1-v.y,4))
S.render.engine='CYCLES'; c=S.cycles; c.samples=SPP; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.adaptive_threshold=.02; c.max_bounces=10; c.diffuse_bounces=6; c.transparent_max_bounces=16; c.sample_clamp_indirect=6; c.caustics_reflective=False; c.caustics_refractive=False
S.render.resolution_x,S.render.resolution_y=W,H_; S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'; S.view_settings.exposure=1.05+xp
S.render.image_settings.file_format='PNG'; S.render.filepath=B+'renders/'+out; S.render.use_persistent_data=False; bpy.ops.render.render(write_still=True)
