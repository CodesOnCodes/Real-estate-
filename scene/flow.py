# Measures how far everything is from the camera in each film frame, so the website can draw the movement between frames.
# Usage: flow.py -- <flight|evening|tower>     writes renders/flow_<name>.npz
import sys,os
os.environ['BARE']='1'   # leave out the forest: it moves with the hills it stands on, and this is far quicker
WHICH=sys.argv[sys.argv.index('--')+1]; HERE=os.path.dirname(os.path.abspath(__file__))
if WHICH=='tower': sys.argv=['x','--','0','0','1','1440','810','1','']; exec(open(os.path.join(HERE,'tower.py')).read()); N,LOOP=FR,True
else: sys.argv=['x','--',WHICH,'0','0','0','1600','900','1','']; exec(open(os.path.join(HERE,'film.py')).read()); N,LOOP=COUNT,False
import numpy as np,time; T0=time.time()
C=S.camera.data; W,H=256,144; T0=time.time()
m=D.materials.new('dist'); m.use_nodes=True; m.cycles.emission_sampling='NONE'; t=m.node_tree; t.nodes.clear(); c=t.nodes.new('ShaderNodeCameraData'); e=t.nodes.new('ShaderNodeEmission'); u=t.nodes.new('ShaderNodeOutputMaterial')
t.links.new(c.outputs['View Distance'],e.inputs['Strength']); t.links.new(e.outputs[0],u.inputs[0]); S.view_layers[0].material_override=m; S.world=None
c=S.cycles; c.samples=1; c.use_denoising=False; c.use_adaptive_sampling=False; c.filter_width=.01; c.sample_clamp_indirect=0; c.max_bounces=0
S.render.resolution_x,S.render.resolution_y=W,H; S.render.image_settings.file_format='OPEN_EXR'; S.render.image_settings.color_depth='32'; tmp=B+f'renders/.fl_{WHICH}.exr'; S.render.filepath=tmp
out=[]; cam=[]
for f in range(N):
    aim(f); M=o.matrix_world; cam.append([round(x,3) for x in M.translation]+[round(-x,5) for x in M.col[2][:3]])
    bpy.ops.render.render(write_still=True); i=D.images.load(tmp); i.colorspace_settings.name='Non-Color'; d=np.array(i.pixels[:]).reshape(H,W,-1)[::-1,:,0]; D.images.remove(i)
    out.append(np.where((d>.01)&(d<29000),d,1e6).astype('float32'))
    if f<2: print('VIEW',round(time.time()-T0,1),flush=True)
os.remove(tmp); np.savez_compressed(B+f'renders/flow_{WHICH}.npz',d=np.stack(out),cam=np.array(cam),lens=C.lens); print('FLOW',WHICH,len(out))
