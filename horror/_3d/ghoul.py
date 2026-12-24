"""Ghoul (haddiyon wala bhoot) + Lamba Saya: MPFB jism par code se: pasliyan, murda chamra, phati narangi aankh, kaan tak munh, peele nukeele daant."""
import bpy,bmesh,numpy as np,math
from mathutils import Vector
import kirdar
from kirdar import Kirdar,baked
GHOUL=dict(gender=.75,age=1.,weight=0.,muscle=0.,height=.9,proportions=.2,skin="old_caucasian_male",hair=[],brow=None,
 targets={"cheek/*-cheek-volume-decr":1.,"cheek/*-cheek-bones-incr":1.,"head/head-age-incr":1.,"head/head-scale-vert-incr":.4,"neck/neck-scale-vert-incr":1.,"mouth/mouth-scale-horiz-incr":1.,"mouth/mouth-lowerlip-volume-decr":1.,"mouth/mouth-upperlip-volume-decr":1.,"nose/nose-volume-decr":.6,"chin/chin-height-incr":.5,"eyes/*-eye-bag-incr":1.,"stomach/stomach-pregnant-decr":1.})
def skin(g):
    """murda gora-surmayi chamra: rang, nasein, jhuriyan, pasliyan (bump), gande nishaan"""
    for o in [g.b]:
        for i,m in enumerate(o.data.materials):
            M=bpy.data.materials.new("ghoul_skin");M.use_nodes=True;N,K=M.node_tree.nodes,M.node_tree.links;b=N["Principled BSDF"];tc=N.new("ShaderNodeTexCoord")
            def noise(sc,det=6,dist=0.,src="Object"):
                n=N.new("ShaderNodeTexNoise");n.inputs["Scale"].default_value=sc;n.inputs["Detail"].default_value=det;n.inputs["Distortion"].default_value=dist;K.new(tc.outputs[src],n.inputs["Vector"]);return n
            n1=noise(4,8);r=N.new("ShaderNodeValToRGB");E=r.color_ramp.elements;E[0].position=.3;E[0].color=(.26,.26,.24,1);E[1].position=.75;E[1].color=(.55,.54,.50,1);K.new(n1.outputs["Fac"],r.inputs[0])
            v=N.new("ShaderNodeTexVoronoi");v.feature="DISTANCE_TO_EDGE";v.inputs["Scale"].default_value=9;K.new(tc.outputs["Object"],v.inputs["Vector"]);vr=N.new("ShaderNodeMapRange");vr.inputs[1].default_value=0;vr.inputs[2].default_value=.03;vr.inputs[3].default_value=1;vr.inputs[4].default_value=0;K.new(v.outputs["Distance"],vr.inputs[0])
            mx=N.new("ShaderNodeMix");mx.data_type="RGBA";mx.inputs[0].default_value=.0;K.new(vr.outputs[0],mx.inputs[0]);K.new(r.outputs[0],mx.inputs[6]);mx.inputs[7].default_value=(.30,.30,.42,1)       # neeli surmayi nasein
            ao=N.new("ShaderNodeAmbientOcclusion");ao.inputs["Distance"].default_value=.04;K.new(mx.outputs[2],ao.inputs["Color"]);m2=N.new("ShaderNodeMix");m2.data_type="RGBA";m2.blend_type="MULTIPLY";K.new(ao.outputs["AO"],m2.inputs[0]);m2.inputs[0].default_value=1
            K.new(mx.outputs[2],m2.inputs[7]);ar=N.new("ShaderNodeValToRGB");ar.color_ramp.elements[0].color=(.18,.14,.12,1);ar.color_ramp.elements[1].color=(1,1,1,1);K.new(ao.outputs["AO"],ar.inputs[0]);K.new(ar.outputs[0],m2.inputs[6]);K.new(m2.outputs[2],b.inputs["Base Color"])
            b.inputs["Roughness"].default_value=.42;b.inputs["Subsurface Weight"].default_value=.25;b.inputs["Subsurface Radius"].default_value=(.9,.5,.4);b.inputs["Subsurface Scale"].default_value=.015;b.inputs["Coat Weight"].default_value=.25;b.inputs["Coat Roughness"].default_value=.3
            # jhuriyan + pasliyan (Z ki lehrein, seene par)
            w=noise(55,12,3.5);wv=N.new("ShaderNodeTexWave");wv.wave_type="BANDS";wv.bands_direction="Z";wv.inputs["Scale"].default_value=14;wv.inputs["Distortion"].default_value=1.2;wv.inputs["Detail"].default_value=2;K.new(tc.outputs["Object"],wv.inputs["Vector"])
            sep=N.new("ShaderNodeSeparateXYZ");K.new(tc.outputs["Object"],sep.inputs[0]);rm=N.new("ShaderNodeMapRange");rm.inputs[1].default_value=g.H["hip"]+.10;rm.inputs[2].default_value=g.H["hip"]+.16;K.new(sep.outputs["Z"],rm.inputs[0])
            rm2=N.new("ShaderNodeMapRange");rm2.inputs[1].default_value=g.H["neck"]-.08;rm2.inputs[2].default_value=g.H["neck"]-.16;K.new(sep.outputs["Z"],rm2.inputs[0]);mul=N.new("ShaderNodeMath");mul.operation="MULTIPLY";K.new(rm.outputs[0],mul.inputs[0]);K.new(rm2.outputs[0],mul.inputs[1])
            rib=N.new("ShaderNodeMath");rib.operation="MULTIPLY";K.new(wv.outputs["Fac"],rib.inputs[0]);K.new(mul.outputs[0],rib.inputs[1])
            rb=N.new("ShaderNodeMath");rb.operation="MULTIPLY";K.new(rib.outputs[0],rb.inputs[0]);rb.inputs[1].default_value=.22
            ad=N.new("ShaderNodeMath");ad.operation="MULTIPLY_ADD";K.new(w.outputs["Fac"],ad.inputs[0]);ad.inputs[1].default_value=.45;K.new(rb.outputs[0],ad.inputs[2])
            bp=N.new("ShaderNodeBump");bp.inputs["Strength"].default_value=1.;bp.inputs["Distance"].default_value=.02;K.new(ad.outputs[0],bp.inputs["Height"]);K.new(bp.outputs[0],b.inputs["Normal"])
            o.data.materials[i]=M
