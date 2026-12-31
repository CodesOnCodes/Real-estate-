# Re-renders only the part of a finished 360 room picture that shows the outside, now looking onto the resort (renders/view_*.exr),
# and blends it into the room picture. Usage: window.py -- <apt|apt2> <room> <samples> [width]     reads renders/old/<room>.png, writes renders/<room>.png
import sys,os,shutil
KIT,ROOM,SP,*more=sys.argv[sys.argv.index('--')+1:]; WD=int(more[0]) if more else 5120; HERE=os.path.dirname(os.path.abspath(__file__)); pre='s_' if KIT=='apt2' else ''; tmp=f'.w_{KIT}{ROOM}.png'
sys.argv=['x','--','final','p_'+ROOM,'32','16','1',tmp]; exec(open(os.path.join(HERE,KIT+'.py')).read())
import numpy as np
from PIL import Image as PI, ImageFilter as IF
d=np.asarray(PI.open(B+f'renders/{pre}{ROOM}_depth.png')).astype(int); far=(d[...,0]*256+d[...,1])<.35/45*65535   # further than 45 m is outside
print('OUTSIDE',round(float(far.mean()),4))
if far.sum()<30: shutil.copy(B+f'renders/old/{pre}{ROOM}.png',B+f'renders/{pre}{ROOM}.png'); raise SystemExit
for ob in list(D.objects):
    if ob.type=='MESH' and any(m and m.name=='sea' for m in ob.data.materials): ob.visible_camera=False   # out of sight, but still shading the light from below
# eyes see the resort; light and reflections still come from the sky, so the room itself does not change
t=S.world.node_tree; N=t.nodes.new; L=t.links.new; out_=next(n for n in t.nodes if n.type=='OUTPUT_WORLD'); was=out_.inputs[0].links[0].from_socket
e=N('ShaderNodeTexEnvironment'); e.image=D.images.load(B+f"renders/view_{'penthouse' if KIT=='apt' else 'shoreline'}.exr"); m=N('ShaderNodeMapping'); c=N('ShaderNodeTexCoord'); m.inputs['Rotation'].default_value=(0,0,-math.pi/2); b=N('ShaderNodeBackground'); b.inputs[1].default_value=dict(apt=.62,apt2=.46)[KIT]
lp=N('ShaderNodeLightPath'); mx=N('ShaderNodeMixShader'); L(c.outputs['Generated'],m.inputs[0]); L(m.outputs[0],e.inputs[0]); L(e.outputs[0],b.inputs[0]); L(lp.outputs['Is Camera Ray'],mx.inputs[0]); L(was,mx.inputs[1]); L(b.outputs[0],mx.inputs[2]); L(mx.outputs[0],out_.inputs[0])
h,w=far.shape; HT=WD//2; mask=PI.fromarray((far*255).astype('uint8')).filter(IF.MaxFilter(5)); ys,xs=np.nonzero(np.asarray(mask)); y0,y1,x0,x1=max(0,ys.min()-6),min(h,ys.max()+7),max(0,xs.min()-6),min(w,xs.max()+7)
r=S.render; r.resolution_x,r.resolution_y=WD,HT; S.cycles.samples=int(SP); r.use_border=True; r.use_crop_to_border=False; r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=x0/w,x1/w,1-y1/h,1-y0/h
r.image_settings.file_format='PNG'; r.filepath=B+'renders/'+tmp; print('AREA',round((x1-x0)*(y1-y0)/w/h,3),flush=True); bpy.ops.render.render(write_still=True)
old=PI.open(B+f'renders/old/{pre}{ROOM}.png').convert('RGB').resize((WD,HT)); new=PI.open(B+'renders/'+tmp).convert('RGB'); s=WD/w
soft=mask.resize((WD,HT),PI.BILINEAR).filter(IF.GaussianBlur(1.2*s)); lim=PI.new('L',(WD,HT)); lim.paste(255,(int(x0*s)+2,int(y0*s)+2,int(x1*s)-2,int(y1*s)-2)); soft=PI.composite(soft,PI.new('L',(WD,HT)),lim)
PI.composite(new,old,soft).save(B+f"renders/{'' if WD==5120 else 'try_'}{pre}{ROOM}.png"); os.remove(B+'renders/'+tmp); print('WINDOW',ROOM,'done')
