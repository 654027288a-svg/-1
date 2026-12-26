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
# INK IMP / pocket boss. Origin Z=2 at visor. Build the whole figure and transparent game layers.
sc.cycles.samples=16
lime=paint('Volt','e7ff15',.75)
lcd=paint('Piano glass','0e0723',0,.055)
neon=paint('Taffy','ff1d65',1.9)
polar=paint('Mint power','36ffe3',2.3)
jam=paint('Purple enamel','5026bc',.12)
start('Can')
# folded rim, nozzle and gum-coloured drips
for z,r,d,m in [(.44,.55,.21,black),(.57,.83,.19,metal),(.72,1.01,.19,ink),(1.78,1,2.11,jam),(2.77,1.05,.16,ink),(2.93,.91,.22,gold),(3.09,.67,.18,hot),(3.19,.49,.19,ink),(3.39,.39,.41,ivory),(3.59,.4,.1,pink)]:disk(0,0,z,r,d,m)
for z,r,t,m in [(.35,.52,.07,aqua),(.6,.94,.07,vio),(.76,1,.085,gold),(.9,1,.04,pink),(2.66,1,.08,aqua),(2.82,1.01,.085,metal),(2.93,.945,.055,ivory),(3.12,.67,.055,gold)]:ring(0,0,z,r,t,m)
for rad,y,m in [(.156,-.37,black),(.101,-.425,hot),(.059,-.48,lcd)]:disk(0,y,3.41,rad,.081,m,True)
for i in range(-5,6):
    a=i*.47; x,y=sin(a),-cos(a)
    if abs(i)<2:continue
    h=.33+.24*cos(i*17)
    orb(x,y,2.61-h/2,.104,aqua).scale.z=1+h/.21
    orb(x,y,2.61-h,.101,aqua)
# round off the visor
for y,w,h,m in [(-.67,2.32,1.51,ink),(-.79,2.23,1.39,pink),(-.89,2.07,1.21,lcd)]:
    panel=box(0,y,1.97,w,.72,h,m,.298)
    panel.modifiers[0].segments=10
    panel.modifiers[0].harden_normals=False
    panel.modifiers.remove(panel.modifiers[1])
    for p in panel.data.polygons:p.use_smooth=True
    panel.modifiers.new('Studio normals','WEIGHTED_NORMAL').weight=88
for k in [-1,1]:
    for j in range(2):box(k*(.68+j*.096),-1.255,1.79,.045,.032,.116,rose,.02,.39)
    # ear pads, spiked audio aerials
    for x,r,d,m in [(1,.6,.35,black),(1.19,.57,.33,pink),(1.375,.48,.1,gold),(1.437,.355,.08,ink),(1.48,.262,.045,vio)]:
        disk(k*x,-.07,2.05,r,d,m).rotation_euler.y=pi/2
    for j in range(3):box(1.51*k,-.07+(j-1)*.13,2.05,.055,.075,.37-abs(j-1)*.17,aqua,.024)
    orb(1.19*k,-.105,2.57,.17,ink)
    bpy.ops.mesh.primitive_cone_add(vertices=48,radius1=.221,radius2=.034,depth=.68,location=(1.33*k,-.091,2.86),rotation=(0,k*.49,0))
    finish(bpy.context.object,gold,.042)
    orb(1.49*k,-.09,3.165,.068,ivory)
    # lower chevron
    box(k*.54,-.89,1.064,.27,.11,.117,gold,.045,k*.18).rotation_euler.z=k*.45
    disk(k*.79,-.72,1.12,.074,.06,ivory,True)
disk(0,-1,1.085,.38,.23,black,True)
ring(0,-1.14,1.085,.3,.05,metal,True)
star(0,-1.2,1.085,.285,.083,pink)
# segmented grinning mouth
for i in range(-3,4):box(i*.121,-1.255,1.68+.012*i*i,.102,.052,.139-.007*i*i,ivory,.032,-.2*i)
start('Sneer')
for k in [-1,1]:
    box(.477*k,-1.27,2.206,.614,.09,.141,lime,.058,-k*.4)
    orb(.43*k,-1.263,2.098,.149,lime).scale=(1,.45,1.12)
start('Stunned')
for k in [-1,1]:
    for a in [-.77,.77]:box(.46*k,-1.275,2.158,.486,.085,.124,neon,.049,a)
ring(0,-1.165,1.085,.32,.067,polar,True)
star(0,-1.241,1.085,.286,.088,polar)
start('Gauntlet')
orb(0,0,0,.501,jam)
for y,r,d,m in [(-.02,.55,.32,ink),(-.21,.605,.326,gold),(-.42,.56,.21,hot),(-.53,.46,.12,black),(-.608,.31,.06,pink),(-.656,.212,.045,lcd)]:
    disk(0,y,0,r,d,m,True)
ring(0,-.6,0,.43,.06,ivory,True)
ring(0,-.675,0,.182,.029,neon,True)
for i in range(8):
    a=i*pi/4
    box(.58*sin(a),-.21,.58*cos(a),.166,.21,.078,ink,.028,a)
for k in [-1,1]:orb(k*.47,-.14,.44,.126,rose)
start('Roller')
orb(0,0,0,.667,black)
for y,r,d,m in [(0,.822,.33,vio),(-.26,.797,.25,pink),(-.41,.642,.11,ink),(-.48,.427,.108,hot)]:
    disk(0,y,0,r,d,m,True)
ring(0,-.49,0,.622,.051,ivory,True)
star(0,-.58,0,.407,.108,lime)
for i in range(12):
    a=i*pi/6
    box(.822*sin(a),-.039,.822*cos(a),.232,.49,.227,gold,.051,a)


def aim(o,target):o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler()
for loc,col,energy,size in [((-5,-5,9),(1,.88,.73),1040,5),((5,-3,4),(.46,.77,1),536,4),((1,4,7),(1,.41,.65),1230,4)]:
    bpy.ops.object.light_add(type='AREA',location=loc);l=bpy.context.object;l.data.energy=energy;l.data.color=col;l.data.shape='DISK';l.data.size=size;aim(l,(0,0,1))
bpy.ops.object.camera_add();cam=bpy.context.object;sc.camera=cam;cam.data.type='ORTHO'
def camera(w,z,a,h,res):
    cam.location=(sin(a)*14,-cos(a)*14,z+14*h);aim(cam,(0,0,z));cam.data.ortho_scale=w
    sc.render.resolution_x=res;sc.render.resolution_y=res
def shot(name,parts):
    for n,c in units.items():c.hide_render=n not in parts
    sc.render.filepath=os.path.join(root,name+'.png')
    bpy.ops.render.render(write_still=True)
camera(3.95,2,.26,.093,640)
shot('idle',['Can','Sneer'])
shot('open',['Can','Stunned'])
camera(1.64,0,.39,.14,288)
shot('fist',['Gauntlet'])
camera(2.02,0,.16,.12,320)
shot('gear',['Roller'])
for n,c in units.items():
    c.hide_viewport=c.hide_render=n in ['Roller','Stunned']
    if n=='Roller':
        for o in c.objects:o.location.x-=3.6
start('Other hand')
for o in list(units['Gauntlet'].objects):
    other=o.copy()
    active.objects.link(other)
    other.location+=Vector((-1.58,-.51,1.23))
    o.location+=Vector((1.58,-.51,1.23))
camera(5.1,1.94,.26,.093,1024)
sc.render.filepath='//ink-imp-preview.png'
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(root,'MOODSTRIPE_InkImp.blend'),compress=True)
bpy.ops.render.render(write_still=True)
