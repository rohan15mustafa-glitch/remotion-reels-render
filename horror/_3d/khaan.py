"""Koyla Khaan ke set: surang (pathar, shehteer, patriyan), jeep (andar se), pahari sarak. Sab code se + Poly Haven CC0 textures."""
import bpy,bmesh,math,numpy as np,os
from mathutils import Vector,noise
import mahol
from mahol import tex,box,lamp
def pbr(name,size=2.,tint=(1,1,1),rough=None,bump=1.,wet=0.):
    m=tex(name,size,tint,bump);b=m.node_tree.nodes["Principled BSDF"]
    if rough is not None:
        for l in list(b.inputs["Roughness"].links):m.node_tree.links.remove(l)
        b.inputs["Roughness"].default_value=rough
    if wet:
        N,K=m.node_tree.nodes,m.node_tree.links;tc=N.new("ShaderNodeTexCoord");n=N.new("ShaderNodeTexNoise");n.inputs["Scale"].default_value=1.3;K.new(tc.outputs["Object"],n.inputs["Vector"])
        r=N.new("ShaderNodeMapRange");r.inputs[1].default_value=.45;r.inputs[2].default_value=.6;r.inputs[3].default_value=.75;r.inputs[4].default_value=.08*(1/wet);K.new(n.outputs["Fac"],r.inputs[0])
        for l in list(b.inputs["Roughness"].links):K.remove(l)
        K.new(r.outputs[0],b.inputs["Roughness"])
    return m
def plain(name,col,rough=.5,metal=0.,coat=0.):
    m=bpy.data.materials.new(name);m.use_nodes=True;b=m.node_tree.nodes["Principled BSDF"];b.inputs["Base Color"].default_value=(*col,1);b.inputs["Roughness"].default_value=rough;b.inputs["Metallic"].default_value=metal;b.inputs["Coat Weight"].default_value=coat;return m
def fbm(p,o=4):
    return sum(noise.noise(Vector(p)*(2**k))*(.5**k) for k in range(o))
def surang(y0=-4,y1=40,w=2.7,h=2.6,step=.12,seed=2,curve=.0):
    """pathreeli surang: Y ki taraf. curve = mor (x mein khisakna)"""
    bm=bmesh.new();R=[];nr=40;ys=np.arange(y0,y1+1e-6,step)
    for y in ys:
        cx=curve*((y-y0)/(y1-y0))**2*(y1-y0);ring=[]
        for k in range(nr+1):
            a=math.pi*k/nr                                      # 0..pi oopar ka mehrab
            if k<=nr:
                x=-math.cos(a)*w/2;z=math.sin(a)*(h-1.0)+1.0
            pts=[]
            ring.append((x,z))
        # farsh + deewar + chhat ek band daira: neeche (z=0) seedha farsh
        full=[(w/2,0)]+[(w/2,.9)]+[(math.cos(math.pi*k/nr)*w/2,math.sin(math.pi*k/nr)*(h-.9)+.9) for k in range(1,nr)]+[(-w/2,.9),(-w/2,0)]+[(w/2-w*k/12,0) for k in range(1,12)]
        rr=[]
        for x,z in full:
            n=Vector((x,y,z));d=fbm((x*1.3+seed,y*.9,z*1.3),5)*.22+fbm((x*6,y*5,z*6),3)*.05
            flo=z<.02
            if flo:d=fbm((x*2,y*2,0),3)*.03
            nx,nz=(x,0) if flo else (x,z-.9 if z>.9 else 0)
            L=math.hypot(nx,nz) or 1
            v=bm.verts.new((cx+x+(nx/L*d if not flo else 0),y,z+(nz/L*d if not flo else d)));rr.append(v)
        R.append(rr)
    for a,b in zip(R,R[1:]):
        n=len(a)
        for k in range(n):bm.faces.new((a[k],a[(k+1)%n],b[(k+1)%n],b[k]))
    me=bpy.data.meshes.new("surang");bm.normal_update();bm.to_mesh(me);bm.free();o=bpy.data.objects.new("surang",me);bpy.context.collection.objects.link(o)
    for p in me.polygons:p.use_smooth=True
    return o
