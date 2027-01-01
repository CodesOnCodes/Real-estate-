import os
# The place around the tower: a crescent bay with a lagoon pool, palms, cabanas, overwater villas, yachts, hillside villas and islands.
# Run by tower.py, which has already made the materials and helpers used here. +y is the sea, the tower stands at 0,0.
def cyl(x,y,z0,z1,r,m,v=16):   # plain mesh: much faster than Blender's operator when there are thousands of objects
    c=[(math.cos(2*math.pi*i/v)*r,math.sin(2*math.pi*i/v)*r) for i in range(v)]; e=D.meshes.new('cy'); e.from_pydata([(x+a,y+b_,z) for z in(z0,z1) for a,b_ in c],[],[(i,(i+1)%v,(i+1)%v+v,i+v) for i in range(v)]+[tuple(range(v))[::-1],tuple(range(v,2*v))]); e.materials.append(m); [setattr(p,'use_smooth',len(p.vertices)==4) for p in e.polygons]; return link(D.objects.new('cy',e))
import time; T0=time.time()
def tick(n): print('BUILD',n,round(time.time()-T0,1),flush=True)
smooth=lambda v,a,b:(lambda t:t*t*(3-2*t))(max(0,min(1,(v-a)/(b-a))))
nz=lambda x,y,s,k=0:noise.noise(V((x*s,y*s,k)))
def shore(x): return 60+7*math.sin(x*.011+.6)+4*math.sin(x*.031)+2*math.sin(x*.07+2)+230*smooth(abs(x+40),190,900)+40*nz(x,0,.004,4)*smooth(abs(x),150,400)
def hgt(x,y):
    d=shore(x)-y
    if d<30: h=-2.7+d*.09 if d>-40 else -6.3
    else: h=min(0,(d-30)*.05)
    if d<60: return h
    r=max(0,-y-230)/1000; m=(smooth(r,0,2.3)*760*(.10+.42*noise.ridged_multi_fractal(V((x*.00075+3,y*.00075,2)),1.05,2.1,6,.95,1.7))+smooth(r,0,.5)*(34+46*nz(x,y,.0045,9)+14*nz(x,y,.013,2))) if r else 0
    s=smooth(abs(x),330,1000)*smooth(d,60,330)*(95+130*nz(x,y,.0035,7)+40*nz(x,y,.011,3)) 
    return h+max(0,m)+max(0,s)
