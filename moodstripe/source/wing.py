"""MOODSTRIPE R08. Twin-fin ink lock. Run blender -b -P wing.py -- out."""
from pathlib import Path
# Reuse the original Blender studio and materials, without building the boss.
src = Path(__file__).with_name('ink-imp.py').read_text(encoding='utf-8')
exec(src.split('# INK IMP /')[0])
sc.cycles.samples=14
sc.render.threads_mode='FIXED'
sc.render.threads=5
start('01 / Ink capsule')
gloss=paint('Plum lacquer','7c21d9',.24,.42)
light=paint('Lilac phosphor','b46aff',1.4)
spark=paint('Cross','fffbe6',2.1)
deep=paint('Polarized glass','11072b',0,.06)
orb(0,.25,0,.96,ink)
for y,r,d,m in [(.26,1.13,.34,gloss),(.03,1.18,.27,ink),(-.18,1.1,.34,vio),(-.34,1.04,.22,light),(-.47,.98,.27,ink),(-.6,.83,.27,deep)]:
    disk(0,y,0,r,d,m,True)
ring(0,-.711,0,.764,.05,pink,True)
ring(0,-.692,0,.84,.075,metal,True)
for a in [-pi/4,pi/4]:
    box(0,-.963,0,1.19,.125,.261,spark,.074,a)
for j in range(8):
    a=j*pi/4
    box(1.08*sin(a),-.16,1.08*cos(a),.37,.39,.21,gold if j%2 else pink,.08,a)
    orb(.99*sin(a),-.467,.99*cos(a),.069,ivory)
# Swept fins. The bevels follow the silhouette rather than intersecting box shapes.
def foil(points,y,d,mat):
    n=len(points)
    vs=[(x,y+i*d/2,z) for i in (-1,1) for x,z in points]
    fs=[tuple(range(n)),tuple(reversed(range(n,2*n)))]+[(i,n+i,n+(i+1)%n,(i+1)%n) for i in range(n)]
    me=bpy.data.meshes.new('Fin');me.from_pydata(vs,[],fs);me.update()
    finish(bpy.data.objects.new('Fin',me),mat,min(.068,d*.32))
for k in (-1,1):
    start(('02 / Left' if k<0 else '03 / Right')+' thruster')
    def sliceWing(p,y,d,m):
        a=[(x*k,z) for x,z in p]
        foil(a if k<0 else a[::-1],y,d,m)
    sliceWing([(.75,.57),(2.29,1.4),(2.14,.43),(1.73,.15),(2.11,.13),(1.74,-.56),(1.02,-.72),(.74,-.4)],.09,.37,ink)
    sliceWing([(.86,.48),(2.16,1.2),(2.016,.525),(1.32,.08),(.86,-.01)],-.161,.18,gloss)
    sliceWing([(1.07,.46),(2.09,1.086),(1.98,.841),(1.18,.275)],-.273,.073,light)
    sliceWing([(.89,-.126),(1.91,.014),(1.66,-.43),(.985,-.58)],-.16,.20,pink)
    box(1.31*k,-.288,-.267,.36,.072,.118,ivory,.035,-.128*k)
    disk(k*1.099,-.203,-.035,.236,.276,ink,True)
    disk(k*1.099,-.356,-.035,.154,.078,gold,True)
    orb(k*1.099,-.42,-.035,.076,lamp)
start('04 / Fuse')
disk(0,0,1.2,.405,.25,ink)
disk(0,0,1.34,.34,.1,gold)
orb(0,0,1.392,.265,pink)
ring(0,0,1.456,.258,.035,rose)
exec('def aim('+src.split('def aim(')[1].split('camera(3.95')[0])
camera(4.99,.17,-.18,.11,540)
sc.render.filepath='//imp-wing.png'
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(root,'MOODSTRIPE_Wing.blend'),compress=True)
sc.render.filepath=os.path.join(root,'imp-wing.png')
bpy.ops.render.render(write_still=True)


