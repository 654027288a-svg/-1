"""MOODSTRIPE R08 — Blender 5.3. Build two original street champions."""
from pathlib import Path
src=Path(__file__).with_name('ink-imp.py').read_text(encoding='utf-8')
exec(src.split('# INK IMP /')[0])
sc.cycles.samples=21
sc.render.threads_mode='FIXED'
sc.render.threads=6
lcd=paint('Polarized glass','090421',0,.065)
mint=paint('Mint LED','40ffed',1.6)
cherry=paint('Chili enamel','f4155d',.3,.31)
petal=paint('Blush','ffadb6',.22)
pearl=paint('Soft pearl','fff0ca',.08,.21)
plum=paint('Plush','5531c1',0,.24)
sherbet=paint('Pistachio','33fcb2',.14)
cyan=paint('Cyan anodized','20b4bf',.12,.58)
tire=paint('Hot rubber','25132c',0,.03)
def oval(x,y,z,sz,m):
    o=orb(x,y,z,1,m);o.scale=sz;return o
def cog(x,y,z,r):
    for i in range(18):
        a=i*pi/9
        box(x+r*sin(a),y,z+r*cos(a),.155,.49,.108,tire,.027,a)
def prism(name,v,y,d,m,b=.04):
    n=len(v);vs=[(x,y+i*d/2,z) for i in [-1,1] for x,z in v]
    fs=[tuple(range(n)),tuple(reversed(range(n,2*n)))]+[(i,n+i,n+(i+1)%n,(i+1)%n) for i in range(n)]
    me=bpy.data.meshes.new(name);me.from_pydata(vs,[],fs);me.update()
    finish(bpy.data.objects.new(name,me),m,b)
def pill(x,y,z,w,h,d,m,a=0):
    o=box(x,y,z,w,d,h,m,min(w,h,d)*.47,a)
    o.modifiers[0].segments=9
    return o
start('Pink Circuit | Nitro Bunny')
# A compact racing motor under a split, rabbit-ear helmet
for z,r,d,m in [(-1.32,.47,.15,ink),(-1.2,.65,.2,gold),(-1.07,.84,.15,lcd),(-.924,.941,.17,metal),(-.73,1.004,.26,cherry)]:
    disk(0,0,z,r,d,m)
ring(0,0,-1.22,.569,.054,mint)
oval(0,0,-.116,(1.29,.938,1.008),pink)
ring(0,0,-.695,1.012,.061,ivory)
for y,w,h,d,m in [(-.516,2.61,1.56,1.07,ink),(-.645,2.5,1.49,.959,cherry),(-.771,2.38,1.29,.838,pearl),(-.865,2.284,1.172,.79,lcd)]:
    pill(0,y,-.083,w,h,d,m)
for k in [-1,1]:
    for x,r,d,m in [(1.16,.53,.275,ink),(1.347,.484,.15,pearl),(1.45,.41,.134,tire),(1.537,.289,.103,gold),(1.596,.166,.082,pink)]:
        disk(x*k,-.09,-.066,r,d,m).rotation_euler.y=pi/2
    # Ear dihedral distinguishes the lean of the lead ear
    a=k*(.365 if k==1 else .75)
    x=k*(.691 if k==1 else .886)
    z=1.195 if k==1 else 1.028
    for y,w,h,d,m in [(.05,.677,1.866,.62,ink),(-.035,.626,1.824,.58,pink),(-.18,.438,1.55,.401,pearl),(-.31,.29,1.27,.21,cherry)]:
        pill(x,y,z,w,h,d,m,a)
    for j in range(2):
        pill(x+sin(a)*(.223+j*.218),-.407,z+cos(a)*(.223+j*.218),.263,.087,.055,rose,a)
    for j in range(3):
        box(k*(.718+.086*j),-1.275,-.338,.045,.032,.136,rose,.016,.46)
    # Checkered lap stripe
    for j in range(3):
        box(k*(.61+.146*j),-.75+j*.123,-.91,.131,.128,.128,black if j%2 else ivory,.021,.09*k).rotation_euler.z=k*.55
pill(0,-.734,.636,.588,.283,.289,gold)
pill(0,-.899,.636,.325,.119,.079,ivory)
disk(0,-.944,-.905,.319,.236,ink,True)
ring(0,-1.082,-.905,.248,.042,mint,True)
star(0,-1.105,-.905,.217,.084,gold)
for k in [-1,1]:
    pill(k*.091,-1.29,-.337,.228,.079,.093,ivory,-k*.562)
start('Bunny / Ready')
for k in [-1,1]:
    for dx in [-.16,.16]:
        pill(.51*k+dx,-1.291,.061,.363,.155,.136,mint,(1 if dx<0 else -1)*-.792)
start('Bunny / Hit')
for k in [-1,1]:
    for a in [-.785,.785]:
        pill(.52*k,-1.29,.041,.486,.13,.118,gold,a)
start('Bunny / Racing tire')
disk(0,0,0,.639,.477,tire,True)
cog(0,0,0,.621)
ring(0,-.226,0,.541,.078,tire,True)
ring(0,-.273,0,.477,.043,pink,True)
disk(0,-.25,0,.441,.109,gold,True)
disk(0,-.312,0,.343,.078,ink,True)
for j in range(6):
    a=j*pi/3
    box(.19*sin(a),-.364,.19*cos(a),.09,.066,.327,pearl,.027,a+.387)
