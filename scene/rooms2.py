
# ---- bedroom: x 4.8..10.4, y -2.2..3.6
box(4.8,-2.4,0,9.45,-2.2,H,WALL,0); box(10.3,-2.4,0,10.6,-2.2,H,WALL,0); box(9.45,-2.4,2.4,10.3,-2.2,H,WALL,0)
for q in((9.39,-2.42,0,9.46,-2.18,2.46),(10.29,-2.42,0,10.36,-2.18,2.46),(9.45,-2.42,2.39,10.3,-2.18,2.46)): box(*q,WAL,.003)
box(10.4,-2.2,0,10.6,Y1,H,WALL,0)
box(4.8,-1.14,0,4.815,Y1,.09,CEIL,.002); box(10.385,-2.18,0,10.4,Y1,.09,CEIL,.002)
for k in range(4):
    x=4.8+5.6*k/3; box(x-.025,Y1-.09,0,x+.025,Y1,Z,BLK,.002)
    if k<3: pane(x+.025,x+1.841,Y1-.05,.05,Z-.05)
box(4.8,Y1-.09,0,10.4,Y1,.05,BLK,.002); box(4.8,Y1-.09,Z-.05,10.4,Y1,Z+(0 if DOLL else .1),BLK,.002)
curtain(4.86,6.0,Y1-.25,SHEER,ph=.4); curtain(9.25,10.35,Y1-.25,SHEER,ph=2); curtain(4.84,5.4,Y1-.42,WOOL,.05,.13,1); curtain(9.8,10.37,Y1-.42,WOOL,.05,.13,3)
bx,by=7.5,-1.0
box(5.75,-2.2,0,9.25,-2.17,1.5,WAL,.003); box(5.75,-2.2,1.5,9.25,-2.185,1.515,BRASS,.002)
for k in range(9): cushion((6.38+k*.28,-2.125,.78),(.275,.11,1.2),.045,VEL,.02,wr=.002,seed=k)
box(5.78,-2.195,1.52,9.22,-2.18,1.535,LED,0)
cushion((bx,by,.2),(2.06,2.16,.24),.06,VEL,.0,wr=.002)
for x in(-.85,.85):
    for y in(-.9,.9): box(bx+x-.03,by+y-.03,0,bx+x+.03,by+y+.03,.09,BRASS)
cushion((bx,by,.42),(1.9,2.03,.26),.08,LINEN,.01,wr=.004)
soft('duvet',(bx,by,-.03),(0,0,math.pi),(1,1,1),LINEN); soft('throw',(bx,by,-.03),(0,0,math.pi),(1.08,1,1),KNIT)
for sx2 in(-.46,.46):
    soft('bedpillow',(bx+sx2,by-.70,.80),(.95,0,sx2*.06),(1.12,1.05,.62),LINEN); soft('bedpillow',(bx+sx2*.98,by-.50,.79),(.80,0,-sx2*.08),(1.05,1,.6),LINEN)
soft('lumbar',(bx,by-.22,.76),(.72,0,.03),(1.25,1.05,.85),RUST)
for x in(6.06,8.94):
    box(x-.27,-2.17,.28,x+.27,-1.75,.5,WAL,.004); box(x-.262,-1.752,.292,x+.262,-1.735,.386,WAL,.003); box(x-.262,-1.752,.394,x+.262,-1.735,.488,WAL,.003); box(x-.28,-2.17,.5,x+.28,-1.73,.52,MAR,.003)
    pipe([(x,-1.95,Z),(x,-1.95,2.2),(x,-1.95,1.42)],.004,BLK); loft([(.02,.02,1.42,0),(.07,.07,1.39,0),(.085,.085,1.31,0),(.07,.07,1.23,0),(.02,.02,1.2,0)],GLOW,(x,-1.95,0),p=2); lamp((x,-1.84,1.3),4)