# ---- land
def axis(n,far,near): return sorted({round(math.copysign(abs(u)**2.1*far+abs(u)*near,u),2) for u in[i/n for i in range(-n,n+1)]})
xs=axis(240,3600,500); ys=[y for y in axis(300,3700,500) if y<330]
vs=[(x,y,hgt(x,y)) for x in xs for y in ys]; n=len(ys); e=D.meshes.new('land'); e.from_pydata(vs,[],[(i*n+j,(i+1)*n+j,(i+1)*n+j+1,i*n+j+1) for i in range(len(xs)-1) for j in range(n-1)]); [setattr(p,'use_smooth',True) for p in e.polygons]
WARMHAZE=(.70,.74,.80)
def HZ(m,k=1/14000): return hazed(m,k,WARMHAZE)
SAND=HZ(mat('sand',rough=.6,tex='coast_sand_01',scale=21,mul=(2.1,1.95,1.7),bump=.25,sat=.55)); GRASS=HZ(mat('grass',rough=.6,tex='leafy_grass',scale=5,mul=(.42,.62,.2),bump=.6,sat=1))
FAR=mat('far',(.03,.07,.015),.75); t=FAR.node_tree; N=t.nodes.new; L=t.links.new; p=t.nodes['Principled BSDF']; c=N('ShaderNodeTexCoord')   # unbroken tropical canopy on the slopes
q=N('ShaderNodeTexNoise'); q.inputs['Scale'].default_value=.035; q.inputs['Detail'].default_value=8; r=N('ShaderNodeValToRGB'); el=r.color_ramp.elements; el[0].position=.32; el[0].color=(.010,.030,.006,1); el[1].position=.68; el[1].color=(.05,.105,.018,1); L(c.outputs['Object'],q.inputs[0]); L(q.outputs[0],r.inputs[0]); L(r.outputs[0],p.inputs['Base Color'])
v=N('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=.10; p.inputs['Specular IOR Level'].default_value=.05; u=N('ShaderNodeBump'); u.invert=True; u.inputs['Strength'].default_value=1; u.inputs['Distance'].default_value=3.2; L(c.outputs['Object'],v.inputs['Vector']); L(v.outputs[0],u.inputs['Height']); L(u.outputs[0],p.inputs['Normal']); HZ(FAR)
for m in(SAND,GRASS,FAR): e.materials.append(m)
for p in e.polygons:
    x,y,_=p.center; d=shore(x)-y; p.material_index=0 if d<33+4*nz(x,y,.06) else (1 if y>-150 and abs(x)<300 else 2)
link(D.objects.new('land',e))
tick('sea:')
# ---- sea: white shallows, turquoise lagoon, reefs, deep blue
SEA=mat('sea',(.012,.075,.095),.07); t=SEA.node_tree; N=t.nodes.new; c=N('ShaderNodeTexCoord'); p=t.nodes['Principled BSDF']; L=t.links.new; prev=None
for sc,dist,st in((.03,1.5,.45),(.2,.33,.5),(1.3,.05,.35)):
    q=N('ShaderNodeTexNoise'); q.inputs['Scale'].default_value=sc; q.inputs['Detail'].default_value=5; u=N('ShaderNodeBump'); u.inputs['Strength'].default_value=st; u.inputs['Distance'].default_value=dist; L(c.outputs['Object'],q.inputs[0]); L(q.outputs[0],u.inputs['Height'])
    if prev: L(prev.outputs[0],u.inputs['Normal'])
    prev=u
L(prev.outputs[0],p.inputs['Normal'])
vc=N('ShaderNodeVertexColor'); vc.layer_name='dep'; q=N('ShaderNodeTexNoise'); q.inputs['Scale'].default_value=.028; q.inputs['Detail'].default_value=7; q.inputs['Roughness'].default_value=.62; L(c.outputs['Object'],q.inputs[0]); r=N('ShaderNodeMapRange'); r.inputs[1].default_value=.52; r.inputs[2].default_value=.64; L(q.outputs[0],r.inputs[0])
k=N('ShaderNodeMath'); k.operation='MULTIPLY'; L(r.outputs[0],k.inputs[0]); L(vc.outputs[1],k.inputs[1]); x_=N('ShaderNodeMix'); x_.data_type='RGBA'; L(k.outputs[0],x_.inputs[0]); L(vc.outputs[0],x_.inputs[6]); x_.inputs[7].default_value=(.012,.13,.13,1); L(x_.outputs[2],p.inputs['Base Color']); HZ(SEA)
DEP=[(0,(.62,.74,.62)),(9,(.36,.66,.58)),(28,(.12,.52,.50)),(75,(.035,.37,.40)),(160,(.014,.22,.28)),(330,(.008,.10,.16)),(700,(.006,.055,.10))]
def depcol(k):
    k=max(0,k)
    for (a,ca),(b_,cb) in zip(DEP,DEP[1:]):
        if k<b_: f=(k-a)/(b_-a); return[ca[i]*(1-f)+cb[i]*f for i in range(3)]
    return DEP[-1][1]
def seamesh(name,vs,fs,dep):
    e=D.meshes.new(name); e.from_pydata(vs,[],fs); at=e.color_attributes.new('dep','FLOAT_COLOR','POINT')
    for i,k in enumerate(dep): at.data[i].color=(*depcol(k),smooth(k,18,50)*(1-smooth(k,150,320))*.75)
    e.materials.append(SEA); return link(D.objects.new(name,e))
off=[-6,0,2,4.5,8,13,20,29,40,55,75,100,130,165,210,270,340,430,560,760,1100,1700,2600,4500,9000]; m2=len(off)
seamesh('sea',[(x,shore(x)-8+k,-1.75) for x in xs for k in off],[(i*m2+j,(i+1)*m2+j,(i+1)*m2+j+1,i*m2+j+1) for i in range(len(xs)-1) for j in range(m2-1)],[k*(1+.35*nz(x,k,.012,6)) for x in xs for k in off])
seamesh('deep',[(-22000,1000,-1.8),(22000,1000,-1.8),(22000,22000,-1.8),(-22000,22000,-1.8)],[(0,1,2,3)],[900]*4)
for a,b_ in((-22000,-4050),(4050,22000)): seamesh('deep',[(a,-20000,-1.8),(b_,-20000,-1.8),(b_,1000,-1.8),(a,1000,-1.8)],[(0,1,2,3)],[900]*4)
FOAM=mat('foam',(.9,.92,.9),.6); t=FOAM.node_tree; N=t.nodes.new; L=t.links.new; q=N('ShaderNodeTexNoise'); q.inputs['Scale'].default_value=.5; q.inputs['Detail'].default_value=9; c=N('ShaderNodeTexCoord'); L(c.outputs['Object'],q.inputs[0]); r=N('ShaderNodeMapRange'); r.inputs[1].default_value=.47; r.inputs[2].default_value=.62; L(q.outputs[0],r.inputs[0]); L(r.outputs[0],t.nodes['Principled BSDF'].inputs['Alpha'])
for k0,k1,ph in((-1.2,1.7,0),(6,7.6,2)):   # lapping edge and one small wave
    v=[]; X=[-900+i*4 for i in range(451)]
    for x in X: w=1.6*math.sin(x*.05+ph)+2*nz(x,0,.03,ph)+(18*nz(x,0,.01,ph) if k0>99 else 0); v+=[(x,shore(x)-8+k0+w,-1.72),(x,shore(x)-8+k1+w*1.2,-1.72)]
    e=D.meshes.new('foam'); e.from_pydata(v,[],[(2*i,2*i+2,2*i+3,2*i+1) for i in range(450)]); e.materials.append(FOAM); link(D.objects.new('foam',e))
tick('one obj')
# ---- one object made of many parts, so it can be placed many times
def group(fn):
    old=set(D.objects); fn(); bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); vs=[];fs=[];mi=[];ms=[];sm=[]
    for o in[o for o in D.objects if o not in old]:
        if o.type in('MESH','CURVE'):
            e=o.evaluated_get(dg); me=e.to_mesh(); k=len(vs); vs+=[o.matrix_world@v.co for v in me.vertices]
            for p in me.polygons:
                m=o.data.materials[min(p.material_index,len(o.data.materials)-1)]
                if m not in ms: ms.append(m)
                fs.append([k+i for i in p.vertices]); mi.append(ms.index(m)); sm.append(p.use_smooth)
            e.to_mesh_clear()
        D.objects.remove(o)
    e=D.meshes.new('g'); e.from_pydata(vs,[],fs); [e.materials.append(m) for m in ms]; e.polygons.foreach_set('material_index',mi); e.polygons.foreach_set('use_smooth',sm); return e
def put(me,x,y,z,rz=0,s=1,sz=None):
    o=link(D.objects.new('i',me)); o.location=(x,y,z); o.rotation_euler=(0,0,rz); o.scale=(s,s,sz or s); return o
def leafmat(n,a,b_,rough=.45,tr=.25):   # leaves: colour differs from plant to plant, light glows through
    m=mat(n,a,rough); t=m.node_tree; N=t.nodes.new; L=t.links.new; p=t.nodes['Principled BSDF']; i=N('ShaderNodeObjectInfo'); r=N('ShaderNodeValToRGB'); r.color_ramp.elements[0].color=(*a,1); r.color_ramp.elements[1].color=(*b_,1); L(i.outputs['Random'],r.inputs[0]); L(r.outputs[0],p.inputs['Base Color'])
    tl=N('ShaderNodeBsdfTranslucent'); L(r.outputs[0],tl.inputs[0]); s=N('ShaderNodeMixShader'); s.inputs[0].default_value=tr; L(p.outputs[0],s.inputs[1]); L(tl.outputs[0],s.inputs[2]); L(s.outputs[0],t.nodes['Material Output'].inputs[0]); return m
