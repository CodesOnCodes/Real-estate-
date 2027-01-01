# What you see from a home's windows: the resort all the way round, without the tower itself.
# Usage: outside.py -- <penthouse|shoreline> <width> <samples>     writes renders/view_<home>.exr
import sys,os
HOME,WD,SP=sys.argv[sys.argv.index('--')+1:][:3]; HERE=os.path.dirname(os.path.abspath(__file__))
sys.argv=['x','--','0','0','1',WD,str(int(WD)//2),SP,'']; exec(open(os.path.join(HERE,'tower.py')).read())
for ob in TOWER:
    if not(ob.type=='LIGHT' and ob.data.type=='SUN') and ob.type!='CAMERA': ob.hide_render=True
floor,eye,sky,turn,sun,power,tint=dict(penthouse=(34,(1.5,1.5,1.6),'lighthouse_top',0,(.62,-1,-.62),5,(1,.86,.68)),shoreline=(12,(1.5,2,1.6),'kloppenheim_06_puresky',-100,(-.55,-1,-.30),3.6,(1,.70,.44)))[HOME]
w=D.worlds.new('v'); S.world=w; w.use_nodes=True; t=w.node_tree; N=t.nodes.new; e=N('ShaderNodeTexEnvironment'); e.image=D.images.load(A+f'h/{sky}.hdr'); m=N('ShaderNodeMapping'); c=N('ShaderNodeTexCoord'); m.inputs['Rotation'].default_value=(0,0,math.radians(turn)); b=t.nodes['Background']
t.links.new(c.outputs['Generated'],m.inputs[0]); t.links.new(m.outputs[0],e.inputs[0]); t.links.new(e.outputs[0],b.inputs[0]); lp=N('ShaderNodeLightPath'); r=N('ShaderNodeMapRange'); r.inputs['To Min'].default_value=1.5; r.inputs['To Max'].default_value=.9; t.links.new(lp.outputs['Is Camera Ray'],r.inputs[0]); t.links.new(r.outputs[0],b.inputs[1])
if HOME=='penthouse':   # this sky photo has a lighthouse and a coast on its right: past 55 degrees, mirror the clean side instead
    def M(op,x,y=None):
        n=N('ShaderNodeMath'); n.operation=op
        for i,v_ in enumerate((x,y)):
            if v_ is None: continue
            if isinstance(v_,(int,float)): n.inputs[i].default_value=v_
            else: t.links.new(v_,n.inputs[i])
        return n.outputs[0]
    p=N('ShaderNodeSeparateXYZ'); t.links.new(c.outputs['Generated'],p.inputs[0]); X,Y,Z=p.outputs; fold=math.radians(55); az=M('ARCTAN2',X,Y); az=M('SUBTRACT',fold,M('ABSOLUTE',M('SUBTRACT',az,fold))); r_=M('SQRT',M('ADD',M('MULTIPLY',X,X),M('MULTIPLY',Y,Y)))
    k=N('ShaderNodeCombineXYZ'); t.links.new(M('MULTIPLY',r_,M('SINE',az)),k.inputs[0]); t.links.new(M('MULTIPLY',r_,M('COSINE',az)),k.inputs[1]); t.links.new(Z,k.inputs[2]); t.links.new(k.outputs[0],m.inputs[0])
SUN=[ob for ob in D.objects if ob.type=='LIGHT' and ob.data.type=='SUN'][0]; SUN.data.energy=power; SUN.data.color=tint; SUN.rotation_euler=V(sun).to_track_quat('-Z','Y').to_euler()
if HOME=='penthouse':
    for q in D.materials:
        for n in(q.node_tree.nodes if q.node_tree else ()):
            if n.label=='haze': n.inputs[0].default_value=(.62,.78,.95,1); n.inputs[1].default_value=.7
o=S.camera; C.type='PANO'; C.panorama_type='EQUIRECTANGULAR'; C.clip_end=60000; o.location=(eye[0],eye[1],BASE+floor*FH+eye[2]); o.rotation_euler=(math.pi/2,0,0)
S.render.image_settings.file_format='OPEN_EXR'; S.render.image_settings.color_depth='16'; S.render.filepath=B+f'renders/view_{HOME}.exr'; bpy.ops.render.render(write_still=True)
S.render.image_settings.file_format='PNG'; S.view_settings.exposure=.6; D.images['Render Result'].save_render(B+f'renders/view_{HOME}.png')