books(6.0,-1.93,.52,3,10,5); model('potted_plant_04',(8.85,-2.0,.52),0,.8); model('alarm_clock_01',(9.05,-1.85,.52),200)
cushion((bx,.35,.012),(3.5,3.5,.03),.012,RUG,0,wr=.002,seed=4)
cushion((bx,.55,.36),(1.5,.46,.17),.06,BOU,.02,seed=31)
for x in(-.62,.62): 
    for y in(.38,.72): cyl(bx+x,y,.02,.29,.014,BRASS)
model('mid_century_lounge_chair',(9.35,2.25,0),-125,.96); model('side_table_01',(8.55,2.75,0),10,.85); model('ceramic_vase_01',(8.55,2.75,.47),0,.75)
model('potted_plant_01',(5.35,2.75,0),80,1.15)
box(9.95,-.9,.3,10.4,1.3,.72,WAL,.004); 
for k in range(3): box(9.935,-.895+k*.733,.306,9.952,-.171+k*.733,.714,DOOR,.003)
box(9.94,-.91,.72,10.4,1.31,.74,MAR,.003); box(10.36,-.55,1.05,10.39,.95,1.9,SCREEN,.004); books(10.15,1.05,.74,3,80,6); model('brass_vase_01',(10.15,-.72,.74),0,.6)
box(4.802,.3,1.15,4.845,1.9,2.35,WAL,.003); box(4.84,.33,1.18,4.85,1.87,2.32,ART,0)
# ---- bathroom: x 4.8..10.4, y -5.6..-2.4, window on the east side
box(10.4,Y0-.2,0,10.6,-5.0,H,WALL,0); box(10.4,-3.0,0,10.6,-2.2,H,WALL,0); box(10.4,-5.0,0,10.6,-3.0,.7,MAR,.002); 
if not DOLL: box(10.4,-5.0,2.75,10.6,-3.0,H,WALL,0)
for q in((10.44,-5.0,.7,10.5,-4.96,2.75),(10.44,-3.04,.7,10.5,-3.0,2.75),(10.44,-4.02,.7,10.5,-3.98,2.75),(10.44,-5,.7,10.5,-3,.74),(10.44,-5,2.71,10.5,-3,2.75)): box(*q,BLK,.002)
e=D.meshes.new('w2'); e.from_pydata([(10.47,-5,.72),(10.47,-3,.72),(10.47,-3,2.73),(10.47,-5,2.73)],[],[(0,1,2,3)]); e.materials.append(GLASS); link(D.objects.new('w2',e))
box(4.8,Y0,0,10.4,Y0+.015,Z,MAR,0); box(4.8,Y0,0,4.815,-2.4,Z,MAR,0)
box(5.0,Y0+.015,.38,7.7,Y0+.56,.8,WAL,.004)
for k in range(4): box(5.004+k*.675,Y0+.555,.386,5.671+k*.675,Y0+.575,.794,WAL,.003)
box(4.98,Y0+.015,.8,7.72,Y0+.59,.84,MAR,.003)
for x in(5.7,7.0):
    loft([(.15,.12,.0,0),(.215,.165,.05,0),(.235,.18,.13,0),(.228,.173,.133,0),(.2,.148,.06,0),(.1,.08,.022,0),(.02,.02,.02,0)],PORC,(x,Y0+.33,.84),p=2.4)
    pipe([(x,Y0+.1,.84),(x,Y0+.1,1.08),(x,Y0+.15,1.14),(x,Y0+.23,1.12),(x,Y0+.24,1.08)],.011,BRASS); pipe([(x+.1,Y0+.1,.84),(x+.1,Y0+.1,.92),(x+.13,Y0+.1,.93)],.008,BRASS)
    loft([(.46,.62,0,0),(.46,.62,.012,0)],LED,(x,Y0+.02,1.72),p=5).rotation_euler=(math.pi/2,0,math.pi)
    o=loft([(.48,.64,0,0),(.48,.64,.012,0)],MIRROR,(x,Y0+.05,1.72),p=5); o.rotation_euler=(-math.pi/2,0,0)
    lamp((x,Y0+.35,2.4),7)
