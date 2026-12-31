# The Shoreline: a one-bedroom apartment on floor 12, in pale oak, sage and terrazzo at golden hour.
import sys
import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lib.py')).read())
a=sys.argv[sys.argv.index('--')+1:]; mode,cam,W,H_,SPP,out=a[0],a[1],int(a[2]),int(a[3]),int(a[4]),a[5]; DOLL=cam=='doll'
hp=math.pi/2
def lamp(loc,e,c=(1,.82,.63),r=.06,_f=lamp): _f(loc,e,c,r)
OAK=mat('oak',rough=.36,tex='oak_veneer_01',scale=1.3,mul=(1.3,1.2,1.08),bump=.2,sat=.62,rot=(0,hp,0)); OAKH=mat('oakh',rough=.36,tex='oak_veneer_01',scale=1.3,mul=(1.3,1.2,1.08),bump=.2,sat=.62)
PLANK=mat('plank',rough=.3,tex='laminate_floor_02',scale=1.75,mul=(1.32,1.25,1.15),bump=.3,sat=.75,rot=(0,0,hp))
CLAY=mat('clay',rough=.5,tex='white_stucco',scale=1.6,mul=(.9,.85,.78),bump=.5); SAGE=mat('sage',(.125,.152,.135),.42); SAGE2=mat('sage2',(.095,.118,.105),.5)
CORD=mat('cord',rough=.5,tex='ribbed_corduroy',scale=.5,mul=(.62,.62,.60),bump=.7,sat=.62); OAT=mat('oat',rough=.5,tex='rough_linen',scale=.35,mul=(1.55,1.4,1.2),sat=0,bump=.4); INK=mat('ink',rough=.5,tex='poly_wool_herringbone',scale=.3,bump=.5,mul=(.2,.3,.38),sat=.4)
OCHRE=mat('ochre',rough=.5,tex='rough_linen',scale=.3,mul=(1.25,.78,.34),bump=.5); JUTE=mat('jute',rough=.5,tex='poly_wool_herringbone',scale=.6,mul=(1.75,1.5,1.2),bump=.9,sat=.7); TERRY=mat('terry',rough=.5,tex='curly_teddy_natural',scale=.12,mul=(1.02,1,.98),bump=.8,sat=.25)
TILES=mat('tiles',rough=.12,tex='long_white_tiles',scale=1.15,mul=(.27,.35,.32),bump=.6,sat=.25); TILEW=mat('tilew',rough=.14,tex='long_white_tiles',scale=1.0,mul=(1.15,1.12,1.06),bump=.6,sat=.5)
PORC=mat('porcelain',(.86,.85,.83),.07); SCREEN=mat('screen',(.004,.004,.005),.09); MIRROR=mat('mirror',(.93,.93,.93),.0,1); GLOW=emit('glow',(1,.78,.55),1.5); STEEL=mat('steel',(.035,.034,.032),.38,.7)
def terrazzo(n,base,cols,rough=.16):
    m=mat(n,base,rough); t=m.node_tree; N=t.nodes.new; L=t.links.new; c=N('ShaderNodeTexCoord'); prev=None
    for sc,th in((34,.33),(75,.30)):
        v=N('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=sc; L(c.outputs['Object'],v.inputs['Vector']); s=N('ShaderNodeSeparateColor'); L(v.outputs['Color'],s.inputs[0])
        r=N('ShaderNodeValToRGB'); r.color_ramp.interpolation='CONSTANT'; e=r.color_ramp.elements; e[0].color=(*cols[0],1); e[1].position=1/len(cols); e[1].color=(*cols[1],1)
        for i in range(2,len(cols)): e.new(i/len(cols)).color=(*cols[i],1)
        L(s.outputs[0],r.inputs[0]); k=N('ShaderNodeMath'); k.operation='LESS_THAN'; k.inputs[1].default_value=th; L(v.outputs['Distance'],k.inputs[0])
        x=N('ShaderNodeMix'); x.data_type='RGBA'; L(k.outputs[0],x.inputs[0]); L(r.outputs[0],x.inputs[7])
        if prev: L(prev,x.inputs[6])
        else: x.inputs[6].default_value=(*base,1)
        prev=x.outputs[2]
    L(prev,t.nodes['Principled BSDF'].inputs['Base Color']); return m
TZ=terrazzo('terrazzo',(.70,.67,.61),((.42,.36,.29),(.24,.26,.22),(.80,.77,.72),(.50,.30,.19),(.60,.57,.51)))
X0,X1,Y0,Y1,Z=-3.4,3.2,-4.4,3.2,2.8; E0,E1=3.4,7.6; YB=5.5; H=Z if DOLL else Z+.15
def art(n,sc,off,cols):
    m=mat(n,rough=.8); t=m.node_tree; N=t.nodes.new; c=N('ShaderNodeTexCoord'); p=N('ShaderNodeMapping'); p.inputs['Location'].default_value=(off,off*.7,off*1.3); k=N('ShaderNodeTexNoise'); k.inputs['Scale'].default_value=sc; k.inputs['Detail'].default_value=2.5; k.inputs['Distortion'].default_value=.7; r=N('ShaderNodeValToRGB'); r.color_ramp.interpolation='CONSTANT'
    e=r.color_ramp.elements; e[0].color=(*cols[0],1); e[1].position=.62; e[1].color=(*cols[-1],1)
    for i,q in enumerate(cols[1:-1]): e.new(.42+.2*i/(len(cols)-2)).color=(*q,1)
    t.links.new(c.outputs['Object'],p.inputs[0]); t.links.new(p.outputs[0],k.inputs['Vector']); t.links.new(k.outputs[0],r.inputs[0]); t.links.new(r.outputs[0],t.nodes['Principled BSDF'].inputs['Base Color']); return m
PALE,SG,NAVY,CL=(.72,.67,.58),(.20,.25,.18),(.05,.075,.095),(.52,.27,.15)
ART1=art('art1',1.0,3.1,(PALE,SG,PALE,NAVY)); ART2=art('art2',1.0,8.4,(PALE,CL,PALE,SG)); ART3=art('art3',.9,14.7,(PALE,(.42,.47,.44),PALE,SG))
def group(old,x,y,rz):
    e=link(D.objects.new('g',None))
    for o in [o for o in D.objects if o not in old and o is not e]:
        if not o.parent: o.parent=e
    e.location=(x,y,0); e.rotation_euler=(0,0,math.radians(rz))
# ---- shell
box(X0-.2,Y0-.2,-.2,E0,Y1,0,PLANK,0); box(E0,-1.0,-.2,E1+.2,Y1,0,PLANK,0); box(E0,Y0-.2,-.2,E1+.2,-1.0,0,TZ,0)
for i in range(-3,7):
    for y0,y1 in((Y1,4.35),(4.353,YB)): box(i*1.1+.002,y0,-.2,i*1.1+1.098,y1,-.02,STONE,.002)
box(-3.6,Y1,-.32,7.7,YB,-.2,CEIL,0); [box(-3.6,y0,-.2,-3.302,y1,-.02,STONE,.002) for y0,y1 in((Y1,4.35),(4.353,YB))]; box(X0-.2,Y0-.2,0,X0,Y1,H,CLAY,0); box(E1,-1.0,0,E1+.2,Y1,H,CLAY,0)
for q in((X0-.2,1.95),(2.85,E1+.2)): box(q[0],Y0-.2,0,q[1],Y0,H,CLAY,0)
box(1.95,Y0-.2,2.3,2.85,Y0,H,CLAY,0)
for q in((Y0,-3.05),(-2.15,-.75),(.15,Y1)): box(X1,q[0],0,E0,q[1],H,CLAY,0)
for q in((-3.05,-2.15),(-.75,.15)): box(X1,q[0],2.25,E0,q[1],H,CLAY,0)
box(E0,-1.1,0,E1+.2,-.9,H,CLAY,0)
if not DOLL: box(X0-.2,Y0-.2,Z,E1+.2,Y1+.01,Z+.3,CEIL,0); box(X0-.2,Y1,Z,E1+.2,YB+.1,Z+.3,CEIL,0)
for y0,y1 in((-3.05,-2.15),(-.75,.15)):   # oak-lined doorways
    for q in((X1-.015,y0-.05,0,E0+.015,y0+.02,2.3),(X1-.015,y1-.02,0,E0+.015,y1+.05,2.3),(X1-.015,y0,2.23,E0+.015,y1,2.3)): box(*q,OAK,.003)
for q in((1.95,2.02),(2.78,2.85)): box(q[0],Y0-.2,0,q[1],Y0+.015,2.3,OAK,.003)
box(2.02,Y0-.2,2.24,2.78,Y0+.015,2.3,OAK,.003); box(2.02,Y0-.06,.01,2.78,Y0-.02,2.24,SAGE2,.003); box(2.1,Y0-.02,.95,2.13,Y0+.02,1.25,STEEL,.004)
for q in((X0,-3.6,X0+.014,Y1),(X1-.014,-2.1,X1,-.8),(X1-.014,.2,X1,Y1),(E0,.2,E0+.014,Y1),(E1-.014,-.9,E1,Y1)): box(q[0],q[1],0,q[2],q[3],.07,CEIL,.002)
# ---- glazing, rail, curtains
def glaze(x0,x1,n):
    for k in range(n+1):
        x=x0+(x1-x0)*k/n; box(x-.022,Y1-.08,0,x+.022,Y1,Z,STEEL,.002)
        if k<n: pane(x+.022,x+(x1-x0)/n-.022,Y1-.045,.04,Z-.04)
    box(x0,Y1-.08,0,x1,Y1,.04,STEEL,.002); box(x0,Y1-.08,Z-.04,x1,Y1,Z,STEEL,.002)
glaze(X0,X1,3); glaze(E0,E1,2); box(X1,Y1-.08,0,E0,Y1,Z,CLAY,0)
rx=(X0-.1,E1+.1); n=round((rx[1]-rx[0])/1.6)
for k in range(n): d=(rx[1]-rx[0])/n; pane(rx[0]+k*d+.01,rx[0]+(k+1)*d-.01,YB-.12,0,1.05)
box(rx[0],YB-.15,1.05,rx[1],YB-.09,1.085,OAKH,.006); box(rx[1]-.06,Y1,1.05,rx[1],YB-.09,1.085,OAKH,.006)
e=D.meshes.new('pe'); e.from_pydata([(rx[1]-.03,Y1,0),(rx[1]-.03,YB-.12,0),(rx[1]-.03,YB-.12,1.05),(rx[1]-.03,Y1,1.05)],[],[(0,1,2,3)]); e.materials.append(GLASS); link(D.objects.new('pe',e)); box(X0-.2,Y1,-.02,X0-.08,YB,1.6 if DOLL else Z,CLAY,.003)
curtain(X0+.05,X0+1.0,Y1-.24,SHEER); curtain(X1-1.0,X1-.05,Y1-.24,SHEER,ph=1); curtain(E0+.04,E0+.85,Y1-.24,SHEER,ph=.4); curtain(E1-.9,E1-.05,Y1-.24,SHEER,ph=2)
curtain(X0+.03,X0+.5,Y1-.4,OAT,.05,.12); curtain(X1-.5,X1-.03,Y1-.4,OAT,.05,.12,2); curtain(E0+.03,E0+.45,Y1-.4,OAT,.05,.12,1); curtain(E1-.5,E1-.03,Y1-.4,OAT,.05,.12,3)
# ---- kitchen on the back wall
kx=[X0+.02+i*.6 for i in range(9)]
for i in range(8):
    if i in(0,1): box(kx[i]+.002,Y0,.1,kx[i+1]-.002,Y0+.64,Z-.02,OAKH,.003)
    else: box(kx[i]+.002,Y0,.1,kx[i+1]-.002,Y0+.60,.86,SAGE,.003); box(kx[i]+.05,Y0+.60,.80,kx[i+1]-.05,Y0+.612,.806,DARK,0)
box(kx[0],Y0,0,kx[8],Y0+.54,.1,DARK,0); box(kx[2],Y0,.86,kx[8]+.02,Y0+.63,.9,TZ,.004); box(kx[8],Y0,0,kx[8]+.02,Y0+.62,.86,TZ,.002)
box(kx[2],Y0,.9,kx[8]+.02,Y0+.015,1.62,TILEW,0); box(kx[2],Y0,1.62,kx[8]+.02,Y0+.27,1.66,OAKH,.003); box(kx[2]+.03,Y0+.2,1.612,kx[8]-.01,Y0+.225,1.62,LED,0)
box(kx[2]+.0,Y0,2.1,kx[8]+.02,Y0+.36,Z-.02,SAGE,.003)
for i in range(3,8): box(kx[i]-.0015,Y0+.355,2.1,kx[i]+.0015,Y0+.362,Z-.02,DARK,0)
box(kx[1]+.05,Y0+.64,.95,kx[2]-.05,Y0+.655,1.52,SCREEN,.004); box(kx[1]+.1,Y0+.68,1.44,kx[2]-.1,Y0+.694,1.455,STEEL,.004)
for z in(1.1,): box(kx[0]+.52,Y0+.655,.9,kx[0]+.545,Y0+.675,1.7,STEEL,.004)
box(kx[3]+.02,Y0+.08,.9,kx[4]+.0,Y0+.53,.906,SCREEN,.003)
sxk=kx[6]+.05; box(sxk-.27,Y0+.12,.899,sxk+.27,Y0+.5,.903,DARK,0); pipe([(sxk,Y0+.07,.9),(sxk,Y0+.07,1.2),(sxk,Y0+.13,1.29),(sxk,Y0+.24,1.27),(sxk,Y0+.26,1.2)],.012,STEEL)
model('wooden_cutting_board',(kx[4]+.42,Y0+.07,1.03),0).rotation_euler=(hp-.16,0,0); model('ceramic_vase_04',(kx[7]+.3,Y0+.28,.9),60,.95); model('wooden_bowl_01',(kx[5]+.0,Y0+.34,.9),40); model('potted_plant_04',(kx[7]-.02,Y0+.2,.9),0,.9)
def dish(x,y,z,r,h,m): loft([(r*.45,r*.45,0,0),(r*.55,r*.55,h*.08,0),(r,r,h,0),(r*.94,r*.94,h*.98,0),(r*.5,r*.5,h*.16,0),(.01,.01,h*.14,0)],m,(x,y,z),p=2,n=40)
STW=[mat('stw%d'%i,c,.35) for i,c in enumerate(((.62,.58,.5),(.3,.33,.28),(.72,.69,.63)))]
for k in range(4): dish(kx[3]+.0,Y0+.13,1.66+k*.022,.11,.035,STW[k%3])
for k in range(3): dish(kx[3]+.33,Y0+.13,1.66+k*.035,.075,.06,STW[(k+1)%3])
for k in range(4): x=kx[4]+.25+k*.11; loft([(.035,.035,0,0),(.04,.04,.08,0),(.037,.037,.08,0),(.033,.033,.01,0)],STW[k%3],(x,Y0+.13,1.66),p=2,n=32)
model('ceramic_vase_01',(kx[6]+.05,Y0+.13,1.66),0,.7); books(kx[6]+.5,Y0+.14,1.66,3,0,8); model('potted_plant_04',(kx[7]+.35,Y0+.14,1.66),70,.8)
# ---- dining
tx,ty=-.95,-1.75
loft([(.26,.26,0,0),(.27,.27,.02,0),(.17,.17,.12,0),(.13,.13,.4,0),(.2,.2,.66,0),(.3,.3,.70,0)],OAK,(tx,ty,0),p=2); loft([(.60,.60,.70,0),(.625,.625,.712,0),(.625,.625,.728,0),(.615,.615,.735,0)],OAKH,(tx,ty,0),p=2,n=120)
def chair(x,y,rz):
    old=set(D.objects)
    cushion((0,0,.45),(.46,.44,.05),.024,OAT,.012,wr=.003,seed=x)
    for s in(-1,1): pipe([(s*.19,-.19,.45),(s*.2,-.21,0)],.0145,OAK); pipe([(s*.2,.21,0),(s*.19,.2,.45),(s*.215,.17,.70)],.015,OAK); box(s*.19-.01,-.19,.40,s*.19+.01,.19,.425,OAK,.004)
    box(-.19,-.2,.395,.19,-.18,.425,OAK,.004); box(-.19,.18,.395,.19,.2,.425,OAK,.004)
    pipe([(-.27,-.07,.69),(-.245,.13,.71),(-.13,.25,.735),(0,.275,.74),(.13,.25,.735),(.245,.13,.71),(.27,-.07,.69)],.0165,OAK); pipe([(0,.215,.44),(0,.255,.58),(0,.27,.73)],.012,OAK)
    group(old,x,y,rz)
for g in(35,125,215,305): r=.72; chair(tx-r*math.sin(math.radians(g+180)),ty+r*math.cos(math.radians(g+180)),g+180)
model('ceramic_vase_02',(tx+.1,ty+.08,.735),0,.75); R=random.Random(5)
STEM=mat('stem',(.17,.11,.06),.8); LEAF=mat('leaf',(.10,.13,.065),.55); q=LEAF.node_tree.nodes['Principled BSDF']; q.inputs['Transmission Weight'].default_value=.0
def branches(x,y,z,h,n=6,seed=1,spread=.45):
    q=random.Random(seed); vs=[];fs=[]
    for k in range(n):
        an=2*math.pi*k/n+q.uniform(-.4,.4); sp=q.uniform(.5,1)*spread; hh=h*q.uniform(.75,1.05); f=lambda t:V((x+math.cos(an)*sp*t**1.7,y+math.sin(an)*sp*t**1.7,z+hh*t-.16*sp*t**3)); pipe([f(i/5) for i in range(6)],.0028,STEM)
        for j in range(22):
            t=.32+.68*j/21; p=f(t); da=an+q.uniform(-2.2,2.2); L=q.uniform(.045,.075); d=V((math.cos(da),math.sin(da),q.uniform(-.1,.7))).normalized(); s=d.cross(V((0,0,1))).normalized()*L*.24; u=V((0,0,L*.07)); b=len(vs)
            vs+=[p,p+d*L*.35+s+u,p+d*L*.7+s*.8+u,p+d*L,p+d*L*.7-s*.8+u,p+d*L*.35-s+u,p+d*L*.5]; fs+=[(b,b+1,b+6),(b+1,b+2,b+6),(b+2,b+3,b+6),(b+3,b+4,b+6),(b+4,b+5,b+6),(b+5,b,b+6)]
    e=D.meshes.new('lv'); e.from_pydata(vs,[],fs); e.materials.append(LEAF); [setattr(p,'use_smooth',True) for p in e.polygons]; link(D.objects.new('lv',e))
branches(tx+.1,ty+.08,.88,.62,7,3); dish(tx-.27,ty-.16,.735,.13,.05,STW[2]); dish(tx+.22,ty-.32,.735,.09,.05,STW[1])
# paper lantern with fine bamboo ribs
lr=.31; lz=1.86; PAP=D.materials.new('lantern'); PAP.use_nodes=True; t=PAP.node_tree; t.nodes.clear(); N=t.nodes.new; e1=N('ShaderNodeEmission'); e1.inputs[0].default_value=(1,.78,.55,1); e1.inputs[1].default_value=.75; df=N('ShaderNodeBsdfTranslucent'); df.inputs[0].default_value=(.9,.85,.76,1); ad=N('ShaderNodeAddShader'); om=N('ShaderNodeOutputMaterial'); [t.links.new(*z) for z in((e1.outputs[0],ad.inputs[0]),(df.outputs[0],ad.inputs[1]),(ad.outputs[0],om.inputs[0]))]
lo=[]; M=44
for i in range(M*4+1):
    p=-hp*.93+math.pi*.93*i/(M*4); rr=lr*math.cos(p)*(1-.03*abs(math.sin(math.pi*i/4))); lo.append((rr,rr,lr*.9*math.sin(p),0))
loft(lo,PAP,(tx,ty,lz),p=2,n=96,cap=False); lamp((tx,ty,lz-.36),16,(1,.74,.47),.2)
if not DOLL: pipe([(tx,ty,Z),(tx,ty,2.4),(tx,ty,lz+.27)],.003,DARK); cyl(tx,ty,Z-.03,Z,.05,CEIL)
# ---- living: sage corduroy sofa on an oak plinth
def sofa(x,y,rz,n,ch):
    old=set(D.objects); w=n*.92; box(-w/2-.06,-.52,.1,w/2+.06,.52,.2,OAKH,.012); box(-w/2,-.44,0,w/2,.44,.1,DARK,0)
    cx=ch*(w/2-.46); box(cx-.52,-1.42,.1,cx+.52,-.5,.2,OAKH,.012); box(cx-.44,-1.34,0,cx+.44,-.4,.1,DARK,0)
    for k in range(n): soft('seat',(-w/2+.46+k*.92,-.06,.33),(0,0,hp*(k%2)),(1,1,.42),CORD); soft('back',(-w/2+.46+k*.92,.27,.64),(hp-.2,0,0),(.94,1.02,.62),CORD)
    soft('seat',(cx,-.93,.33),(0,0,hp),(.94,1,.42),CORD); cushion((0,.45,.42),(w+.1,.17,.50),.08,CORD,.01,seed=9)
    cushion((-ch*(w/2+.03),.0,.38),(.2,1.02,.40),.09,CORD,.012,seed=12)
    soft('pillow',(-ch*(w/2-.33),.07,.70),(hp-.35,-.3,.3),(.95,.95,.8),OAT); soft('pillow2',(-ch*(w/2-.66),.0,.64),(hp-.45,.12,-.1),(.9,.9,.8),OCHRE); soft('pillow',(cx+ch*.1,.06,.70),(hp-.35,.35,-.25),(.95,.95,.8),INK); soft('lumbar',(cx-ch*.2,-.06,.60),(hp-.5,.06,.1),(.95,.95,.8),OAT)
    group(old,x,y,rz)
sofa(-2.78,1.35,90,3,1)
cushion((-1.05,1.3,.008),(3.1,2.7,.018),.008,JUTE,0,wr=.002)
for q in((-2.6,-.05,.5,-.0),(-2.6,2.6,.5,2.65)): pass
loft([(.40,.40,.0,0),(.40,.40,.30,0),(.41,.41,.31,0),(.41,.41,.335,0),(.40,.40,.34,0)],TZ,(-1.05,1.15,.018),p=2,n=96); loft([(.29,.29,.40,0),(.305,.305,.41,0),(.305,.305,.425,0),(.295,.295,.43,0)],OAKH,(-.62,1.62,.018),p=2,n=96)
for k in range(3): g=2*math.pi*k/3; pipe([(-.62+.2*math.cos(g),1.62+.2*math.sin(g),.42),(-.62+.24*math.cos(g),1.62+.24*math.sin(g),.02)],.014,OAK)
books(-1.12,1.05,.358,2,25,4); dish(-.92,1.33,.358,.12,.05,STW[1]); model('ceramic_vase_04',(-.6,1.66,.448),20,.6); cyl(-.72,1.5,.448,.50,.03,PAPER)
def lounge(x,y,rz,m,frame,cush):
    # low slatted timber armchair with cloth-simulated cushions
    old=set(D.objects)
    for s in(-1,1):
        pipe([(s*.36,-.36,.0),(s*.35,-.33,.52)],.018,frame); pipe([(s*.36,.42,0),(s*.35,.36,.52)],.018,frame); cushion((s*.355,.0,.535),(.075,.86,.03),.014,frame,.004,wr=0); box(s*.345-.012,-.33,.24,s*.345+.012,.36,.285,frame,.005)
    for k in range(7): box(-.34,-.32+k*.1,.262,.34,-.27+k*.1,.28,frame,.003)
    for k in range(9): o=box(-.012,-.009,0,.012,.009,.56,frame,.003); o.location=(-.28+k*.07,.30,.27); o.rotation_euler=(-.3,0,0)
    o=box(-.33,-.012,0,.33,.012,.05,frame,.005); o.location=(0,.47,.80); o.rotation_euler=(-.3,0,0)
    soft('seat',(0,-.02,.36),(-.05,0,0),(.74,.78,.34),m); soft('back',(0,.26,.62),(hp-.32,0,0),(.76,.86,.5),m)
    if cush: soft('lumbar',(0,.12,.56),(hp-.42,0,.04),(.7,.75,.7),cush)
    group(old,x,y,rz)
lounge(.95,.35,-155,OAT,OAK,OCHRE)
# media wall
box(X1-.42,.75,.16,X1,2.65,.5,OAK,.004); y=.76
while y<2.64: box(X1-.436,y,.17,X1-.42,y+.018,.49,OAK,.002); y+=.031
box(X1-.44,.74,.5,X1,2.66,.52,TZ,.003); box(X1-.03,1.0,.95,X1-.004,2.4,1.74,SCREEN,.004)
model('ceramic_vase_02',(X1-.22,2.47,.52),0,.8); branches(X1-.22,2.47,.72,.5,5,9,.3); books(X1-.22,.98,.52,3,85,2); model('brass_vase_03',(X1-.22,1.25,.52),0,.8)
for y0,m in((.55,ART1),(1.5,ART2)): box(X0+.002,y0,1.3,X0+.035,y0+.8,2.35,OAK,.003); box(X0+.03,y0+.025,1.325,X0+.037,y0+.775,2.325,PAPER,0); box(X0+.034,y0+.1,1.42,X0+.0385,y0+.7,2.23,m,0)
# floor lamp: linen drum on a slim steel stem
cyl(-3.02,-.42,0,.025,.15,STEEL); pipe([(-3.02,-.42,.02),(-3.02,-.42,.8),(-3.02,-.42,1.5)],.009,STEEL); loft([(.2,.2,1.36,0),(.16,.16,1.64,0)],GLOW,(-3.02,-.42,0),p=2,cap=False); lamp((-3.02,-.42,1.5),9)
model('potted_plant_01',(-2.95,2.75,0) if 0 else (2.75,2.85,0),40,1.15)
# open oak shelving between the doorways
sy0,sy1=-2.05,-.85
for z in(.08,.50,.92,1.34,1.76,2.18): box(X1-.3,sy0,z,X1-.002,sy1,z+.025,OAKH,.002)
for y in(sy0,sy1-.025): box(X1-.3,y,0,X1-.002,y+.025,2.205,OAK,.002)
BK=[mat('spine%d'%i,c,.65) for i,c in enumerate(((.55,.5,.42),(.2,.24,.18),(.7,.66,.58),(.42,.2,.1),(.07,.1,.13),(.3,.27,.22)))]
def row(y0,y1,z,seed):
    q=random.Random(seed); y=y0
    while y<y1:
        w=q.uniform(.016,.042); h=q.uniform(.2,.31); d=q.uniform(.15,.2); m=q.choice(BK); box(X1-.02-d,y,z,X1-.02,y+w-.001,z+h,m,.0015); box(X1-.018-d+.004,y+.002,z+h-.003,X1-.02,y+w-.003,z+h+.0004,PAPER,0); y+=w
row(-2.0,-1.45,.525,1); row(-1.6,-1.0,.945,2); row(-2.0,-1.5,1.365,3); row(-1.4,-.95,1.785,4)
model('ceramic_vase_01',(X1-.15,-1.15,.525),0,.9); model('wicker_basket_01',(X1-.15,-1.7,.105),90,.75); model('wicker_basket_01',(X1-.15,-1.2,.105),90,.75); model('ceramic_vase_04',(X1-.15,-1.85,.945),0,.8); model('potted_plant_04',(X1-.15,-1.2,1.365),0,.9); model('brass_vase_01',(X1-.15,-1.8,1.785),0,.55); books(X1-.15,-1.72,.525,1,90,3); dish(X1-.15,-1.45,2.205,.13,.08,STW[0]); model('jug_01',(X1-.15,-1.85,2.205),0)
# ---- bedroom
bx,by=5.6,.18
y=E0+.62
box(4.05,-.9,0,7.3,-.875,1.15,OAK,.003); x=4.06
while x<7.29: box(x,-.875,.0,x+.028,-.855,1.15,OAKH,.002); x+=.046
box(4.03,-.9,1.15,7.32,-.83,1.175,OAKH,.003); box(4.07,-.895,1.177,7.28,-.88,1.187,LED,0)
box(bx-1.05,by-1.03,.1,bx+1.05,by+1.12,.24,OAKH,.012); box(bx-.95,by-.95,0,bx+.95,by+1.0,.1,DARK,0); cushion((bx,by,.36),(1.9,2.03,.26),.08,OAT,.01,wr=.004)
dv=soft('duvet',(bx,by,-.09),(0,0,math.pi),(1,1,1),OAT)
from mathutils.bvhtree import BVHTree
bv=BVHTree.FromPolygons([v.co for v in dv.data.vertices],[p.vertices for p in dv.data.polygons]); NX,NY=100,28; vs=[(0,0,0)]*((NX+1)*(NY+1))
for j in range(NY+1):   # drape a woven blanket over the duvet, letting the ends fall down the sides
    for sg in(-1,1):
        u=0; z=None; run=0
        for i in range(NX//2+1):
            y=.35+.62*j/NY+.02*math.sin(sg*i*.09+1); h=bv.ray_cast(V((sg*u,-y,3)),V((0,0,-1)))[0]
            if h and (z is None or z-h.z<.08): z=h.z; u2=u+.0225
            else: z-=.0225; u2=u
            vs[(NX//2+sg*i)*(NY+1)+j]=(sg*(u+.012),y,z+.014); u=u2
e=D.meshes.new('blanket'); e.from_pydata(vs,[],[(i*(NY+1)+j,(i+1)*(NY+1)+j,(i+1)*(NY+1)+j+1,i*(NY+1)+j+1) for i in range(NX) for j in range(NY)]); e.materials.append(CORD); [setattr(p,'use_smooth',True) for p in e.polygons]
o=link(D.objects.new('blanket',e)); o.location=(bx,by,-.09); q=o.modifiers.new('m','SMOOTH'); q.iterations=4; q=o.modifiers.new('t','SOLIDIFY'); q.thickness=.014; q.offset=1; q=o.modifiers.new('s','SUBSURF'); q.levels=q.render_levels=1
for s in(-.46,.46): soft('bedpillow',(bx+s,by-.70,.74),(.95,0,s*.06),(1.12,1.05,.62),CORD); soft('bedpillow',(bx+s*.98,by-.50,.73),(.80,0,-s*.08),(1.05,1,.6),OAT)
soft('lumbar',(bx,by-.22,.70),(.72,0,.03),(1.25,1.05,.85),OCHRE)
for x in(4.33,6.88):
    box(x-.22,-.855,.36,x+.22,-.45,.40,OAKH,.004); box(x-.22,-.855,.18,x+.22,-.45,.21,OAKH,.004); [box(x+s*.21-.01,-.855,.18,x+s*.21+.01,-.45,.40,OAK,.003) for s in(-1,1)]
    cyl(x,-.66,.40,.415,.055,STEEL); pipe([(x,-.66,.41),(x,-.66,.5),(x,-.66,.58)],.006,STEEL); loft([(.10,.10,.55,0),(.125,.125,.62,0),(.125,.125,.68,0),(.10,.10,.75,0)],PAP,(x,-.66,0),p=2,cap=False); lamp((x,-.5,.66),2.2)
books(6.88,-.66,.21,3,5,5); cushion((bx,.85,.008),(3.1,2.3,.018),.008,JUTE,0,wr=.002,seed=4)
# wardrobe with ribbed oak doors
box(E0+.002,.75,.06,E0+.56,2.55,Z-.25,OAK,.003); y=.76
while y<2.54:
    if abs(y-1.643)>.02: box(E0+.56,y,.08,E0+.574,y+.02,Z-.27,OAK,.002)
    y+=.034
for y in(1.60,1.69): box(E0+.574,y-.008,1.0,E0+.594,y+.008,1.4,STEEL,.004)
# writing desk by the window
box(E1-.55,1.35,.71,E1-.002,2.65,.74,OAKH,.004); box(E1-.53,1.37,.60,E1-.002,2.63,.71,OAK,.003)
for y in(1.4,2.6): pipe([(E1-.5,y,.6),(E1-.5,y,0)],.014,STEEL); pipe([(E1-.05,y,.6),(E1-.05,y,0)],.014,STEEL)
chair(E1-.85,2.0,90); box(E1-.42,1.78,.74,E1-.18,2.12,.755,mat('alu',(.55,.55,.55),.3,.9),.006); o=box(-.004,-.17,0,.004,.17,.23,SCREEN,.003); o.location=(E1-.18,1.95,.755); o.rotation_euler=(0,.25,0)
model('ceramic_vase_04',(E1-.2,2.45,.74),0,.75); books(E1-.25,1.52,.74,2,80,7); box(E1-.035,1.45,1.3,E1-.002,2.45,2.05,OAK,.003); box(E1-.038,1.48,1.33,E1-.03,2.42,2.02,ART3,0)
# ---- bathroom: terrazzo, green tiles, window to the east
wy0,wy1=-4.0,-2.6
box(E1,Y0-.2,0,E1+.2,wy0,H,CLAY,0); box(E1,wy1,0,E1+.2,-1.0,H,CLAY,0); box(E1,wy0,0,E1+.2,wy1,1.0,CLAY,0)
if not DOLL: box(E1,wy0,2.4,E1+.2,wy1,H,CLAY,0)
for q in((wy0,1.0,wy0+.04,2.4),(wy1-.04,1.0,wy1,2.4),(wy0,1.0,wy1,1.04),(wy0,2.36,wy1,2.4)): box(E1+.04,q[0],q[1],E1+.09,q[2],q[3],STEEL,.002)
def pq(vs): e=D.meshes.new('pq'); e.from_pydata(vs,[],[(0,1,2,3)]); e.materials.append(GLASS); link(D.objects.new('pq',e))
pq([(E1+.065,wy0,1.02),(E1+.065,wy1,1.02),(E1+.065,wy1,2.38),(E1+.065,wy0,2.38)])
box(E1-.01,wy0-.02,.985,E1+.04,wy1+.02,1.005,TZ,.003)
box(5.5,-1.115,0,E1,-1.1,Z,TILES,0); box(E1-.015,-2.35,0,E1,-1.1,Z,TILES,0); box(5.5,-2.35,0,E1,-1.1,.012,TZ,0)
pane(5.6,E1-.02,-2.35,.02,2.15); box(5.58,-2.36,0,5.6,-2.34,2.17,STEEL,.002); box(5.58,-2.36,2.15,E1,-2.34,2.17,STEEL,.002)
sh=6.9; pipe([(sh,-1.115,1.05),(sh,-1.16,1.1),(sh,-1.16,2.1),(sh,-1.24,2.2),(sh,-1.5,2.2)],.011,STEEL); cyl(sh,-1.52,2.17,2.185,.13,STEEL); box(sh-.1,-1.16,1.0,sh+.1,-1.115,1.06,STEEL,.006); box(5.95,-1.24,1.0,6.4,-1.115,1.02,TZ,.003)
AMB=mat('amber',(.2,.08,.02),.1)
for k in(0,1): cyl(6.05+k*.1,-1.18,1.02,1.18,.03,AMB); cyl(6.05+k*.1,-1.18,1.18,1.21,.012,STEEL)
box(4.95,Y0,0,E1,Y0+.012,1.1,TILES,0); vx0,vx1=5.35,7.15
box(vx0,Y0+.012,.42,vx1,Y0+.5,.78,OAK,.004); x=vx0+.005
while x<vx1-.02: box(x,Y0+.5,.425,x+.02,Y0+.512,.775,OAK,.002); x+=.033
box(vx0-.02,Y0+.012,.78,vx1+.02,Y0+.53,.82,TZ,.004)
bxn=6.45; loft([(.13,.13,0,0),(.19,.19,.04,0),(.205,.205,.13,0),(.197,.197,.133,0),(.17,.17,.05,0),(.02,.02,.025,0)],STW[2],(bxn,Y0+.29,.82),p=2); pipe([(bxn,Y0+.012,1.09),(bxn,Y0+.1,1.09),(bxn,Y0+.2,1.09),(bxn,Y0+.23,1.06)],.012,STEEL); cyl(bxn+.16,Y0+.03,1.075,1.105,.02,STEEL)
loft([(.44,.44,0,0),(.44,.44,.012,0)],LED,(bxn,Y0+.014,1.68),p=2,n=128).rotation_euler=(hp,0,math.pi); loft([(.46,.46,0,0),(.46,.46,.012,0)],MIRROR,(bxn,Y0+.045,1.68),p=2,n=128).rotation_euler=(-hp,0,0); lamp((bxn,Y0+.4,2.3),9)
model('ceramic_vase_04',(5.55,Y0+.26,.82),0,.7); branches(5.55,Y0+.26,1.04,.32,4,12,.2); cyl(5.95,Y0+.2,.82,.97,.032,AMB); cyl(5.95,Y0+.2,.97,1.0,.013,STEEL)
for k in range(3): cushion((5.7,Y0+.27,.53-.0+k*.0),(.01,.01,.01),.004,TERRY)if 0 else cushion((6.95,Y0+.29,.848+k*.052),(.30,.24,.055),.024,TERRY,.004,wr=.004,seed=k)
loft([(.15,.2,.1,-.02),(.17,.25,.2,0),(.185,.275,.36,.01),(.187,.278,.4,.01),(.187,.278,.402,.01),(.187,.278,.43,.01),(.18,.27,.44,.01)],PORC,(4.35,Y0+.29,0),p=2.5); box(3.95,Y0,0,4.75,Y0+.02,1.1,TILES,.002); box(4.23,Y0+.02,.95,4.47,Y0+.03,1.09,STEEL,.003)
for x in(4.35,4.85): pipe([(x,-1.32,0),(x,-1.2,.95),(x,-1.12,1.8)],.014,OAK)
for i in range(5): z=.35+i*.33; yy=-1.32+.2*z/1.8; pipe([(4.35,yy,z),(4.6,yy,z),(4.85,yy,z)],.010,OAK)
cushion((4.6,-1.245,1.02),(.42,.05,.66),.02,TERRY,.004,wr=.012,seed=40); cushion((4.6,-1.29,.52),(.40,.045,.34),.02,CORD,.004,wr=.01,seed=42)
cushion((6.35,-3.42,.012),(1.25,.6,.024),.01,TERRY,0,wr=.002,seed=41); model('wooden_stool_01',(5.2,-1.75,0),20); model('potted_plant_02',(E1-.25,-2.75,1.005) if 0 else (7.3,-4.1,.82),0,.55)
# ---- balcony
lounge(-1.9,4.3,152,OAT,OAK,INK); lounge(-.5,4.3,-158,OAT,OAK,OCHRE)
loft([(.2,.2,0,0),(.2,.2,.4,0),(.26,.26,.41,0),(.26,.26,.44,0)],TZ,(-1.2,4.5,-.02),p=2,n=80); model('ceramic_vase_01',(-1.2,4.5,.42),0,.6)
model('outdoor_table_chair_set_01',(5.4,4.4,-.02),12)
for x,y,s,r in((-3.05,4.9,1.3,0),(2.2,3.75,1.15,60),(2.75,4.0,.85,190),(7.1,4.9,1.25,120)): model('potted_plant_01',(x,y,-.02),r,s)
# ---- ceiling: oak slats over the kitchen and dining, hidden light, spots
if not DOLL:
    y=Y0+.75
    while y<-.75: box(X0+.3,y,Z-.075,X1-.3,y+.035,Z-.02,OAKH,.002); y+=.075
    box(X0+.28,Y0+.72,Z-.02,X1-.28,-.72,Z-.001,DARK,0); box(X0+.1,-.70,Z-.03,X1-.1,-.68,Z-.012,LED,0)
    for x,y,e in((-2.2,.5,6),(0,.5,6),(2.0,.5,6),(-2.2,2.2,6),(0,2.2,6),(2.0,2.2,6),(4.6,.4,4),(6.6,.4,4),(4.6,2.3,4),(6.6,2.3,4),(4.4,-2.6,10),(5.6,-3.2,10),(6.8,-3.2,10),(6.6,-1.7,8),(-2.2,-2.9,8),(.2,-2.9,8),(1.6,-1.4,8)):
        zz=Z-.08 if y<-.75 and x<3 else Z; cyl(x,y,zz-.006,zz+.003,.032,SPOT); lamp((x,y,zz-.32),e)
# ---- golden-hour sky, sea, sun
w=D.worlds.new('w'); S.world=w; w.use_nodes=True; t=w.node_tree; N=t.nodes.new; e=N('ShaderNodeTexEnvironment'); e.image=D.images.load(A+'h/kloppenheim_06_puresky.hdr'); mp=N('ShaderNodeMapping'); c=N('ShaderNodeTexCoord'); mp.inputs['Rotation'].default_value=(0,0,math.radians(-100)); b=t.nodes['Background']; t.links.new(c.outputs['Generated'],mp.inputs[0]); t.links.new(mp.outputs[0],e.inputs[0]); t.links.new(e.outputs[0],b.inputs[0])
lp=N('ShaderNodeLightPath'); mr=N('ShaderNodeMapRange'); mr.inputs['To Min'].default_value=1.6; mr.inputs['To Max'].default_value=.40; t.links.new(lp.outputs['Is Camera Ray'],mr.inputs[0]); t.links.new(mr.outputs[0],b.inputs[1])
l=D.lights.new('sun','SUN'); l.energy=3.6; l.angle=.014; l.color=(1,.70,.44); o=link(D.objects.new('sun',l)); o.rotation_euler=V((-.55,-1,-.30)).to_track_quat('-Z','Y').to_euler()
if DOLL: o.rotation_euler=V((-.55,-1,-.95)).to_track_quat('-Z','Y').to_euler(); l.color=(1,.8,.58); box(-60,-60,-1.2,60,60,-1,mat('ground',(.1,.085,.07),.9),0)
else:
    SEA=mat('sea',(.010,.030,.040),.22); SEA.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value=.16; t=SEA.node_tree; N=t.nodes.new; c=N('ShaderNodeTexCoord'); prev=None
    for sc,ds in((.035,1.1),(.22,.22),(1.1,.02)):
        n=N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=sc; n.inputs['Detail'].default_value=5; u=N('ShaderNodeBump'); u.inputs['Strength'].default_value=.7; u.inputs['Distance'].default_value=ds; t.links.new(c.outputs['Object'],n.inputs[0]); t.links.new(n.outputs[0],u.inputs['Height'])
        if prev: t.links.new(prev,u.inputs['Normal'])
        prev=u.outputs[0]
    t.links.new(prev,t.nodes['Principled BSDF'].inputs['Normal']); box(-9000,-9000,-51,9000,9000,-50,SEA,0)
# ---- camera
C=D.cameras.new('c'); o=link(D.objects.new('c',C)); S.camera=o
cams={'living':((2.6,-.6,1.45),(-2.4,1.9,.8),20,0),'kitchen':((1.9,.2,1.5),(-1.6,-3.4,1.0),20,0),'bedroom':((7.1,2.75,1.5),(5.0,-.6,.75),19,0),'bathroom':((3.75,-2.1,1.5),(6.8,-3.6,1.0),18,0),'balcony':((-3.0,3.5,1.6),(3,5.6,.9),20,-.25),'doll':((2.1,8.6,21.5),(2.1,.45,0),43,-.3),
'p_kitchen':((.75,-2.15,1.55),0,0,0),'p_living':((.55,1.75,1.55),0,0,0),'p_balcony':((.9,4.35,1.55),0,0,-.25),'p_bedroom':((5.0,2.2,1.55),0,0,0),'p_bathroom':((5.15,-2.95,1.55),0,0,0)}
p,q,f,xp=cams[cam]; o.location=p; C.clip_start=.03; C.clip_end=20000
if cam[:2]=='p_': C.type='PANO'; C.panorama_type='EQUIRECTANGULAR'; o.rotation_euler=(hp,0,0)
else: C.lens=f; o.rotation_euler=(V(q)-V(p)).to_track_quat('-Z','Y').to_euler()
S.render.resolution_x,S.render.resolution_y=W,H_
if DOLL:
    from bpy_extras.object_utils import world_to_camera_view as wc
    bpy.context.view_layer.update()
    for n,pt in(('kitchen',(.4,-2.9,.9)),('living',(-.3,1.0,.4)),('balcony',(1.2,4.4,.1)),('bedroom',(5.7,.7,.6)),('bathroom',(5.3,-2.9,.4))): v=wc(S,o,V(pt)); print('HOT',n,round(v.x,4),round(1-v.y,4))
S.render.engine='CYCLES'; c=S.cycles; c.samples=SPP; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.adaptive_threshold=.02; c.max_bounces=10; c.diffuse_bounces=6; c.transparent_max_bounces=16; c.sample_clamp_indirect=6; c.caustics_reflective=False; c.caustics_refractive=False
S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'; S.view_settings.exposure=.8+xp
S.render.image_settings.file_format='PNG'; S.render.filepath=B+'renders/'+out; bpy.ops.render.render(write_still=True)