PALM=leafmat('palm',(.055,.12,.022),(.13,.19,.035)); BARK=mat('bark',(.27,.21,.15),.85); TEAK_=mat('teakx',rough=.4,tex='oak_veneer_01',scale=2,mul=(.8,.62,.45)); CLOTH=mat('cloth',(.86,.83,.77),.85); THATCH=mat('thatch',(.30,.22,.13),.95); t=THATCH.node_tree; q=t.nodes.new('ShaderNodeTexNoise'); q.inputs['Scale'].default_value=9; q.inputs['Detail'].default_value=6; k=t.nodes.new('ShaderNodeValToRGB'); k.color_ramp.elements[0].position=.3; k.color_ramp.elements[0].color=(.13,.085,.045,1); k.color_ramp.elements[1].position=.7; k.color_ramp.elements[1].color=(.42,.31,.18,1); c=t.nodes.new('ShaderNodeTexCoord'); u=t.nodes.new('ShaderNodeMapping'); u.inputs['Scale'].default_value=(1,1,.18); t.links.new(c.outputs['Object'],u.inputs[0]); t.links.new(u.outputs[0],q.inputs[0]); t.links.new(q.outputs[0],k.inputs[0]); t.links.new(k.outputs[0],t.nodes['Principled BSDF'].inputs['Base Color']); b=t.nodes.new('ShaderNodeBump'); b.inputs['Distance'].default_value=.15; t.links.new(q.outputs[0],b.inputs['Height']); t.links.new(b.outputs[0],t.nodes['Principled BSDF'].inputs['Normal'])
DARKG=mat('darkg',(.02,.03,.035),.06)
def palm(seed):
    R=random.Random(seed); H_=R.uniform(9,13.5); lean=R.uniform(.6,2.6); vs=[];fs=[];mi=[]; n=9
    ax=lambda f:V((lean*f*f,.25*math.sin(f*4+seed),H_*f)); 
    for j in range(23):
        f=j/22; c=ax(f); rr=(.24-.1*f)*(1+.09*(j%2))+.16*max(0,1-f*9)
        for k in range(n): a=2*math.pi*k/n; vs.append((c.x+rr*math.cos(a),c.y+rr*math.sin(a),c.z))
    for j in range(22):
        for k in range(n): fs.append((j*n+k,j*n+(k+1)%n,(j+1)*n+(k+1)%n,(j+1)*n+k)); mi.append(0)
    top=ax(1)
    for k in range(27):
        a=k*2.39996+R.uniform(-.2,.2); el=1.15-1.75*(k/26)+R.uniform(-.12,.12); Lr=R.uniform(3.9,5.1); P_=[]; pos=V(top); 
        for i in range(17): P_.append(V(pos)); d=V((math.cos(a)*math.cos(el),math.sin(a)*math.cos(el),math.sin(el))); pos=pos+d*(Lr/16); el-=.055+.05*(i/16)
        side=V((-math.sin(a),math.cos(a),0)); tw=R.uniform(-.3,.3)
        for i in range(1,17):
            tan=(P_[i]-P_[i-1]).normalized(); up=side.cross(tan); 
            for h in(0,.5):
                b0=P_[i-1].lerp(P_[i],h); f=(i-1+h)/16; ln=(1.15*math.sin(math.pi*min(1,f*.86+.13))**.7)*R.uniform(.85,1.1)
                for sg in(-1,1):
                    o_=(side*sg*.80+tan*.55+up*(.18+tw*sg)-V((0,0,.38))).normalized(); w_=tan*.062; m1=b0+o_*ln*.5; tip=b0+o_*ln-V((0,0,.2*ln)); q=len(vs); vs+=[b0-w_*.6,b0+w_*.6,m1+w_,m1-w_,tip]; fs+=[(q,q+1,q+2,q+3),(q+3,q+2,q+4)]; mi+=[1,1]
        for i in range(16): q=len(vs); w_=side*(.05*(1-i/17)); vs+=[P_[i]-w_,P_[i]+w_,P_[i+1]+w_,P_[i+1]-w_]; fs.append((q,q+1,q+2,q+3)); mi.append(1)
    e=D.meshes.new('palm'); e.from_pydata(vs,[],fs); e.materials.append(BARK); e.materials.append(PALM); e.polygons.foreach_set('material_index',mi); return e
PALMS=[palm(s) for s in(1,2,3,4,5)]
def bush(seed,cols,n=900,rx=1,rz=.75):
    R=random.Random(seed); vs=[];fs=[];mi=[]
    for i in range(n):
        a=R.uniform(0,6.283); z=R.uniform(-.1,1); r=math.sqrt(max(0,1-z*z))*(.86+.2*R.random()); c=V((rx*r*math.cos(a),rx*r*math.sin(a),z*rz)); u_=V((R.gauss(0,1),R.gauss(0,1),R.gauss(0,1))).normalized(); w_=u_.cross(V((R.gauss(0,1),R.gauss(0,1),R.gauss(0,1)))).normalized(); s=R.uniform(.05,.1); q=len(vs); vs+=[c-u_*s*1.5,c+w_*s*.8,c+u_*s*1.5,c-w_*s*.8]; fs.append((q,q+1,q+2,q+3)); mi.append(0 if R.random()<cols[1] else 1)
    e=D.meshes.new('bush'); e.from_pydata(vs,[],fs); e.materials.append(LEAF); e.materials.append(cols[0]); e.polygons.foreach_set('material_index',mi); return e
