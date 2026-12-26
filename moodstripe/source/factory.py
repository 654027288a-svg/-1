import bpy, math, os, sys
from math import pi,cos,sin
from mathutils import Vector
root=os.path.abspath(sys.argv[sys.argv.index('--')+1])
os.makedirs(root,exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
sc.render.engine='CYCLES'
sc.cycles.samples=10
sc.cycles.max_bounces=3
sc.cycles.use_denoising=True
sc.render.resolution_percentage=100
sc.render.film_transparent=True
sc.render.image_settings.file_format='PNG'
sc.render.image_settings.color_mode='RGBA'
sc.view_settings.view_transform='AgX'
sc.view_settings.look='AgX - Medium High Contrast'
sc.world=bpy.data.worlds.new('Plum studio')
sc.world.color=(.36,.32,.58)
def paint(name,h,glow=0,metal=.14):
    rgb=[(int(h[i:i+2],16)/255)**2.2 for i in (0,2,4)]+[1]
    m=bpy.data.materials.new(name)
    m.diffuse_color=rgb
    b=m.node_tree.nodes.get('Principled BSDF') if m.node_tree else None
    if not b:
        m.use_nodes=True
        b=m.node_tree.nodes.get('Principled BSDF')
    b.inputs['Base Color'].default_value=rgb
    b.inputs['Roughness'].default_value=.235
    b.inputs['Metallic'].default_value=metal
    if glow:
        b.inputs['Emission Color'].default_value=rgb
        b.inputs['Emission Strength'].default_value=glow
    return m
ink=paint('Aubergine','201440',0,.44)
vio=paint('Ultra Violet','7431ec')
pink=paint('Raspberry','ff137f',.18)
rose=paint('Candy edge','ff82b9',.45)
aqua=paint('Spearmint','18ffd7',.45)
ice=paint('Water ice','1695ef')
gold=paint('Solar yellow','ffb508',.28)
hot=paint('Amber enamel','ff6505')
ivory=paint('Vanilla','fff8cf',.6)
lamp=paint('Laser','fff9cc',2)
black=paint('LCD','0f0929')
metal=paint('Blue steel','6e74b1',0,.64)
units={}
def start(name):
    global active
    active=bpy.data.collections.new(name)
    sc.collection.children.link(active)
    units[name]=active
def finish(o,m,b=0):
    active.objects.link(o)
    for c in list(o.users_collection):
        if c!=active:c.objects.unlink(o)
    o.data.materials.append(m)
    o.name=active.name+' '+m.name
    if b:
        f=o.modifiers.new('Soft chamfer','BEVEL');f.width=b;f.segments=4;f.harden_normals=True
        o.modifiers.new('Normals','WEIGHTED_NORMAL')
    return o
def box(x,y,z,w,d,h,m,b=.07,a=0):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z))
    o=bpy.context.object
    o.dimensions=(w,d,h)
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    o.rotation_euler.y=a
    return finish(o,m,min(b,w*.46,d*.46,h*.46))
def orb(x,y,z,r,m):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=16,radius=r, location=(x,y,z))
    o=bpy.context.object
    for f in o.data.polygons:f.use_smooth=True
    return finish(o,m)
def disk(x,y,z,r,d,m,front=False):
    bpy.ops.mesh.primitive_cylinder_add(vertices=64,radius=r,depth=d,location=(x,y,z),rotation=(pi/2 if front else 0,0,0))
    return finish(bpy.context.object,m,min(.045,d*.23))
def ring(x,y,z,r,t,m,front=False):
    bpy.ops.mesh.primitive_torus_add(major_radius=r,minor_radius=t,major_segments=64,minor_segments=12,location=(x,y,z),rotation=(pi/2 if front else 0,0,0))
    o=bpy.context.object
    for f in o.data.polygons:f.use_smooth=True
    return finish(o,m)
def star(x,y,z,r,d,m):
    verts=[]
    for b in [-1,1]:
        for j in range(10):
            a=pi*j/5; rad=r*(.56 if j%2 else 1)
            verts.append((x+sin(a)*rad,y+d*b/2,z+cos(a)*rad))
    faces=[tuple(reversed(range(10))),tuple(range(10,20))]+[(j,(j+1)%10,10+(j+1)%10,10+j) for j in range(10)]
    me=bpy.data.meshes.new('Nova');me.from_pydata(verts,[],faces);me.update()
    o=bpy.data.objects.new('Nova',me)
    return finish(o,m,min(d*.29,r*.09))
start('spring')
for z,r,d,m in [(.11,1.65,.22,ink),(.25,1.58,.19,vio),(.33,1.52,.1,ice),(.5,.93,.55,ink)]:
    disk(0,0,z,r,d,m)
for j in range(3):ring(0,0,.41+.18*j,1.06,.094,[pink,rose,pink][j])
for j in range(16):
    a=j*pi/8
    o=box(1.55*sin(a),1.55*cos(a),.205,.26,.105,.13,ivory if j%2 else aqua)
    o.rotation_euler.z=-a
start('cap')
for z,r,d,m in [(.85,1.47,.2,ink),(1.01,1.55,.23,hot),(1.14,1.55,.18,gold),(1.24,1.31,.11,ivory),(1.28,1.2,.09,pink)]:
    disk(0,0,z,r,d,m)
ring(0,0,1.34,1.08,.038,rose)
for x in [-1,1]:
    for j in range(2):
        o=box(x*.32,-.3+j*.48,1.359,.81,.22,.065,ivory)
        o.rotation_euler.z=-x*.53
