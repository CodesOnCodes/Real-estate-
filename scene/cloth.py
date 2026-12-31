# Simulates stuffed cushions and draped bedding, saves each as a mesh in soft.blend
import bpy,math,sys,os
from mathutils import Vector as V, noise
B=os.path.dirname(os.path.abspath(__file__))+'/'
which=sys.argv[-1]
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; D=bpy.data
def obj(n,vs,fs):
    e=D.meshes.new(n); e.from_pydata(vs,[],fs); o=D.objects.new(n,e); S.collection.objects.link(o); [setattr(p,'use_smooth',True) for p in e.polygons]; return o
def bag(n,w,d,h,nx,ny,press,rounds=.0,seed=0):
    # closed bag: top and bottom sheets joined by a side band of height h
    vs=[];fs=[];idx={}
    nz=max(1,round(h/(w/nx))) if h>.02 else 1
    def add(i,j,k):
        key=(i,j,k)
        if key in idx: return idx[key]
        x=-w/2+w*i/nx; y=-d/2+d*j/ny; z=-h/2+h*k/nz
        z+=.002*noise.noise(V((x*9,y*9,seed+k)))
        idx[key]=len(vs); vs.append((x,y,z)); return idx[key]
    for i in range(nx):
        for j in range(ny):
            fs.append((add(i,j,nz),add(i+1,j,nz),add(i+1,j+1,nz),add(i,j+1,nz))); fs.append((add(i,j,0),add(i,j+1,0),add(i+1,j+1,0),add(i+1,j,0)))
    for k in range(nz):
        for i in range(nx): fs.append((add(i,0,k),add(i+1,0,k),add(i+1,0,k+1),add(i,0,k+1))); fs.append((add(i,ny,k),add(i,ny,k+1),add(i+1,ny,k+1),add(i+1,ny,k)))
        for j in range(ny): fs.append((add(0,j,k),add(0,j,k+1),add(0,j+1,k+1),add(0,j+1,k))); fs.append((add(nx,j,k),add(nx,j+1,k),add(nx,j+1,k+1),add(nx,j,k+1)))
    o=obj(n,vs,fs); m=o.modifiers.new('c','CLOTH'); s=m.settings; s.quality=6; s.mass=.25; s.use_pressure=True; s.uniform_pressure_force=press; s.tension_stiffness=s.compression_stiffness=25; s.shear_stiffness=8; s.bending_stiffness=.25; s.air_damping=3; s.effector_weights.gravity=0; s.shrink_min=-.06
    return o
def bake(o,fr):
    o.modifiers['c'].point_cache.frame_end=fr; S.frame_end=fr
    for f in range(1,fr+1): S.frame_set(f)
    me=D.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); n=o.name; D.objects.remove(o); r=D.objects.new(n,me); S.collection.objects.link(r)
    for p in me.polygons: p.use_smooth=True
    c=[v.co for v in me.vertices]; print('SOFT',n,[round(max(q[i] for q in c)-min(q[i] for q in c),2) for i in range(3)],[round(min(q[i] for q in c),2) for i in range(3)],flush=True); return r
if which=='bags':
    for a in(('pillow',.52,.52,.0,40,40,5,1),('pillow2',.48,.48,.0,38,38,3.5,2),('bedpillow',.74,.5,.0,48,34,4.5,3),('lumbar',.7,.32,0,46,22,5,4),('seat',.92,.9,.17,42,41,2.2,5),('back',.92,.46,.2,42,22,2.2,6),('ottoman',.9,.9,.3,40,40,1.6,7)):
        n,w,d,h,nx,ny,p,s=a; bake(bag(n,w,d,h if h else .012,nx,ny,p,seed=s),28)
else:
    # mattress 1.9 x 2.05, top at z=.58; duvet falls over it, throw falls on the duvet
    def coll(o,t=.012): m=o.modifiers.new('k','COLLISION'); o.collision.thickness_outer=t; o.collision.cloth_friction=25
    bpy.ops.mesh.primitive_cube_add(size=1,location=(0,0,.34)); k=bpy.context.object; k.name='x'; k.scale=(1.9,2.05,.48); b=k.modifiers.new('b','BEVEL'); b.width=.06; b.segments=4; coll(k)
    bpy.ops.mesh.primitive_plane_add(size=9,location=(0,0,.05)); coll(bpy.context.object)
    def sheet(n,w,d,y,z,nx,rot=0,st=.6,mass=.3):
        ny=round(nx*d/w); c,s=math.cos(rot),math.sin(rot); vs=[]
        for i in range(nx+1):
            for j in range(ny+1):
                x=-w/2+w*i/nx; q=-d/2+d*j/ny; vs.append((x*c-q*s,x*s+q*c+y,z+.03*noise.noise(V((x*2.2,q*2.2,nx)))))
        o=obj(n,vs,[(i*(ny+1)+j,(i+1)*(ny+1)+j,(i+1)*(ny+1)+j+1,i*(ny+1)+j+1) for i in range(nx) for j in range(ny)])
        m=o.modifiers.new('c','CLOTH'); t=m.settings; t.quality=7; t.mass=mass; t.tension_stiffness=t.compression_stiffness=20; t.bending_stiffness=st; t.air_damping=2; m.collision_settings.collision_quality=3; m.collision_settings.distance_min=.012; m.collision_settings.use_self_collision=True; m.collision_settings.self_distance_min=.01; return o
    q=sheet('duvet',2.62,1.75,-.28,.66,92,st=1.2); r=bake(q,42); coll(r,.01)
    q=sheet('throw',2.3,.72,-.62,.8,110,.06,st=.25,mass=.2); bake(q,42)
for o in list(D.objects):
    if o.name in('x','Plane'): D.objects.remove(o)
    else: o.modifiers.clear()
bpy.ops.wm.save_as_mainfile(filepath=B+f'soft_{which}.blend')