def shehteer(y0,y1,every=2.4,w=2.7,h=2.6,wood=None,seed=4):
    rng=np.random.default_rng(seed);o=[]
    for i,y in enumerate(np.arange(y0+1,y1,every)):
        t=rng.uniform(-.06,.06);a=rng.uniform(-.04,.04)
        for s in(-1,1):b=box(f"khamba{i}{s}",(s*w/2*.86-.11,y-.11,0),(s*w/2*.86+.11,y+.11,h*.92),wood,.015);b.rotation_euler=(0,s*.05+a,t*.3);o.append(b)
        b=box(f"shehteer{i}",(-w/2*.95,y-.12,h*.88),(w/2*.95,y+.12,h*1.0),wood,.015);b.rotation_euler=(a*.5,0,t);o.append(b)
    return o
def patriyan(y0,y1,metal,wood,gauge=.6):
    o=[]
    for s in(-1,1):o.append(box(f"patri{s}",(s*gauge/2-.03,y0,.06),(s*gauge/2+.03,y1,.13),metal,.006))
    for i,y in enumerate(np.arange(y0,y1,.55)):o.append(box(f"slipar{i}",(-gauge*.9,y-.09,0),(gauge*.9,y+.09,.07),wood,.01))
    return o
def pathar(n,y0,y1,w,mat,seed=7):
    rng=np.random.default_rng(seed);bm=bmesh.new()
    for _ in range(n):
        r=rng.uniform(.04,.18);g=bmesh.ops.create_icosphere(bm,subdivisions=2,radius=r)["verts"];c=Vector((rng.uniform(-w/2,w/2)*.95,rng.uniform(y0,y1),r*.3))
        for v in g:v.co=c+Vector((v.co.x*rng.uniform(.8,1.4),v.co.y*rng.uniform(.8,1.4),v.co.z*.6))+v.co.normalized()*fbm(v.co*9+Vector((rng.random()*9,0,0)),2)*r*.4
    me=bpy.data.meshes.new("pathar");bm.to_mesh(me);bm.free();o=bpy.data.objects.new("pathar",me);bpy.context.collection.objects.link(o);me.materials.append(mat)
    for p in me.polygons:p.use_smooth=True
    return o
def tunnel_set(y0=-4,y1=42):
    rock=pbr("rock_wall_08",2.2,(.55,.52,.5),bump=1.6,wet=1.)
    coal=pbr("dark_rock",1.5,(.35,.34,.34),bump=1.2,wet=1.)
    wood=pbr("worn_planks",1.,(.6,.5,.4),bump=.8);metal=pbr("rusty_metal_02",1.,(.8,.7,.6),bump=.6)
    s=surang(y0,y1);s.data.materials.append(rock);s.data.materials.append(coal)
    for p in s.data.polygons:p.material_index=1 if p.center.z<.5 or (fbm((p.center.x,p.center.y*.4,p.center.z*3),2)>.12) else 0
    shehteer(y0,y1,wood=wood);patriyan(y0,y1,metal,wood);pathar(180,y0,y1,2.4,coal)
    return dict(rock=rock,coal=coal,wood=wood,metal=metal)