LEAF=leafmat('leaf',(.035,.085,.02),(.08,.13,.03)); PINK=leafmat('pink',(.62,.05,.22),(.75,.12,.35),.6,.3); BLOOM=leafmat('bloom',(.85,.8,.72),(.85,.72,.62),.6,.3)
BUSH=[bush(1,(PINK,.42)),bush(2,(BLOOM,.62)),bush(3,(LEAF,1)),bush(4,(PINK,.55),1200,1.5,.7),bush(5,(LEAF,1),1300,1.4,.6)]
tick('pool te')
# ---- pool terrace
def blob(cx,cy,rx,ry,p,n=140,wob=0,ph=0): return [(cx+rx*math.copysign(abs(math.cos(t))**(2/p),math.cos(t))*(1+wob*math.sin(3*t+ph)),cy+ry*math.copysign(abs(math.sin(t))**(2/p),math.sin(t))*(1+wob*math.sin(2*t+1+ph))) for t in[2*math.pi*i/n for i in range(n)]]
TRAV=mat('trav',rough=.45,tex='rectangular_paving',scale=5,mul=(1.75,1.62,1.42),sat=.4)
slab(blob(0,6,70,41,2.7),-.9,.06,TRAV)
POOL=mat('pool',(.10,.60,.62),.02); t=POOL.node_tree; q=t.nodes.new('ShaderNodeTexNoise'); q.inputs['Scale'].default_value=.9; u=t.nodes.new('ShaderNodeBump'); u.inputs['Strength'].default_value=.22; u.inputs['Distance'].default_value=.08; c=t.nodes.new('ShaderNodeTexCoord'); t.links.new(c.outputs['Object'],q.inputs[0]); t.links.new(q.outputs[0],u.inputs['Height']); t.links.new(u.outputs[0],t.nodes['Principled BSDF'].inputs['Normal'])
POOL.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=(.10,.75,.75,1); POOLGLOW=POOL.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']; POOLGLOW.default_value=.08
def pool(cx,cy,rx,ry,p=2.4,wob=.1,ph=0): slab(blob(cx,cy,rx+.8,ry+.8,p,wob=wob,ph=ph),.0,.2,WHITE,bev=.04); slab(blob(cx,cy,rx,ry,p,wob=wob,ph=ph),.1,.215,POOL)
pool(-4,34,46,8.2,2.3,.13); pool(44,17,9,7,2.2,.08,1); pool(-47,14,8.5,10,2.2,.1,2)
for cx,cy,r_ in((-24,34.5,3.1),(14,33.2,3.6),(33,36,2.2)):   # planted islands in the lagoon
    slab(blob(cx,cy,r_,r_*.8,2),.1,.42,WHITE,bev=.05); slab(blob(cx,cy,r_-.3,r_*.8-.3,2),.3,.47,GRASS); put(PALMS[int(cx)%5],cx,cy,.4,cx,.8); [put(BUSH[k%4],cx+1.4*math.cos(k*2.1),cy+1.1*math.sin(k*2.1),.45,k,.8) for k in range(3)]
LAMP=emit('lampx',(1,.66,.34),14); FIRE=emit('fire',(1,.42,.12),30)
def bed_():
    box(-.36,-1,.22,.36,1,.32,TEAK_,0); box(-.34,-.98,.32,.34,.35,.45,CLOTH,.03); o=box(-.34,0,0,.34,.72,.13,CLOTH,.03); o.location=(0,.33,.33); o.rotation_euler=(.62,0,0)
BED=group(bed_)
def para_():
    cyl(0,0,0,2.7,.04,TEAK_,8); loft([(1.75,1.75,2.3,0),(1.15,1.15,2.62,0),(.05,.05,2.95,0)],CLOTH,(0,0,0),p=2,n=10,cap=False); loft([(1.75,1.75,2.12,0),(1.75,1.75,2.3,0)],CLOTH,(0,0,0),p=2,n=10,cap=False)
PARA=group(para_)
def palapa_():
    cyl(0,0,0,2.6,.09,BARK,8); loft([(2.1,2.1,2.0,0),(2.0,2.0,2.25,0),(1.1,1.1,2.95,0),(.06,.06,3.6,0)],THATCH,(0,0,0),p=2,n=16,cap=False)
PALAPA=group(palapa_)
def cabana_():
    for x in(-1.7,1.7):
        for y in(-1.5,1.5): box(x-.06,y-.06,0,x+.06,y+.06,2.7,TEAK_,0); [box(x-(.34 if x>0 else -.06)+j*.09,y-.05-.03*(j%2),.05,x-(.34 if x>0 else -.06)+j*.09+.08,y+.05+.03*(j%2),2.65,CLOTH,0) for j in range(4)]
    box(-1.9,-1.7,2.68,1.9,1.7,2.78,TEAK_,0); loft([(1.9,1.7,2.78,0),(1.2,1.0,3.05,0),(.2,.2,3.25,0)],CLOTH,(0,0,0),p=6,n=24); box(-1.35,-1.1,.12,1.35,1.1,.42,TEAK_,.02); box(-1.3,-1.05,.42,1.3,1.05,.62,CLOTH,.06)
    for x in(-.8,0,.8): o=box(-.32,-.1,0,.32,.1,.42,CLOTH,.06); o.location=(x,-.8,.62); o.rotation_euler=(-.25,0,0)
    box(-.07,-.07,2.35,.07,.07,2.55,LAMP,0)
CAB=group(cabana_)
def bollard_(): box(-.05,-.05,0,.05,.05,.6,BRZ,0); box(-.06,-.06,.6,.06,.06,.72,LAMP,0)
BOL=group(bollard_)
R=random.Random(21)
for k in range(12):   # cabanas and loungers round the lagoon
    x=-48+k*8.0; put(CAB,x,44.2-abs(x+4)**2*.0009*2,.06,math.pi+R.uniform(-.05,.05))
for k in range(10):
    x=-38+k*7.6
    if abs(x-14)>3: put(PARA,x+.4,24.4,.06); put(BED,x-.7,24.2,.06,math.pi+.06); put(BED,x+1.4,24.2,.06,math.pi-.06)
