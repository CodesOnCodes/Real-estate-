import bpy,math,sys,random,os
from mathutils import Vector as V, noise
B=os.path.dirname(os.path.abspath(__file__))+'/'; A=B+'assets/'
random.seed(4)
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; D=bpy.data
def link(o): S.collection.objects.link(o); return o
def mat(n,col=(.8,.8,.8),rough=.5,metal=0,tex=None,scale=1,mul=None,bump=0,rot=0,coat=0,sat=1):
    m=D.materials.new(n); m.use_nodes=True; t=m.node_tree; b=t.nodes['Principled BSDF']; N=t.nodes.new; L=t.links.new
    b.inputs['Base Color'].default_value=(*col,1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal; b.inputs['Coat Weight'].default_value=coat
    if tex:
        c=N('ShaderNodeTexCoord'); p=N('ShaderNodeMapping'); p.inputs['Scale'].default_value=(1/scale,)*3; p.inputs['Rotation'].default_value=rot if rot else (0,0,0); L(c.outputs['Object'],p.inputs[0])
        def im(f,cs):
            i=N('ShaderNodeTexImage'); i.image=D.images.load(A+f't/{tex}/{f}.jpg',check_existing=True); i.image.colorspace_settings.name=cs; i.projection='BOX'; i.projection_blend=.1; L(p.outputs[0],i.inputs[0]); return i.outputs[0]
        d=im('Diffuse','sRGB'); h=N('ShaderNodeHueSaturation'); h.inputs['Saturation'].default_value=sat; L(d,h.inputs['Color']); o=h.outputs[0]
        if mul:
            x=N('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.inputs[0].default_value=1; L(o,x.inputs[6]); x.inputs[7].default_value=(*mul,1); o=x.outputs[2]
        L(o,b.inputs['Base Color'])
        if os.path.exists(A+f't/{tex}/Rough.jpg'):
            q=N('ShaderNodeMath'); q.operation='MULTIPLY'; q.inputs[1].default_value=rough*2; L(im('Rough','Non-Color'),q.inputs[0]); L(q.outputs[0],b.inputs['Roughness'])
        if bump:
            u=N('ShaderNodeBump'); u.inputs['Strength'].default_value=bump; u.inputs['Distance'].default_value=.004; L(d,u.inputs['Height']); L(u.outputs[0],b.inputs['Normal'])
    return m
def marble(n,base,vein):
    m=mat(n,rough=.13); t=m.node_tree; N=t.nodes.new; L=t.links.new; b=t.nodes['Principled BSDF']
    c=N('ShaderNodeTexCoord'); f=N('ShaderNodeTexNoise'); f.inputs['Scale'].default_value=1.1; f.inputs['Detail'].default_value=9; f.inputs['Distortion'].default_value=1.4; L(c.outputs['Object'],f.inputs['Vector'])
    r=N('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.44; e[0].color=(*base,1); e[1].position=.56; e[1].color=(*base,1)
    for p,k in((.485,.8),(.5,0),(.512,.75)): z=e.new(p); z.color=(*[vein[i]*(1-k)+base[i]*k for i in range(3)],1)
    L(f.outputs[0],r.inputs[0]); L(r.outputs[0],b.inputs['Base Color']); return m
def emit(n,c,s):
    m=D.materials.new(n); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); e=t.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(*c,1); e.inputs[1].default_value=s; o=t.nodes.new('ShaderNodeOutputMaterial'); t.links.new(e.outputs[0],o.inputs[0]); return m
def thin(n,tint,gl,trans=0):
    m=D.materials.new(n); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); N=t.nodes.new; L=t.links.new
    x=N('ShaderNodeMixShader'); p=N('ShaderNodeBsdfTransparent'); p.inputs[0].default_value=(*tint,1)
    if trans: g=N('ShaderNodeBsdfTranslucent'); g.inputs[0].default_value=(.9,.87,.82,1); x.inputs[0].default_value=trans
    else:
        g=N('ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value=.0; f=N('ShaderNodeLayerWeight'); f.inputs[0].default_value=.12; k=N('ShaderNodeMath'); k.operation='MULTIPLY_ADD'; k.inputs[1].default_value=.55; k.inputs[2].default_value=.035; L(f.outputs['Facing'],k.inputs[0]); L(k.outputs[0],x.inputs[0])
    L(p.outputs[0],x.inputs[1]); L(g.outputs[0],x.inputs[2]); o=N('ShaderNodeOutputMaterial'); L(x.outputs[0],o.inputs[0]); return m
WALL=mat('wall',(.8,.785,.755),.8); CEIL=mat('ceil',(.82,.81,.79),.85)
FLOOR=mat('floor',rough=.27,tex='herringbone_parquet',scale=2.2,bump=.25,mul=(1.45,1.36,1.24),sat=.62)
WAL=mat('walnut',rough=.3,tex='european_walnut_veneer_04',scale=1.2,mul=(.56,.46,.37),bump=.15,rot=(0,math.pi/2,0))
STONE=mat('terr',rough=.4,tex='plastered_wall_04',scale=3,mul=(1.4,1.33,1.22))
RUG=mat('rug',rough=.5,tex='curly_teddy_natural',scale=.55,mul=(.78,.74,.69),bump=1,sat=.6)
BOU=mat('boucle',rough=.5,tex='curly_teddy_natural',scale=.33,mul=(.93,.91,.88),bump=.8,sat=.55)
WOOL=mat('wool',rough=.5,tex='poly_wool_herringbone',scale=.4,bump=.4,mul=(.75,.62,.5))
RUST=mat('rust',rough=.5,tex='poly_wool_herringbone',scale=.3,bump=.5,mul=(1.1,.42,.2))
MAR=marble('marble',(.83,.81,.78),(.25,.21,.17)); BLK=mat('blk',(.015,.014,.013),.35,.6); BRASS=mat('brass',(.75,.53,.27),.25,1); DARK=mat('dark',(.03,.027,.025),.45)
GLASS=thin('glass',(.97,.985,.98),1.45); SHEER=thin('sheer',(1,1,1),0,.62)
LED=emit('led',(1,.72,.42),9); SPOT=emit('spot',(1,.8,.58),25)
def box(x0,y0,z0,x1,y1,z1,m,bev=.003,n='b'):
    v=[(x,y,z) for x in(x0,x1) for y in(y0,y1) for z in(z0,z1)]
    e=D.meshes.new(n); e.from_pydata(v,[],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]); o=link(D.objects.new(n,e)); e.materials.append(m)
    if bev: b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=3; b.harden_normals=False
    return o
def cushion(c,s,r,m,puff=.03,rot=(0,0,0),wr=.008,seed=0,pinch=0):
    n=26; vs=[];fs=[];idx={}; s=V(s)/2
    def add(p):
        k=tuple(round(q,5) for q in p)
        if k not in idx:
            q=V([p[i]*s[i] for i in range(3)]); inn=V([max(-s[i]+r,min(s[i]-r,q[i])) for i in range(3)]); d=q-inn
            if d.length>0: q=inn+d.normalized()*r
            u,v,w=p; ax=min(range(3),key=lambda i:s[i]); o=[i for i in range(3) if i!=ax]; f=(1-p[o[0]]**2)*(1-p[o[1]]**2)
            q[ax]+=p[ax]*puff*(f**.6)
            if pinch: q[ax]*=1-pinch*(max(abs(p[o[0]]),abs(p[o[1]]))**6)
            q+=V((1,1,1))*0+ (d.normalized() if d.length else V((0,0,1)))*wr*noise.noise(q*5+V((seed*7.3,0,seed)))
            idx[k]=len(vs); vs.append(q)
        return idx[k]
    for ax in range(3):
        for sg in(-1,1):
            for i in range(n):
                for j in range(n):
                    def P(i,j):
                        p=[0,0,0]; p[ax]=sg; p[(ax+1)%3]=-1+2*i/n; p[(ax+2)%3]=-1+2*j/n; return add(p)
                    f=[P(i,j),P(i+1,j),P(i+1,j+1),P(i,j+1)]; fs.append(f if sg>0 else f[::-1])
    e=D.meshes.new('cush'); e.from_pydata(vs,[],fs); e.materials.append(m); [setattr(p,'use_smooth',True) for p in e.polygons]
    o=link(D.objects.new('cush',e)); o.location=c; o.rotation_euler=rot; q=o.modifiers.new('s','SUBSURF'); q.levels=q.render_levels=1; return o
def model(i,loc,rz=0,sc=1,keep=None):
    old=set(D.objects); bpy.ops.import_scene.gltf(filepath=A+f'm/{i}/model.gltf'); new=[o for o in D.objects if o not in old]
    e=link(D.objects.new(i,None))
    for o in new:
        if not o.parent: o.parent=e
    if keep: 
        for o in new:
            if o.type=='MESH' and not keep(o.name): o.hide_render=True
    e.location=loc; e.rotation_euler=(0,0,math.radians(rz)); e.scale=(sc,)*3; return e

def soft(name,loc,rot=(0,0,0),sc=(1,1,1),m=None,_c={}):
    if name not in _c:
        with D.libraries.load(B+'soft_'+('bed' if name in('duvet','throw') else 'bags')+'.blend') as (f,t): t.meshes=list(f.meshes); t.objects=[name]
        _c[name]=t.objects[0].data
    e=_c[name].copy(); e.materials.clear(); e.materials.append(m); o=link(D.objects.new(name,e)); o.location=loc; o.rotation_euler=rot; o.scale=sc; q=o.modifiers.new('s','SUBSURF'); q.levels=q.render_levels=1; return o
def pipe(pts,r,m,cyc=False):
    c=D.curves.new('p','CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=5; c.use_fill_caps=True; p=c.splines.new('BEZIER'); p.bezier_points.add(len(pts)-1)
    for b,q in zip(p.bezier_points,pts): b.co=q; b.handle_left_type=b.handle_right_type='AUTO'
    c.materials.append(m); return link(D.objects.new('p',c))
def cyl(x,y,z0,z1,r,m,v=48):
    bpy.ops.mesh.primitive_cylinder_add(vertices=v,radius=r,depth=z1-z0,location=(x,y,(z0+z1)/2)); o=bpy.context.object; o.data.materials.append(m); b=o.modifiers.new('b','BEVEL'); b.width=min(.004,r/4); b.segments=2; b.limit_method='ANGLE'; bpy.ops.object.shade_auto_smooth(); return o
def loft(loops,m,loc,rz=0,p=2.6,n=72,cap=True):
    # loops: (half width, half depth, z, y shift); superellipse sections joined into one skin
    vs=[];fs=[]
    for a,b,z,dy in loops:
        for k in range(n):
            t=2*math.pi*k/n; c,s=math.cos(t),math.sin(t); vs.append((a*math.copysign(abs(c)**(2/p),c),dy+b*math.copysign(abs(s)**(2/p),s),z))
    for i in range(len(loops)-1):
        for k in range(n): fs.append((i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k))
    if cap: fs+= [tuple(range(n))[::-1],tuple(range((len(loops)-1)*n,len(loops)*n))]
    e=D.meshes.new('loft'); e.from_pydata(vs,[],fs); e.materials.append(m); [setattr(q,'use_smooth',len(q.vertices)==4) for q in e.polygons]; o=link(D.objects.new('loft',e)); o.location=loc; o.rotation_euler=(0,0,math.radians(rz)); return o
def lamp(loc,e,c=(1,.77,.52),r=.06):
    l=D.lights.new('p','POINT'); l.energy=e; l.color=c; l.shadow_soft_size=r; o=link(D.objects.new('p',l)); o.location=loc
PAPER=mat('paper',(.8,.76,.68),.9)
def pane(x0,x1,y,z0,z1):
    e=D.meshes.new('pane'); e.from_pydata([(x0,y,z0),(x1,y,z0),(x1,y,z1),(x0,y,z1)],[],[(0,1,2,3)]); e.materials.append(GLASS); link(D.objects.new('pane',e))
def curtain(x0,x1,y,m,amp=.055,w=.15,ph=0):
    n=int((x1-x0)/w*14); vs=[];fs=[]
    for i in range(n+1):
        for j in range(13):
            z=.012+(Z-.03)*j/12; t=i/14*2*math.pi+ph; k=1-.25*j/12
            vs.append((x0+(x1-x0)*i/n+.02*math.sin(t*2)*k,y+amp*k*math.sin(t)+.02*noise.noise(V((i*.05,j*.2,ph))),z))
    for i in range(n):
        for j in range(12): q=i*13+j; fs.append((q,q+13,q+14,q+1))
    e=D.meshes.new('cur'); e.from_pydata(vs,[],fs); e.materials.append(m); [setattr(p,'use_smooth',True) for p in e.polygons]; link(D.objects.new('cur',e))
def books(x,y,z,n,rz=0,seed=1):
    q=random.Random(seed); cs=[mat('bk%d%d'%(seed,i),c,.6) for i,c in enumerate(((.5,.46,.4),(.16,.1,.07),(.75,.72,.66),(.35,.13,.06),(.06,.08,.1)))]
    for i in range(n):
        w,d,h=.3-.02*i+q.uniform(-.01,.01),.22-.015*i,q.uniform(.022,.04); a=math.radians(rz+q.uniform(-7,7))
        for dx,dz,mm,ww,hh in((0,0,cs[(i+seed)%5],w,h),(.006,.003,PAPER,w-.004,h-.006)):
            o=box(-ww/2,-d/2+(.004 if dx else 0),0,ww/2,d/2+(.0015 if dx else 0),hh,mm,.0015); o.location=(x+dx*0,y,z+dz); o.rotation_euler=(0,0,a)
        z+=h
    return z
