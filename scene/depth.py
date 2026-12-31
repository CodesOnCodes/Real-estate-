# Measures how far every surface is from the camera in a room, so the website can move through it in 3D.
# Usage: depth.py -- <apt|apt2> <room> <output.png>    e.g. depth.py -- apt2 living s_living_depth.png
# The PNG holds NEAR/distance as a 16-bit number: red is the high byte, green the low byte, 0 is the horizon.
import sys,os
ARGS=sys.argv[sys.argv.index('--')+1:]; HERE=os.path.dirname(os.path.abspath(__file__))
sys.argv=['x','--','final','p_'+ARGS[1],'32','16','1','.depth_'+ARGS[0]+ARGS[1]+'.png']
exec(open(os.path.join(HERE,ARGS[0]+'.py')).read())
import numpy as np
from PIL import Image as PI
NEAR=.35; os.remove(B+'renders/.depth_'+ARGS[0]+ARGS[1]+'.png')
for ob in D.objects:   # look straight through the glass
    if ob.type=='MESH' and ob.data.materials and all(m and m.name.startswith('glass') for m in ob.data.materials): ob.hide_render=True
m=D.materials.new('dist'); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); c=t.nodes.new('ShaderNodeCameraData'); e=t.nodes.new('ShaderNodeEmission'); u=t.nodes.new('ShaderNodeOutputMaterial')
t.links.new(c.outputs['View Distance'],e.inputs['Strength']); t.links.new(e.outputs[0],u.inputs[0]); S.view_layers[0].material_override=m
S.world=None; W,H=960,480; c=S.cycles; c.samples=1; c.use_denoising=False; c.use_adaptive_sampling=False; c.filter_width=.01; c.sample_clamp_indirect=0; c.max_bounces=0
S.render.resolution_x,S.render.resolution_y=W,H; S.render.image_settings.file_format='OPEN_EXR'; S.render.image_settings.color_depth='32'; f=B+'renders/.d_'+ARGS[0]+ARGS[1]+'.exr'; S.render.filepath=f; bpy.ops.render.render(write_still=True)
i=D.images.load(f); i.colorspace_settings.name='Non-Color'; d=np.array(i.pixels[:]).reshape(H,W,-1)[::-1,:,0]; os.remove(f)
q=np.where((d>.01)&(d<2000),np.clip(NEAR/np.maximum(d,.01),0,1),0); q=np.round(q*65535).astype(int)
PI.fromarray(np.stack([q>>8,q&255,q*0],-1).astype('uint8')).save(B+'renders/'+ARGS[2],optimize=True)
print('DEPTH',ARGS[1],'nearest',round(float(d[d>.01].min()),2),'floor',round(float(d[-1].mean()),3),'sky',round(float((q==0).mean()),3))