beachz=lambda x,y:hgt(x,y)
for row,dy in enumerate((22,17,12.4)):   # thatched shades along the sand
    for k in range(-14,15):
        x=k*8.2+row*2.7-6+R.uniform(-.5,.5); y=shore(x)-dy-R.uniform(-.4,.4)
        if abs(x-62)<6 or y<45: continue
        z=beachz(x,y); put(PALAPA,x,y,z,R.random()*6,R.uniform(.92,1.08)); put(BED,x-1.2,y+.5,z,math.pi+.1); put(BED,x+1.2,y+.5,z,math.pi-.1)
for k in range(64): t_=2*math.pi*k/64; put(BOL,67.5*math.copysign(abs(math.cos(t_))**.74,math.cos(t_)),6+39*math.copysign(abs(math.sin(t_))**.74,math.sin(t_)),.06)
for x,y in((-56,30),(52,33),(24,43.5)): cyl(x,y,.06,.5,1.0,TRAV,28); cyl(x,y,.5,.56,.62,FIRE,20); [put(BED,x+2.6*math.cos(a),y+2.6*math.sin(a),.06,a+math.pi/2,.8) for a in(0,1.57,3.14,4.71)]
tick('arrival:')
q=random.Random(3)
for cx,cy,rx,ry in((-27,8,6,13),(27,2,5,12),(-46,-10,9,8),(45,-9,10,8),(-22,-17,8,5),(22,-17,8,5),(-60,4,4,7),(58,-2,3,6),(-4,24.6,0,0)):   # lawns and planting beds on the terrace
    if not rx: continue
    slab(blob(cx,cy,rx+.35,ry+.35,2.3,wob=.06,ph=cx),.0,.3,WHITE,bev=.04); slab(blob(cx,cy,rx,ry,2.3,wob=.06,ph=cx),.2,.34,GRASS)
    for k in range(int(rx*ry*.26)): a=q.uniform(0,6.283); f=q.uniform(.62,.92); put(BUSH[q.randrange(5)],cx+rx*f*math.cos(a),cy+ry*f*math.sin(a),.3,a,q.uniform(.55,1.05))
    for k in range(3 if rx>4.5 else 2): a=k*2.2+cx; put(PALMS[q.randrange(5)],cx+rx*.5*math.cos(a),cy+ry*.55*math.sin(a),.3,a,q.uniform(.7,.95))
# arrival: a palm avenue and a round fountain behind the tower
road=lambda x:-72-14*math.sin(x*.006)
def ribbon(fx,w,z,m,x0=-900,x1=900,st=6):
    X=list(range(x0,x1+1,st)); v=[]
    for x in X: v+=[(x,fx(x)-w/2,hgt(x,fx(x))+z),(x,fx(x)+w/2,hgt(x,fx(x))+z)]
    e=D.meshes.new('r'); e.from_pydata(v,[],[(2*i,2*i+2,2*i+3,2*i+1) for i in range(len(X)-1)]); e.materials.append(m); link(D.objects.new('r',e))
ASPH=HZ(mat('asph',rough=.5,tex='concrete_wall_008',scale=6,mul=(.55,.51,.46))); ribbon(road,11,.12,TRAV); ribbon(road,7,.17,ASPH)
box(-6,-72,-.3,6,-30,.1,TRAV,0); slab(blob(0,-50,17,14,2),-.3,.12,TRAV); pool(0,-50,7,6,2,0); cyl(0,-50,.1,1.1,1.6,WHITE); cyl(0,-50,1.0,1.06,1.45,POOL)
for k in range(-13,14):
    for s in(-1,1): x=k*14+R.uniform(-.6,.6); (abs(x)>9 or s<0) and put(PALMS[(k+s)%5],x,road(x)+s*7.4,0,R.random()*6,R.uniform(.95,1.15))
for k in range(7):
    for s in(-1,1): abs(-33-k*6+50)>13 and put(PALMS[k%5],s*8,-33-k*6,.05,R.random()*6,1)
tick('jetty')
# ---- jetty and overwater villas
def jetty(pts,w=2.4):
    for a,b_ in zip(pts,pts[1:]):
        a,b_=V(a),V(b_); d=b_-a; l=d.length; o=box(-w/2,0,-.12,w/2,l+w*.3,.12,TEAK_,0); o.location=(a.x,a.y,.75); o.rotation_euler=(0,0,-math.atan2(d.x,d.y))
        for k in range(int(l/6)+1):
            for s in(-1,1): p_=a+d*(k*6/l)+V((d.y,-d.x))*(s*(w/2-.12)/l); cyl(p_.x,p_.y,-5,.7,.13,BARK,8)
            if k%2: p_=a+d*(k*6/l)+V((d.y,-d.x))*((w/2-.1)/l); put(BOL,p_.x,p_.y,.87)
def villa_():
    box(-7,-6,-.15,7,7.5,.1,TEAK_,0); [cyl(x,y,-6,-.1,.16,BARK,8) for x in(-6,0,6) for y in(-5,1,6.5)]
    box(-5,-5,.1,5,2,3.0,GLASSV,0); box(-5.05,-5.05,.1,-1.5,-4.9,3.0,WHITE,0); [box(x-.1,y-.1,.1,x+.1,y+.1,3.1,TEAK_,0) for x in(-5,-1.7,1.7,5) for y in(-5,2,4.4)]; box(-4.6,-4.7,2.85,4.6,1.7,2.9,warm[1],0); box(-1.6,-3.6,.1,1.6,-1.2,.7,CLOTH,.1)
    loft([(7.0,6.6,2.85,-.6),(6.9,6.5,3.15,-.6),(4.3,3.9,5.3,-.6),(1.2,.8,7.4,-.6),(.2,.1,7.8,-.6)],THATCH,(0,0,0),p=5,n=40)
    box(2.4,3.6,-.1,6.6,7.0,.16,WHITE,0); box(2.6,3.8,0,6.4,6.8,.19,POOL,0); [put_(BED,x,5.8) for x in(-4.6,-3.4)]
