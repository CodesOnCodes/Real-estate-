# Still pictures for the website. Usage: stills.py -- facade   or   stills.py -- <apt|apt2>  (close-ups of that home's materials)
import sys,os
WHAT=sys.argv[sys.argv.index('--')+1]; HERE=os.path.dirname(os.path.abspath(__file__))
if WHAT=='facade':
    sys.argv=['x','--','0','0','1','1400','3600','20','']; exec(open(os.path.join(HERE,'tower.py')).read())
    o=S.camera; C.type='ORTHO'; HI=100; WD=HI*1400/3600; mid=BASE+22.5*FH; C.ortho_scale=HI   # 100 m of the tower, floors 34 to 12
    o.location=(60,190,mid); o.rotation_euler=(V((-3,0,mid))-o.location).to_track_quat('-Z','Y').to_euler()
    print('FACADE',*[round(.5-(BASE+(f-.5)*FH-mid)/HI,4) for f in(34,12)],flush=True)
    S.render.film_transparent=True; S.cycles.film_transparent_glass=True; S.render.image_settings.color_mode='RGBA'   # pack.py puts the soft hillside behind
    TOWER=set(TOWER)
    for x in S.objects:
        if x not in TOWER and x.type in('MESH','EMPTY','CURVE'): x.visible_camera=False
    S.render.filepath=B+'renders/facade.png'; bpy.ops.render.render(write_still=True)
else:
    sys.argv=['x','--','final','p_living','32','16','1','.tmp.png'] ; exec(open(os.path.join(HERE,WHAT+'.py')).read()); os.remove(B+'renders/.tmp.png')
    PICK={'apt':(('walnut','walnut'),('marble','marble'),('herringbone','floor')),'apt2':(('oak','oak'),('terrazzo','terrazzo'),('tile','tiles'))}[WHAT]
    for ob in list(D.objects): D.objects.remove(ob)
    S.world=D.worlds.new('plain'); S.world.color=(.05,.05,.05)
    # a sample board: overlapping slabs of the material under a low window light
    for x0,z0,x1,z1,y in((-1,-1,1,2.6,0),(-.06,-1,1,1.16,.045),(.3,-1,1,.72,.09)): box(x0,y,z0,x1,y+.04,z1,WALL,.004)
    slabs=[ob for ob in D.objects if ob.type=='MESH']
    l=D.lights.new('k','AREA'); l.energy=62; l.size=.8; l.color=(1,.88,.74); o=link(D.objects.new('k',l)); o.location=(-1.5,1.5,2.0); o.rotation_euler=(V((.1,0,.6))-o.location).to_track_quat('-Z','Y').to_euler()
    l=D.lights.new('f','AREA'); l.energy=9; l.size=3; l.color=(.8,.9,1); o=link(D.objects.new('f',l)); o.location=(1.8,3,.4); o.rotation_euler=(V((0,0,.6))-o.location).to_track_quat('-Z','Y').to_euler()
    C=D.cameras.new('s'); o=link(D.objects.new('s',C)); S.camera=o; C.lens=70; o.location=(0,3.2,.62); o.rotation_euler=(math.pi/2,0,math.pi); S.cycles.samples=48; S.render.resolution_x,S.render.resolution_y=900,1100; S.view_settings.exposure=.6
    for name,m in PICK:
        for ob in slabs: ob.data.materials.clear(); ob.data.materials.append(D.materials[m])
        S.render.filepath=f'{B}renders/m_{name}.png'; bpy.ops.render.render(write_still=True)