def ribs(g):
    """geometry mein bhi pasliyan: seene ke nuqte lehron mein andar-bahar"""
    b=g.b;co=baked(b);z=co[:,2];H=g.H;i=np.arange(len(co))
    sk=b.shape_key_add(name="pasliyan",from_mix=False);d=np.array([v.co for v in sk.data]) if 0 else None
    me=b.data;bm=bmesh.new();bm.from_mesh(me);bm.normal_update();nr=np.array([list(v.normal) for v in bm.verts]);bm.free()
    m=(i<13380)&(z>H["hip"]+.12)&(z<H["neck"]-.1)&(co[:,1]<.06)
    ph=np.sin((z-H["hip"])*2*math.pi/.042);amp=np.where(m,.006*np.clip(ph,-1,1)-.006,0)*np.clip(1-np.abs(co[:,0])/.16,0,1)
    belly=(i<13380)&(z>H["hip"]-.02)&(z<H["hip"]+.14)&(co[:,1]<0);amp=amp-np.where(belly,.02*np.sin(np.pi*np.clip((z-H["hip"]+.02)/.16,0,1)),0)
    base=np.empty(len(me.vertices)*3);me.vertices.foreach_get("co",base);base=base.reshape(-1,3);sk.data.foreach_set("co",(base+nr*amp[:,None]).ravel());sk.value=1.
def teeth(g):
    """peele nukeele daant: ooper wale sar ke saath, neeche wale thori ke saath (vertex parent)"""
    b=g.b;co=baked(b);H=g.H;i=np.arange(13380);c=co[:13380]
    fz=H["neck"]+.075;mouth=c[(c[:,2]>fz-.02)&(c[:,2]<fz+.03)&(np.abs(c[:,0])<.03)];
    yl=c[(np.abs(c[:,0])<.004)&(c[:,2]>H["neck"]+.02)&(c[:,2]<H["neck"]+.16)];front=yl[np.argmin(yl[:,1])] if len(yl) else np.array([0,-.1,H["neck"]+.09])
    M=bpy.data.materials.new("daant");M.use_nodes=True;p=M.node_tree.nodes["Principled BSDF"];p.inputs["Base Color"].default_value=(.40,.26,.06,1);p.inputs["Roughness"].default_value=.45;p.inputs["Subsurface Weight"].default_value=.2
    rng=np.random.default_rng(3);objs=[]
    for row,sgn in(("upar",-1),("neeche",1)):
        bm=bmesh.new()
        for k in range(18):
            a=(k-8.5)/8.5*1.25;r=.034;x=math.sin(a)*r;y=front[1]+.012+r*(1-math.cos(a))*1.1;z=-.004 if row=="upar" else -.018;L=rng.uniform(.018,.034)*(1.35 if abs(k-8.5)>5 else 1)
            v=bmesh.ops.create_cone(bm,cap_ends=True,segments=6,radius1=.0034,radius2=.0001,depth=L)["verts"]
            for q in v:q.co=Vector((q.co.x*(1+.3*rng.random()),q.co.y,q.co.z*sgn))+Vector((x,y,front[2]+z+sgn*L/2*-1))
        me=bpy.data.meshes.new(row);bm.to_mesh(me);bm.free();o=bpy.data.objects.new("daant_"+row,me);bpy.context.collection.objects.link(o);me.materials.append(M)
        for f in me.polygons:f.use_smooth=True
        # paas wale 3 nuqte (ooper: naak ke neeche, neeche: thori) se jorna
        tgt=front+np.array([0,.01,.012 if row=="upar" else -.03]);d=np.linalg.norm(c-tgt,axis=1);idx=np.argsort(d)[:3]
        o.parent=b;o.parent_type="VERTEX_3";o.parent_vertices=[int(x) for x in idx];o.matrix_parent_inverse=b.matrix_world.inverted() if 0 else o.matrix_parent_inverse
        bpy.context.view_layer.update();objs.append(o)
    return objs