def put_(me,x,y): o=link(D.objects.new('i',me)); o.location=(x,y,.1); o.rotation_euler=(0,0,math.pi)
GLASSV=mat('glassv',(.10,.085,.07),.05)
OVW=group(villa_)
J0=(62,shore(62)-12); J=[J0,(70,100),(86,128),(112,152),(146,170),(184,182),(222,188),(258,186)]; jetty(J)
SPOTS=[(96,161,.5),(121,181,.35),(149,197,.2),(180,208,.1),(212,214,0),(245,215,-.1),(172,152,math.pi+.2),(209,160,math.pi),(246,158,math.pi-.1),(286,190,-1.45)]
for x,y,a in SPOTS:
    q=min(((V(p1).lerp(V(p2),t_/10)) for p1,p2 in zip(J,J[1:]) for t_ in range(11)),key=lambda p:(p-V((x,y))).length); jetty([tuple(q),(x,y)],1.6); put(OVW,x,y,.85,-a if a<2 else -a)
tick('yachts')
# ---- yachts and sailing boats
HULL=mat('hull',(.86,.86,.85),.12,coat=.6); NAVY=mat('navy',(.012,.022,.045),.12,coat=.6)
def plan(l,b_,x0=0,sq=.55,n=26):   # deck outline: square stern, long pointed bow along +x
    top=[(x0+l*(i/n),b_/2*(sq+(1-sq)*min(1,i/n*3))*(1-max(0,(i/n-.42)/.58)**2.4)) for i in range(n+1)]; return top+[(x,-y) for x,y in top[::-1][1:]]
def layer(a,z0,b_,z1,m):
    n=len(a); e=D.meshes.new('l'); e.from_pydata([(x,y,z0) for x,y in a]+[(x,y,z1) for x,y in b_],[],[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]+[tuple(range(n,2*n))]); e.materials.append(m); return link(D.objects.new('l',e))
def yacht_(hm):
    layer(plan(50,8.2,1,.7),-2,plan(54,10.4,0,.8),1.7,hm); layer(plan(54,10.4,0,.8),1.7,plan(58,10.8,0,.85),4.4,hm); layer(plan(57,10.3,.3,.85),4.41,plan(57,10.3,.3,.85),4.46,TEAK_)
    box(8,-5.36,2.5,40,5.36,3.2,DARKG,0)
    for l,b_,x,z,h in((37,8.6,8,4.46,2.7),(28,7.6,10,7.3,2.6),(15,6,14,10.0,2.3)):
        layer(plan(l,b_,x,.9),z,plan(l-1.2,b_-.3,x,.9),z+h,HULL); q_=plan(l+.05,b_+.08,x-.02,.9); layer(q_,z+.85,plan(l-.6,b_-.05,x-.02,.9),z+h-.55,DARKG); layer(plan(l+4.5,b_+1.5,x-4,.92),z+h,plan(l+4.5,b_+1.5,x-4,.92),z+h+.22,HULL); layer(plan(l+4.2,b_+1.2,x-3.9,.92),z+h+.22,plan(l+4.2,b_+1.2,x-3.9,.92),z+h+.25,TEAK_)
        box(x-3.6,-b_/2+.3,z+h-.05,x+l*.5,b_/2-.3,z+h-.02,warm[1],0)
    box(18,-1.7,12.5,23,1.7,13.3,HULL,.1); cyl(20,0,13.3,17.5,.12,HULL,8); [cyl(19,y,13.3,14.4,.6,HULL,16) for y in(-1.2,1.2)]; box(2,-1.7,4.5,5.4,1.7,4.62,POOL,0)
YA=group(lambda:yacht_(HULL)); YB=group(lambda:yacht_(NAVY))
def sail_():
    layer(plan(12.5,2.8,.5,.7),-.6,plan(14,3.6,0,.75),1.1,HULL); layer(plan(13.8,3.4,.05,.75),1.1,plan(13.8,3.4,.05,.75),1.14,TEAK_); box(3.5,-1.1,1.1,8,1.1,1.7,HULL,.1); cyl(7.6,0,1,19,.08,HULL,8)
    for pts in(((7.4,0,2.4),(.8,.5,2.6),(7.5,0,18.6)),((7.9,0,17),(13.6,0,1.6),(8.2,.9,2.4))):
        e=D.meshes.new('s'); a,b_,c_=map(V,pts); vs=[];fs=[]; M=10
        for i in range(M+1):
            for j in range(M+1-i): u_,v_=i/M,j/M; p_=a*(1-u_-v_)+b_*u_+c_*v_; p_.y+=2.6*u_*(1-u_)*(1-v_)*1.2; vs.append(p_)
        ix_=lambda i,j:sum(M+1-k for k in range(i))+j
        for i in range(M):
            for j in range(M-i):
                fs.append((ix_(i,j),ix_(i+1,j),ix_(i,j+1)))
                if j<M-i-1: fs.append((ix_(i+1,j),ix_(i+1,j+1),ix_(i,j+1)))
        e.from_pydata(vs,[],fs); [setattr(p,'use_smooth',True) for p in e.polygons]; e.materials.append(CLOTH); link(D.objects.new('s',e))