# ---------------- jeep
def jeep(at=(0,0,0)):
    """khuli chhat wali purani jeep, aage -Y. Seats: driver (x=+.45), aage (x=-.45), peeche bench."""
    paint=plain("jeep_paint",(.20,.25,.14),.45,coat=.4);dark=plain("jeep_dark",(.03,.03,.03),.6);seat=pbr("brown_leather",.6,(.8,.7,.6),bump=.5) if os.path.exists("lib/brown_leather_diff.jpg") else plain("seat",(.25,.13,.07),.55)
    chrome=plain("chrome",(.8,.8,.8),.15,metal=1.);glass=bpy.data.materials.new("sheesha");glass.use_nodes=True;g=glass.node_tree.nodes["Principled BSDF"];g.inputs["Transmission Weight"].default_value=1;g.inputs["Roughness"].default_value=.02;g.inputs["Base Color"].default_value=(.9,.95,.95,1)
    P=[]
    P+=[box("j_farsh",(-.8,-1.2,.35),(.8,1.4,.42),paint,.03),box("j_baayen",(-.85,-1.2,.35),(-.75,1.4,.95),paint,.04),box("j_daayen",(.75,-1.2,.35),(.85,1.4,.95),paint,.04),box("j_peeche",(-.85,1.35,.35),(.85,1.45,.95),paint,.04)]
    P+=[box("j_dash",(-.8,-1.3,.6),(.8,-1.05,1.05),dark,.04),box("j_hood",(-.82,-2.6,.5),(.82,-1.25,.98),paint,.06),box("j_grill",(-.75,-2.65,.45),(.75,-2.55,.95),dark,.02)]
    P+=[box("j_frame_b",(-.82,-1.3,1.0),(-.76,-1.24,1.62),paint,.015),box("j_frame_d",(.76,-1.3,1.0),(.82,-1.24,1.62),paint,.015),box("j_frame_t",(-.82,-1.3,1.56),(.82,-1.24,1.62),paint,.015),box("j_sheesha",(-.76,-1.285,1.0),(.76,-1.275,1.56),glass)]
    for x in(-.75,.75):P.append(box(f"j_roll{x}",(x-.03,.6,.95),(x+.03,.66,1.75),dark,.02))
    P.append(box("j_rollt",(-.78,.6,1.7),(.78,.66,1.76),dark,.02))
    for x,n in((.42,"d"),(-.42,"a")):P+=[box(f"seat_{n}",(x-.27,-.2,.42),(x+.27,.3,.6),seat,.06),box(f"seatb_{n}",(x-.27,.25,.55),(x+.27,.38,1.15),seat,.06)]
    P+=[box("seat_p",(-.72,.75,.42),(.72,1.25,.6),seat,.06),box("seatb_p",(-.72,1.2,.55),(.72,1.33,1.12),seat,.06)]
    bpy.ops.mesh.primitive_torus_add(major_radius=.19,minor_radius=.018,location=(-.42,-.78,1.02),rotation=(math.radians(62),0,0));sw=bpy.context.object;sw.name="steering";sw.data.materials.append(dark);P.append(sw)
    bpy.ops.mesh.primitive_cylinder_add(radius=.025,depth=.4,location=(-.42,-.92,.9),rotation=(math.radians(62),0,0));c=bpy.context.object;c.data.materials.append(dark);P.append(c)
    W=[]
    for x in(-.85,.85):
        for y in(-1.9,.95):
            bpy.ops.mesh.primitive_cylinder_add(radius=.38,depth=.28,location=(x,y,.38),rotation=(0,math.radians(90),0));t=bpy.context.object;t.name="pahiya";t.data.materials.append(dark);m=t.modifiers.new("b","BEVEL");m.width=.08;m.segments=4;W.append(t)
            bpy.ops.mesh.primitive_cylinder_add(radius=.2,depth=.3,location=(x,y,.38),rotation=(0,math.radians(90),0));h=bpy.context.object;h.data.materials.append(chrome);W.append(h)
    for x in(-.55,.55):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.1,location=(x,-2.62,.82));l=bpy.context.object;l.scale.y=.4;l.data.materials.append(chrome);P.append(l)
    e=bpy.data.objects.new("jeep",None);bpy.context.collection.objects.link(e)
    for o in P+W:
        o.parent=e
        for p in o.data.polygons:p.use_smooth=True
    e.location=at;return e,W