model('potted_plant_04',(6.35,Y0+.25,.84),0,.9); cyl(6.2,Y0+.22,.84,1.0,.032,mat('amber',(.2,.08,.02),.1)); cyl(6.2,Y0+.22,1.0,1.03,.014,BRASS)
for k in range(3): cushion((5.35,Y0+.32,.9+k*.055) if 0 else (7.45,Y0+.33,.868+k*.052),(.36,.24,.055),.024,TERRY,.004,wr=.004,seed=k)
# bathtub
loft([(.30,.68,0,0),(.33,.74,.04,0),(.38,.83,.35,0),(.42,.89,.585,0),(.415,.885,.6,0),(.385,.85,.598,0),(.35,.80,.5,0),(.31,.72,.2,0),(.27,.62,.13,0),(.05,.1,.12,0)],PORC,(9.45,-4.05,0),p=2.5)
pipe([(8.82,-4.05,0),(8.82,-4.05,.95),(8.9,-4.05,1.05),(9.1,-4.05,1.05),(9.17,-4.05,.98)],.016,BRASS); cyl(8.82,-4.05,0,.02,.05,BRASS); pipe([(8.82,-4.0,.75),(8.82,-3.9,.76)],.01,BRASS)
box(9.02,-3.62,.603,9.88,-3.42,.625,TEAK,.004); books(9.3,-3.52,.625,1,5,8); model('brass_candleholders',(20,20,0)); cyl(9.62,-3.52,.625,.7,.035,PAPER)
model('wooden_stool_01',(8.75,-3.05,0),20); 
for k in range(2): cushion((9.9,-2.62,.0),(.01,.01,.01),.004,TERRY)
model('potted_plant_01',(10.0,-5.2,0),130,1.05)
# toilet
loft([(.15,.2,.1,-.02),(.17,.25,.2,0),(.185,.275,.36,.01),(.187,.278,.4,.01),(.187,.278,.402,.01),(.187,.278,.43,.01),(.18,.27,.44,.01)],PORC,(8.35,Y0+.3,0),p=2.5); box(8.0,Y0,0,8.7,Y0+.03,1.15,MAR,.002); box(8.23,Y0+.03,.95,8.47,Y0+.04,1.09,BRASS,.003)
# shower
def paneX(x,y0,y1,z1):
    e=D.meshes.new('px'); e.from_pydata([(x,y0,.02),(x,y1,.02),(x,y1,z1),(x,y0,z1)],[],[(0,1,2,3)]); e.materials.append(GLASS); link(D.objects.new('px',e))
pane(4.82,6.0,-3.75,.02,2.3); box(4.82,-3.76,2.3,6.0,-3.74,2.32,BRASS,.002); box(5.99,-3.76,0,6.01,-3.74,2.32,BRASS,.002)
box(4.83,-3.73,.0,6.0,-2.42,.012,STONE,.002); box(4.8,-2.415,0,6.0,-2.4,Z,MAR,0)
pipe([(4.82,-3.1,1.05),(4.87,-3.1,1.1),(4.87,-3.1,2.1),(4.95,-3.1,2.22),(5.25,-3.1,2.22)],.011,BRASS); cyl(5.27,-3.1,2.19,2.205,.13,BRASS); box(4.815,-3.2,1.0,4.86,-3.0,1.06,BRASS,.006)
box(6.6,-2.42,1.25,7.4,-2.405,1.262,BRASS,.002); pipe([(6.6,-2.47,1.25),(7.4,-2.47,1.25)],.009,BRASS)
for q in(6.6,7.4): pipe([(q,-2.4,1.25),(q,-2.47,1.25)],.008,BRASS)
cushion((7.0,-2.485,.9),(.52,.05,.74),.02,TERRY,.004,wr=.012,seed=40)
cushion((7.0,-4.55,.012),(1.5,.62,.024),.01,TERRY,0,wr=.002,seed=41)
# ---- terrace
def osofa(x,y,rz,n):
    old=set(D.objects); w=n*.92
    box(-w/2-.1,-.45,.12,w/2+.1,.47,.2,TEAK,.006); box(-w/2-.1,.4,.2,w/2+.1,.47,.62,TEAK,.006)
    for q in(-w/2-.1,w/2+.03): box(q,-.45,.2,q+.07,.4,.5,TEAK,.006)
    for q in(-w/2,w/2): 
        for r2 in(-.38,.38): box(q-.03,r2-.03,-.02,q+.03,r2+.03,.12,BLK)
    for k in range(n): soft('seat',(-w/2+.46+k*.92,-.03,.3),(0,0,math.pi/2*k),(.99,.93,.36),ODR); soft('back',(-w/2+.46+k*.92,.27,.6),(math.pi/2-.2,0,0),(.93,.98,.6),ODR)
    soft('pillow2',(w/2-.3,.05,.65),(math.pi/2-.45,.2,-.3),(1,1,.8),RUST)
    e=link(D.objects.new('os',None))
    for o in [o for o in D.objects if o not in old and o is not e]: o.parent=e
    e.location=(x,y,0); e.rotation_euler=(0,0,math.radians(rz))