orb(0,-.348,0,.157,cherry)
# Rooftop: a DJ owl in headphones with a pair of floating vinyl decks.
start('Rooftop | Echo Owl')
oval(0,0,-.225,(1.249,.993,1.305),ink)
oval(0,-.06,-.192,(1.231,.99,1.24),plum)
ring(0,0,.018,1.306,.127,cyan,True)
for z,r,d,m in [(-1.429,.477,.156,ink),(-1.262,.647,.195,plum),(-1.131,.808,.128,ink)]:
    disk(0,0,z,r,d,m)
ring(0,0,-1.36,.529,.058,mint)
for k in (-1,1):
    def face(coords,y,d,m,b=.055):
        v=[(k*x,z) for x,z in coords]
        prism('Quill',v if k<0 else v[::-1],y,d,m,b)
    face([(.121,.69),(1.521,1.58),(1.296,.324),(.53,-.059)],-.11,.69,ink,.093)
    face([(.266,.704),(1.414,1.439),(1.178,.414),(.615,.038)],-.329,.381,plum)
    face([(.666,.73),(1.278,1.2),(1.12,.604)],-.562,.12,sherbet,.033)
    for j in range(3):
        x=1.225+j*.163
        z=-.76+j*.296
        pill(x*k,.029,z,.422,.932,.479,[vio,ice,sherbet][j],-k*.84)
    for x,y,r,d,m in [(1.25,-.046,.651,.361,ink),(1.399,-.046,.602,.288,vio),(1.575,-.046,.494,.172,cyan),(1.681,-.046,.386,.078,ink)]:
        disk(k*x,y,.042,r,d,m).rotation_euler.y=pi/2
    for j in range(-1,2):box(1.73*k,j*.139,.062,.076,.076,.45-.219*abs(j),mint,.036)
    x=k*.586
    for y,r,d,m in [(-.619,.714,.431,ink),(-.857,.652,.215,cyan),(-.985,.559,.122,pearl),(-1.056,.514,.132,lcd)]:
        disk(x,y,.007,r,d,m,True)
    ring(x,-1.051,.007,.56,.041,mint,True)
    pill(.652*k,-1.04,.557,1.354,.226,.253,ink,-k*.379)
    pill(.674*k,-1.186,.591,1.295,.115,.135,sherbet,-k*.379)
    for j in range(3):orb(k*(.658+.112*j),-.827,-.653+j*.067,.058,rose)
for j in range(-3,4):
    box(j*.125,-.94,-.942,.083,.084,.18+.082*cos(j*2.1),[mint,rose,gold][abs(j)%3],.036)
prism('Beak',[(-.245,-.271),(0,-.632),(.245,-.271),(0,-.112)],-1.131,.41,gold,.062)
for j in [-1,0,1]:
    pill(j*.225,-.393,1.044-abs(j)*.067,.164,.652-.178*abs(j),.205,rose if j else gold,j*.41)
start('Owl / Ready')
for k in [-1,1]:
    ring(k*.583,-1.12,0,.288,.075,gold,True)
    orb(k*.583,-1.14,-.015,.136,mint)
    orb(k*.583-.12,-1.159,.144,.067,ivory)
start('Owl / Hit')
for k in [-1,1]:
    for a in [-.77,.77]:pill(k*.583,-1.15,.007,.602,.142,.149,rose,a)
start('Owl / Vinyl')
for y,r,d,m in [(.1,.572,.378,plum),(-.119,.644,.151,cyan),(-.231,.61,.141,lcd),(-.346,.239,.112,pink)]:
    disk(0,y,0,r,d,m,True)
for r,m in [(.563,mint),(.489,metal),(.413,plum),(.337,metal)]:ring(0,-.317,0,r,.027 if r>.5 else .014,m,True)
star(0,-.443,0,.203,.074,ivory)
orb(0,-.455,0,.073,gold)
exec('def aim('+src.split('def aim(')[1].split('camera(3.95')[0])
names=list(units)
for n,label,scale,z in [(0,'bunny',4.06,.236),(4,'owl',4.21,0)]:
    camera(scale,z,-.245,.103,640)
    shot(label+'-idle',[names[n],names[n+1]])
    shot(label+'-open',[names[n],names[n+2]])
    camera(1.526,0,-.289,.169,300)
    shot(label+'-fist',[names[n+3]])
    hand=units[names[n+3]]
    start(label+' / Second deck')
    for orig in list(hand.objects):
        other=orig.copy();active.objects.link(other)
        other.location+=Vector((1.663,-.775,-.792))
        orig.location+=Vector((-1.663,-.775,-.792))
    camera(5.13,z,-.211,.115,768)
    shot(label+'-hero',[names[n],names[n+1],names[n+3],active.name])
for i,(name,c) in enumerate(units.items()):
    c.hide_render=c.hide_viewport=i in [2,6]
    for ob in c.objects:ob.location.x+=(-2.68 if i<4 or i==8 else 2.68)
camera(10.82,.195,-.111,.11,1400)
sc.render.resolution_y=710
sc.render.filepath='//rivals.png'
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(root,'MOODSTRIPE_Rivals.blend'),compress=True)