SAIL=group(sail_)
for me,x,y,a,s in((YA,-165,205,.35,1),(YB,330,420,2.7,1.15),(YA,-90,690,.2,1.2),(YB,-620,560,-.4,1),(SAIL,30,330,.9,1),(SAIL,-140,520,2.2,1.05),(SAIL,210,560,.3,1),(SAIL,470,760,1.4,1.1),(SAIL,-420,860,2.6,1),(SAIL,120,1150,.7,1.2),(SAIL,-900,1300,.2,1.2),(YA,900,1500,2.9,1.2),(SAIL,-30,1900,1,1.3)): put(me,x,y,-1.75,a,s)
tick('hillsid')
# ---- hillside and shoreline villas
def house_(v):
    w,d=(15,9) if v else (11,10)
    box(-w,-d*.6,-9,w,d*1.3,0,TRAV,0); box(-w*.8,-d*.5,0,w*.55,d*.35,3.3,WHITE,0); box(-w*.78,d*.1,.1,w*.53,d*.37,3.1,GLASSV,0); box(-w*.7,-d*.3,3.0,w*.5,d*.3,3.06,warm[0],0); box(-w*.95,-d*.6,3.3,w*.7,d*.62,3.65,WHITE,0)
    if v: box(-w*.55,-d*.5,3.65,w*.25,d*.2,6.8,WHITE,0); box(-w*.53,d*.0,3.8,w*.23,d*.22,6.6,GLASSV,0); box(-w*.7,-d*.55,6.8,w*.4,d*.45,7.1,WHITE,0)
    [box(-w*.8+k*w*.19,d*.36,0,-w*.8+k*w*.19+.14,d*.42,3.3,TEAK_,0) for k in range(8)]
    box(-w*.55,d*.78,0,w*.45,d*1.24,.16,WHITE,0); box(-w*.52,d*.81,.05,w*.42,d*1.21,.2,POOL,0); [box(x,d*.66,.1,x+.7,d*.66+1.9,.4,CLOTH,.05) for x in(w*.55,w*.65,w*.75)]
HOUSE=[group(lambda:house_(0)),group(lambda:house_(1))]; HS=[]; R=random.Random(8); tries=0
while len(HS)<44 and tries<6000:
    tries+=1; x=R.uniform(-900,900); y=R.uniform(-520,190); z=hgt(x,y); d=shore(x)-y
    if d<55 or z>150 or math.hypot(x/115,(y-0)/95)<1 or abs(y-road(x))<26 or any(math.hypot(x-a,y-b_)<52 for a,b_,*_ in HS): continue
    if y>-170 and abs(x)<300 and R.random()<.5: continue
    gx=hgt(x+8,y)-hgt(x-8,y); gy=hgt(x,y+8)-hgt(x,y-8)
    if math.hypot(gx,gy)>10: continue
    HS.append((x,y,z)); a=math.atan2(gx*.5,1.6-gy*.2)*.6; put(HOUSE[R.random()<.6],x,y,z+max(0,math.hypot(gx,gy)*.45)+.5,a,R.uniform(.85,1.1))
tick('trees')
# ---- trees: scanned species, simplified and instanced, with palms by the water
def master(i,ratio,sc):
    old=set(D.objects); bpy.ops.import_scene.gltf(filepath=A+f'm/{i}/model.gltf'); o=[o for o in D.objects if o not in old and o.type=='MESH'][0]; m=o.modifiers.new('d','DECIMATE'); m.ratio=ratio; me=D.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    me.transform(o.matrix_world); [D.objects.remove(q) for q in list(D.objects) if q not in old]; return me,sc
def cached(i,r,s):
    f=B+f'tree_{i}.blend'
    if not os.path.exists(f): me,_=master(i,r,s); me.name='tree_'+i; D.libraries.write(f,{me},fake_user=True); return me,s
    with D.libraries.load(f) as (a,t): t.meshes=[m for m in a.meshes if m.startswith('tree_')][:1]
    return t.meshes[0],s
MS=[cached('island_tree_01',.10,2.6),cached('island_tree_02',.14,3.0),cached('tree_small_02',.08,2.3)]
for me,_ in MS:   # richer, more varied greens than the scans
    for m in me.materials:
        t=m.node_tree; p=t.nodes.get('Principled BSDF') if t else None; l=p and p.inputs['Base Color'].links
        if l:
            src=l[0].from_socket; i=t.nodes.new('ShaderNodeObjectInfo'); k=t.nodes.new('ShaderNodeValToRGB'); k.color_ramp.elements[0].color=(.62,.98,.50,1); k.color_ramp.elements[1].color=(1.15,1.45,.62,1); x_=t.nodes.new('ShaderNodeMix'); x_.data_type='RGBA'; x_.blend_type='MULTIPLY'; x_.inputs[0].default_value=1
            t.links.new(i.outputs['Random'],k.inputs[0]); t.links.new(src,x_.inputs[6]); t.links.new(k.outputs[0],x_.inputs[7]); t.links.new(x_.outputs[2],p.inputs['Base Color'])
def tree(x,y,s,q,z=None):
    me,b=MS[q.randrange(3)]; s*=b*q.uniform(.75,1.3); turn=q.uniform(0,6.3); tall=s*q.uniform(.9,1.15)
    if not os.environ.get('BARE'): put(me,x,y,(hgt(x,y) if z is None else z)-.1,turn,s,tall)
q=random.Random(5)
free=lambda x,y,r=17:not any(abs(x-a)<r and abs(y-b_)<r+(9 if y>b_ else 0) for a,b_,_ in HS)
for k in range(900):   # palms: thick along the beach, scattered in the gardens
    x=q.gauss(0,190); d=q.uniform(27,62) if k<560 else q.uniform(30,150); y=shore(x)-d
    if math.hypot(x/73,(y-6)/43)<1 or abs(y-road(x))<9 or (abs(x)<10 and y<0) or not free(x,y,14) or (abs(x-62)<5 and y>40): continue
    put(PALMS[q.randrange(5)],x,y,hgt(x,y)-.1,q.random()*6.3,q.uniform(.75,1.25)); 
    for _ in range(2): put(BUSH[q.randrange(5)],x+q.gauss(0,2.4),y+q.gauss(0,2.4),hgt(x,y)-.1,q.random()*6,q.uniform(.7,1.5))
for k in range(150):   # planting that wraps the terrace
    t_=2*math.pi*k/150; x,y=72*math.copysign(abs(math.cos(t_))**.74,math.cos(t_))*q.uniform(.99,1.06),6+43*math.copysign(abs(math.sin(t_))**.74,math.sin(t_))*q.uniform(.99,1.05)
    if abs(x)<9 and y<0: continue
    put(BUSH[q.randrange(5)],x,y,-.05,q.random()*6,q.uniform(1,1.7)); (k%4==0 and y<40) and put(PALMS[q.randrange(5)],x,y,-.1,q.random()*6.3,q.uniform(.8,1.1))