osofa(2.6,4.35,180,3) if 0 else osofa(3.55,5.55,-90,2); osofa(1.6,4.3,180,2) if 0 else None
osofa(1.0,5.55,90,2)
model('coffee_table_round_01',(2.28,5.55,-.02),40,.8); model('wooden_bowl_01',(2.3,5.6,.37),0,.9)
model('outdoor_table_chair_set_01',(-3.9,5.6,-.02),0)
def lounger(x,y):
    old=set(D.objects); box(-.34,-1.0,.2,.34,1.0,.25,TEAK,.005)
    for a1 in(-.3,.3):
        for b1 in(-.85,.85): box(a1-.03,b1-.03,-.02,a1+.03,b1+.03,.2,TEAK,.004)
    cushion((0,.32,.31),(.64,1.32,.12),.045,ODR,.012); o=cushion((0,-.68,.52),(.64,.74,.12),.045,ODR,.012,(-.75,0,0)); soft('lumbar',(0,-.62,.66),(-.75,0,0),(.75,.8,.6),RUST)
    e=link(D.objects.new('lg',None))
    for o in [o for o in D.objects if o not in old and o is not e]: o.parent=e
    e.location=(x,y,0); e.rotation_euler=(0,0,.12)
lounger(7.0,5.4); lounger(8.5,5.4); model('side_table_01',(7.75,5.0,-.02),0,.7)
def _planter(x,y,l,sd):
    box(x-l/2,y-.22,-.02,x+l/2,y+.22,.55,BLK,.006); box(x-l/2+.02,y-.2,.5,x+l/2-.02,y+.2,.52,DARK,0); q=random.Random(sd)
    for k in range(int(l/.33)): model('potted_plant_02' if 0 else 'shrub_03',(x-l/2+.2+k*.33,y+q.uniform(-.05,.05),.5),q.uniform(0,360),SHR*q.uniform(.8,1.15),keep=lambda n:True)
SHR=.5
# sea far below; the photographed sky and coast stay above the horizon
SEA=mat('sea',(.007,.03,.043),.4); SEA.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value=.0; t=SEA.node_tree; c=t.nodes.new('ShaderNodeTexCoord'); n=t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=.05; n.inputs['Detail'].default_value=8; u=t.nodes.new('ShaderNodeBump'); u.inputs['Strength'].default_value=.6; u.inputs['Distance'].default_value=3; t.links.new(c.outputs['Object'],n.inputs[0]); t.links.new(n.outputs[0],u.inputs['Height']); t.links.new(u.outputs[0],t.nodes['Principled BSDF'].inputs['Normal'])
if not DOLL: box(-9000,-9000,-116,9000,9000,-115,SEA,0)
else: box(-60,-60,-1.2,60,60,-1,mat('ground',(.1,.085,.07),.9),0)