for i in range(-3,4):orb(1.53*sin(i*.39),-1.53*cos(i*.39),1.047,.078,lamp)
start('halo')
ring(0,0,1.7,1.31,.245,hot,True)
ring(0,-.15,1.7,1.31,.215,gold,True)
ring(0,-.343,1.7,1.31,.041,ivory,True)
for i in range(8):
    a=pi*i/4; orb(1.31*sin(a),-.36,1.7+1.31*cos(a),.091,lamp)
star(0,-.37,2.98,.46,.19,pink)
star(0,-.51,2.98,.32,.12,ivory)
for side in [-1,1]:
    for i,m in enumerate([ivory,gold,hot]):
        box(side*(1.67-i*.088),.03,2.12-.29*i,.72-i*.13,.21,.31,m,.11,-side*.51)
start('scanner')
for j in [-1,1]:
    x=j*1.25
    for z,w,d,h,m in [(1.95,.43,.42,3.7,ink),(1.91,.25,.57,3.24,vio),(.25,.7,.69,.5,metal),(.52,.55,.66,.19,pink)]:
        box(x,.28,z,w,d,h,m)
    box(x,-.052,1.66,.094,.07,1.86,rose)
    orb(x,-.074,.31,.096,ivory)
box(0,.1,3.62,3.58,.95,1.2,ink,.28)
box(0,-.23,3.66,3.43,.54,1.03,pink,.18)
box(0,-.53,3.65,2.81,.12,.76,black,.14)
box(0,-.36,3.04,2.89,.24,.19,rose)
box(0,-.531,3.04,2.68,.105,.066,lamp)
for j in [-1,0,1]:
    for k in [-1,1]:
        box(.86*j+k*.166,-.63,3.66,.47,.11,.163,ivory,.054,-k*.63)
    for k in [-1,1]:box(j*.21+k*1.11,-.18,4.25,.15,.27,.19,gold,.04,-.46)
start('target')
disk(0,0,1.67,1.23,.76,ink,True)
disk(0,-.38,1.67,1.14,.36,ice,True)
ring(0,-.54,1.67,.94,.168,aqua,True)
disk(0,-.601,1.67,.84,.16,black,True)
ring(0,-.698,1.67,.697,.039,vio,True)
star(0,-.83,1.68,.79,.26,gold)
for k in [-1,1]:
    box(k*.16,-.98,1.73,.098,.066,.25,ink,.047)
    box(k*1.2,0,1.7,.4,.58,.84,metal,.18)
    for i in range(3):box(k*1.341,-.295,1.48+.21*i,.15,.09,.115,ivory)
    for z,m in [(1.63,ice),(1.96,aqua)]:
        box(k*1.57,.16,z,.74,.43,.32,m,.15,-k*.49)
disk(0,0,2.94,.22,.23,pink)
orb(0,0,3.13,.182,ivory)
disk(0,0,.4,.39,.3,vio)
disk(0,0,.215,.32,.12,aqua)
start('tower')
for k in [-1,1]:
    x=1.41*k
    box(x,0,3.1,1.92,2.21,6.2,ink,.27)
    box(x,-1.05,3.65,1.8,.22,4.53,vio,.11)
    for z in [2,3.62,5.24]:
        disk(x,-1.21,z,.75,.31,black,True)
        ring(x,-1.4,z,.641,.072,pink if z!=3.62 else aqua,True)
        disk(x,-1.46,z,.371,.15,metal,True)
        disk(x,-1.57,z,.274,.15,ink,True)
    box(x,0,6.32,1.66,1.87,.38,metal)
    for i in range(3):
        box(x+.43*k*(i-1),0,6.98,.36,.51,1.5-.39*i,vio)
        orb(x+.43*k*(i-1),0,7.75-.19*i,.18,rose)
box(0,-1.35,.71,5.21,.86,1.43,ink,.23)
for i in range(23):
    for j in range(1+round(3*abs(cos(i*.49)))):
        box((i-11)*.204,-1.797,.38+j*.25,.16,.058,.16,[aqua,ice,pink,gold][j])
star(0,-1.68,6.04,1.05,.4,gold)
star(0,-1.9,6.04,.67,.34,pink)
def aim(o,target):o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler()
for loc,col,energy,size in [((-5,-5,9),(1,.88,.73),1040,5),((5,-3,4),(.46,.77,1),536,4),((1,4,7),(1,.41,.65),1230,4)]:
    bpy.ops.object.light_add(type='AREA',location=loc);l=bpy.context.object;l.data.energy=energy;l.data.color=col;l.data.shape='DISK';l.data.size=size;aim(l,(0,0,1))
bpy.ops.object.camera_add();cam=bpy.context.object;sc.camera=cam;cam.data.type='ORTHO'
for name,group in units.items():
    for n,c in units.items():c.hide_render=n!=name
    w,z,a,h,res={'spring':(3.8,.86,0,.30,536),'cap':(3.8,.86,0,.30,536),'halo':(4.5,1.7,.54,.1,536),'scanner':(4.69,2.16,.15,.13,576),'target':(4.26,1.65,-.23,.16,512),'tower':(8.8,4,.34,.19,768)}[name]
    cam.location=(sin(a)*14,-cos(a)*14,z+14*h);aim(cam,(0,0,z));cam.data.ortho_scale=w
    sc.render.resolution_x=res;sc.render.resolution_y=res
    sc.render.filepath=os.path.join(root,name+'.png')
    bpy.ops.render.render(write_still=True)
for i,(n,c) in enumerate(units.items()):
    c.hide_render=False
    for o in c.objects:o.location.x+=[-6,-6,-2,2,6,0][i];o.location.y+=4 if i==5 else 0
cam.location=(6,-27,12);aim(cam,(0,0,3.3));cam.data.ortho_scale=18
sc.render.resolution_x=1600;sc.render.resolution_y=1000
sc.render.filepath='//factory-preview.png'
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(root,'MOODSTRIPE_Bounce.blend'),compress=True)