def ghoul(name="ghoul"):
    g=Kirdar(name,dict(GHOUL,tint=(.9,.9,.92),eyeglow=(1.,.35,.05,6.),eyetint=(1.,.45,.1),rough=.42))
    co=baked(g.b);H={x.name[10:]:np.array(x.head_local) for x in g.arm.data.bones};g.H=dict(neck=H["Neck"][2],hip=H["LeftUpLeg"][2])
    skin(g);ribs(g);phata(g);t=teeth(g);g.objs+=t
    for k in("Tongue","Teeth"):                                   # munh ke andar andhera, gulabi nahi
        o=g.part.get(k)
        if o:
            M=bpy.data.materials.new("ghoul_"+k);M.use_nodes=True;q=M.node_tree.nodes["Principled BSDF"];q.inputs["Base Color"].default_value=(.10,.02,.02,1) if k=="Tongue" else (.38,.25,.06,1);q.inputs["Roughness"].default_value=.35
            o.data.materials.clear();o.data.materials.append(M)
    for o in t:o["k"]=name
    # ek aankh phati: baayen aankh bari
    e=g.part.get("Eyes")
    if e:
        sk=e.shape_key_add(name="phati",from_mix=False) if e.data.shape_keys else (e.shape_key_add(name="Basis"),e.shape_key_add(name="phati"))[1]
        c=np.array([v.co for v in e.data.vertices]);L=c[:,0]>0;cen=c[L].mean(0);n=c.copy();n[L]=cen+(c[L]-cen)*1.45;n[L,1]-=.004;sk.data.foreach_set("co",n.ravel());sk.value=1
    return g
def saya(name="saya",h=2.6):
    s=Kirdar(name,dict(gender=.5,age=.6,weight=0.,muscle=0.,height=1.,proportions=0.,skin="young_caucasian_male",hair=[],brow=None,tint=(.0,.0,.0),scale=h/1.9))
    M=bpy.data.materials.new("saya_m");M.use_nodes=True;p=M.node_tree.nodes["Principled BSDF"];p.inputs["Base Color"].default_value=(.003,.003,.004,1);p.inputs["Roughness"].default_value=1.;p.inputs["Specular IOR Level"].default_value=0
    for o in s.objs:
        if o.type=="MESH":
            o.data.materials.clear();o.data.materials.append(M)
            if o is not s.b:o.hide_render=True
    return s

def phata(g):
    """'phata' shape key: munh ke kone kaan ki taraf khinchte (mouthStretch wale nuqte)"""
    b=g.b;kb=b.data.shape_keys.key_blocks
    if "mouthStretchLeft" not in kb:return
    n=len(b.data.vertices);base=np.empty(n*3);kb[0].data.foreach_get("co",base);base=base.reshape(-1,3);d=np.zeros(n)
    for k in("mouthStretchLeft","mouthStretchRight","jawOpen"):
        c=np.empty(n*3);kb[k].data.foreach_get("co",c);d=np.maximum(d,np.linalg.norm(c.reshape(-1,3)-base,axis=1))
    w=np.clip(d/(d.max()+1e-9)*1.6,0,1)**.8;cx=0.;new=base.copy()
    new[:,0]+=np.sign(base[:,0])*w*(.018+.6*np.abs(base[:,0]-cx))*1.;new[:,1]+=w*.006;new[:,2]-=w*.004
    sk=b.shape_key_add(name="phata",from_mix=False);sk.data.foreach_set("co",new.ravel());sk.slider_max=2;print("PHATA nuqte",int((w>.2).sum()))