def sarak(L=600,mat=None,side=None,trees=()):
    """jeep ko saakit rakh kar duniya chalti hai: 'duniya' empty ko +Y mein khisakao"""
    w=bpy.data.objects.new("duniya",None);bpy.context.collection.objects.link(w)
    r=box("sarak",(-3,-L,0),(3,40,.02),mat);r.parent=w
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=160,y_subdivisions=400,size=1);t=bpy.context.object;t.name="pahar";t.scale=(140,L+60,1);t.location=(0,-L/2+20,-.05)
    me=t.data
    for v in me.vertices:
        X=v.co.x*140;Y=v.co.y*(L+60);d=max(0,abs(X)-4.5);v.co.z=(d**1.25*.05+fbm((X*.03,Y*.03,0),5)*min(d,30)*.35+fbm((X*.4,Y*.4,1),3)*.15*min(d,3))/1
    t.data.materials.append(side);t.parent=w
    for p in me.polygons:p.use_smooth=True
    base={}
    for i,(nm,x,y,s,f) in enumerate(trees):
        if nm.startswith("pine") and nm+"_col" not in bpy.data.collections:
            col=bpy.data.collections.new(nm+"_col");col.objects.link(pine(nm,int(nm[-1]) if nm[-1].isdigit() else 1))
        if nm+"_col" in bpy.data.collections:
            e=bpy.data.objects.new(f"darakht{i}",None);bpy.context.collection.objects.link(e);e.instance_type="COLLECTION";e.instance_collection=bpy.data.collections[nm+"_col"];e.location=(x,y,0);e.scale=(s,)*3;e.rotation_euler=(0,0,math.radians(f));e.parent=w;continue
        if nm not in base:
            b=mahol.prop(nm,(0,0,-200),0,h=1.,tag=f"asal_{nm}");b.hide_render=True;base[nm]=b
            for c in b.children_recursive:c.hide_render=True
        b=base[nm];e=bpy.data.objects.new(f"darakht{i}",None);bpy.context.collection.objects.link(e);e.instance_type="COLLECTION"
        if nm+"_col" not in bpy.data.collections:
            col=bpy.data.collections.new(nm+"_col")
            for c in b.children_recursive:
                cc=c.copy();cc.parent=None;cc.matrix_world=b.matrix_world.inverted()@c.matrix_world;cc.hide_render=False;col.objects.link(cc)
        e.instance_collection=bpy.data.collections[nm+"_col"];e.location=(x,y,0);e.scale=(s,)*3;e.rotation_euler=(0,0,math.radians(f));e.parent=w
    return w
def hdri(name,strength=1.,rot=0.):
    W=bpy.data.worlds.new("hdri");bpy.context.scene.world=W;W.use_nodes=True;N,K=W.node_tree.nodes,W.node_tree.links;e=N.new("ShaderNodeTexEnvironment");e.image=bpy.data.images.load(os.path.abspath(f"lib/{name}.hdr"))
    m=N.new("ShaderNodeMapping");m.inputs["Rotation"].default_value=(0,0,rot);tc=N.new("ShaderNodeTexCoord");K.new(tc.outputs["Generated"],m.inputs[0]);K.new(m.outputs[0],e.inputs[0]);K.new(e.outputs[0],N["Background"].inputs[0]);N["Background"].inputs[1].default_value=strength

def pine(name,seed=1):
    """Pixar jaisa halka cheel ka darakht (1m ooncha, scale se bara): tana + 5 tah wale kone"""
    rng=np.random.default_rng(seed);bm=bmesh.new()
    v=bmesh.ops.create_cone(bm,cap_ends=True,segments=8,radius1=.035,radius2=.02,depth=.35)["verts"]
    for q in v:q.co.z+=.175
    lv=[]
    for k in range(5):
        r=.30-.05*k+rng.uniform(-.02,.02);z=.22+.15*k;g=bmesh.ops.create_cone(bm,cap_ends=True,segments=14,radius1=r,radius2=.0,depth=.32-.02*k)["verts"]
        for q in g:
            a=math.atan2(q.co.y,q.co.x);w=1+.12*math.sin(a*7+k*2)+rng.uniform(-.04,.04);q.co.x*=w;q.co.y*=w;q.co.z+=z+.16
        lv+=g
    me=bpy.data.meshes.new(name);bm.to_mesh(me);bm.free();o=bpy.data.objects.new(name,me)
    tr=plain(name+"_tana",(.18,.11,.07),.8);lf=plain(name+"_patte",(.06,.16,.08) if seed%2 else (.08,.19,.09),.75)
    me.materials.append(tr);me.materials.append(lf)
    for p in me.polygons:
        p.use_smooth=True;p.material_index=1 if p.center.z>.2 else 0
    m=o.modifiers.new("b","BEVEL");m.width=.01;m.segments=2
    return o