for x,y in((-60,38),(-34,43),(-16,44),(4,44.6),(27,43),(47,39),(60,30),(-62,4),(62,2),(-30,26.4),(-6,26.6),(25,26)): put(PALMS[q.randrange(5)],x,y,.05,q.random()*6.3,q.uniform(.8,1)); put(BUSH[q.randrange(4)],x+.6,y-.4,.05,0,.9)
n=0
while n<26000:
    a=n/26000; x=q.uniform(-820,820) if a<.7 else q.uniform(-1700,1700); y=q.uniform(-560,250) if a<.7 else -300-1100*q.random()
    d=shore(x)-y
    if d<52 or math.hypot(x/88,(y-2)/66)<1 or abs(y-road(x))<11 or (abs(x)<21 and -72<y<0) or (abs(x)<230 and y>-68 and nz(x,y,.02,2)<.12) or not free(x,y): n+=.2; continue
    tree(x,y,1.1,q); n+=1
tick('islands')
# ---- islands across the bay
for ix_,iy_,ir,ih in((-560,1050,150,60),(640,1500,240,110),(-1500,2300,420,240),(120,2900,330,150),(1900,2700,520,300),(-170,1450,60,16)):
    M=72; K=16; vs=[(ix_,iy_,hh) for hh in(ih,)]; ring=lambda a,f:ir*f*(1+.22*nz(math.cos(a),math.sin(a),1.6,ix_)+.1*nz(math.cos(a),math.sin(a),4,iy_))
    vs=[];
    for j in range(K+1):
        f=j/K*1.25
        for i in range(M): a=2*math.pi*i/M; r_=ring(a,f); x,y=ix_+r_*math.cos(a),iy_+r_*math.sin(a)*.75; z=-3+3.4*smooth(1.14-f,0,.2)+ih*max(0,1-f*1.12)**1.15*(.8+.4*nz(x,y,1.6/ir,2)+.1*nz(x,y,6/ir,5)); vs.append((x,y,z))
    e=D.meshes.new('isl'); e.from_pydata(vs,[],[(j*M+i,(j+1)*M+i,(j+1)*M+(i+1)%M,j*M+(i+1)%M) for j in range(K) for i in range(M)]); e.materials.append(SAND); e.materials.append(FAR); [setattr(p,'use_smooth',True) for p in e.polygons]
    for p in e.polygons: p.material_index=1 if p.index//M<int(K*.68) else 0
    link(D.objects.new('isl',e)); 
    for _ in range(int(260+ir*4)):
        a=q.uniform(0,6.283); f=math.sqrt(q.random())*.86; r_=ring(a,f); x,y=ix_+r_*math.cos(a),iy_+r_*math.sin(a)*.75; z=-3+3.4*smooth(1.14-f,0,.2)+ih*max(0,1-f*1.12)**1.15*(.8+.4*nz(x,y,1.6/ir,2)+.1*nz(x,y,6/ir,5)); (put(PALMS[q.randrange(5)],x,y,z,q.random()*6,q.uniform(1,1.4)) if f>.7 else tree(x,y,1.4,q,z))
    rr=[1.0,1.12,1.3,1.6,2.1,2.8]; seamesh('lag',[(ix_+ring(2*math.pi*i/M,g)*math.cos(2*math.pi*i/M),iy_+ring(2*math.pi*i/M,g)*.75*math.sin(2*math.pi*i/M),-1.73+.002*(1-g)) for g in rr for i in range(M)],[(j*M+i,(j+1)*M+i,(j+1)*M+(i+1)%M,j*M+(i+1)%M) for j in range(5) for i in range(M)],[k for k in(4,16,50,120,300,700) for i in range(M)])
# distance haze on every leaf, whatever its material looks like
def veil(m,k=1/14000):
    t=m.node_tree; o=t.nodes['Material Output'] if 'Material Output' in t.nodes else next(n for n in t.nodes if n.type=='OUTPUT_MATERIAL'); src=o.inputs[0].links[0].from_socket; N=t.nodes.new; L=t.links.new; c=N('ShaderNodeCameraData'); a=N('ShaderNodeMath'); a.operation='MULTIPLY'; a.inputs[1].default_value=-k; x=N('ShaderNodeMath'); x.operation='EXPONENT'; y=N('ShaderNodeMath'); y.operation='SUBTRACT'; y.inputs[0].default_value=1
    e=N('ShaderNodeEmission'); e.label='haze'; e.inputs[0].default_value=(*WARMHAZE,1); e.inputs[1].default_value=.42; s_=N('ShaderNodeMixShader'); L(c.outputs['View Distance'],a.inputs[0]); L(a.outputs[0],x.inputs[0]); L(x.outputs[0],y.inputs[1]); L(y.outputs[0],s_.inputs[0]); L(src,s_.inputs[1]); L(e.outputs[0],s_.inputs[2]); L(s_.outputs[0],o.inputs[0])
for m in{m for me,_ in MS for m in me.materials}|{PALM,LEAF}: veil(m)
# lights that only come on after sunset
NIGHT=[]
def glow(x,y,z,w,c=(1,.62,.32)): l=D.lights.new('n','POINT'); l.energy=0; l.color=c; l.shadow_soft_size=.4; o=link(D.objects.new('n',l)); o.location=(x,y,z); o.hide_render=True; NIGHT.append((o,w))
for k in range(20): t_=2*math.pi*k/20; glow(63*math.cos(t_),6+36*math.sin(t_),1.2,900)
for k in range(-5,6): glow(k*26-3,shore(k*26)-34,1.4,1300)
for k in range(5): glow(0,-34-k*9,1.5,500)
for x,y,_ in SPOTS: glow(x,y,2.4,260); glow(x,y,-.4,500,(.2,.9,.9))
for x,y,z in HS: glow(x,y+16,z+4,1500)
for m in D.materials:   # haze tints the view, it is not a lamp
    if m.node_tree and any(n.label=='haze' for n in m.node_tree.nodes): m.cycles.emission_sampling='NONE'
tick('done')
