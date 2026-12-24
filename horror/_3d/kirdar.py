"""3D insaan/bhoot: MPFB (MakeHuman) + rig + munh ki 15 shaklein + 52 chehre ke taasurat + shalwar kameez (code se)."""
import bpy,bmesh,os,numpy as np
from mp import *
from harkat import Rig
def find(n,d):
    p=AssetService.find_asset_absolute_path(n,asset_subdir=d)
    if p:return p
    for r in AssetService.get_asset_roots(d):
        for q,_,f in os.walk(r):
            if n in f:return os.path.join(q,n)
    raise SystemExit(f"asset nahi mila: {d}/{n}")
def mat(name,col,rough=.85,bump=.25,scale=60,dirt=.35,sheen=.3):
    m=bpy.data.materials.new(name);m.use_nodes=True;N,K=m.node_tree.nodes,m.node_tree.links;b=N["Principled BSDF"];b.inputs["Roughness"].default_value=rough;b.inputs["Sheen Weight"].default_value=sheen
    tc=N.new("ShaderNodeTexCoord");n1=N.new("ShaderNodeTexNoise");n1.inputs["Scale"].default_value=3.5;n1.inputs["Detail"].default_value=8;K.new(tc.outputs["Object"],n1.inputs["Vector"])
    r=N.new("ShaderNodeValToRGB");r.color_ramp.elements[0].position=.35;r.color_ramp.elements[1].position=.65;r.color_ramp.elements[0].color=(*[c*(1-dirt) for c in col],1);r.color_ramp.elements[1].color=(*col,1);K.new(n1.outputs["Fac"],r.inputs[0]);K.new(r.outputs[0],b.inputs["Base Color"])
    f=N.new("ShaderNodeTexNoise");f.inputs["Scale"].default_value=7;f.inputs["Detail"].default_value=3;f.inputs["Distortion"].default_value=1.6;mp=N.new("ShaderNodeMapping");mp.inputs["Scale"].default_value=(1.6,1.6,.45);K.new(tc.outputs["Object"],mp.inputs[0]);K.new(mp.outputs[0],f.inputs["Vector"])
    w=N.new("ShaderNodeTexNoise");w.inputs["Scale"].default_value=scale*6;K.new(tc.outputs["Object"],w.inputs["Vector"])
    b1=N.new("ShaderNodeBump");b1.inputs["Strength"].default_value=bump*.9;b1.inputs["Distance"].default_value=.035;K.new(f.outputs["Fac"],b1.inputs["Height"])
    b2=N.new("ShaderNodeBump");b2.inputs["Strength"].default_value=.25;b2.inputs["Distance"].default_value=.002;K.new(w.outputs["Fac"],b2.inputs["Height"]);K.new(b1.outputs[0],b2.inputs["Normal"]);K.new(b2.outputs[0],b.inputs["Normal"]);return m
def baked(b):
    k=b.shape_key_add(name="_mix",from_mix=True);c=np.empty(len(k.data)*3);k.data.foreach_get("co",c);b.shape_key_remove(k);return c.reshape(-1,3)
def piece(b,co,keep,off,name,m,smooth=2,thick=.004,cut=None):
    """jism ke gird bane kapron ke dhanche se kapra: keep = nuqte, off(co) = kitna dheela"""
    o=b.copy();o.data=b.data.copy();o.name=name;bpy.context.collection.objects.link(o)
    if o.data.shape_keys:o.shape_key_clear()
    o.data.vertices.foreach_set("co",co.ravel());o.modifiers.clear() if 0 else [o.modifiers.remove(x) for x in list(o.modifiers) if x.type=="MASK"]
    q=bmesh.new();q.from_mesh(o.data);q.verts.ensure_lookup_table();ks=set(np.nonzero(keep)[0].tolist());bmesh.ops.delete(q,geom=[v for v in q.verts if v.index not in ks],context="VERTS")
    q.normal_update();d=[(v,v.normal.copy()*off(v.co)) for v in q.verts]
    for v,x in d:v.co+=x
    for _ in range(smooth):bmesh.ops.smooth_vert(q,verts=[v for v in q.verts if not v.is_boundary],factor=.5,use_axis_x=True,use_axis_y=True,use_axis_z=True)
    for f in q.faces:f.smooth=True;f.material_index=0
    q.to_mesh(o.data);q.free();o.data.materials.clear();o.data.materials.append(m)
    s=o.modifiers.new("sub","SUBSURF");s.levels=s.render_levels=1;t=o.modifiers.new("mota","SOLIDIFY");t.thickness=thick;t.offset=1;return o
class Kirdar:
    def __init__(s,name,d):
        """d: gender 0-1, age (0 bacha .5 jawan 1 buzurg), weight, muscle, height, skin, hair, targets{}, kameez, shalwar, dupatta, scale, bhoot"""
        s.name,s.d=name,d;m=TargetService.get_default_macro_info_dict()
        for k in("gender","age","weight","muscle","height","proportions"):
            if k in d:m[k]=d[k]
        m["race"]=d.get("race",dict(asian=.42,caucasian=.48,african=.10));old=set(bpy.data.objects)
        b=s.b=HumanService.create_human(macro_detail_dict=m);T=LocationService.get_mpfb_data("targets")
        for k,v in d.get("targets",{}).items():
            g=k.split("/")
            for f in([g[1]] if not g[1].startswith("*") else ["l"+g[1][1:],"r"+g[1][1:]]):TargetService.load_target(b,os.path.join(T,g[0],f+".target.gz"),weight=v,name=f)
        HumanService.set_character_skin(find(d["skin"]+".mhmat","skins"),b,skin_type="MAKESKIN");HumanService.add_builtin_rig(b,"mixamo");s.arm=b.parent
        co=baked(b);H={x.name[10:]:np.array(x.head_local) for x in s.arm.data.bones};z=co[:,2];x=np.abs(co[:,0]);i=np.arange(len(co))
        neck,hip,knee,ank=H["Neck"][2],H["LeftUpLeg"][2],H["LeftLeg"][2],H["LeftFoot"][2];wr=abs(H["LeftHand"][0]);h=z[:13380].max();print("NAAP",name,dict(neck=neck,hip=hip,knee=knee,ank=ank,wr=wr,h=h))
        ti,sk,hr=(i>=15328)&(i<=18001),(i>=18002)&(i<=18721),(i>=18722)&(i<=19149);print("tights z",z[ti].min(),z[ti].max(),x[ti].max(),"skirt",z[sk].min(),z[sk].max(),"hair",z[hr].min(),z[hr].max(),co[hr][:,1].min(),co[hr][:,1].max())
        P=[("eyes","high-poly","Eyes"),("eyebrows",d.get("brow","eyebrow001"),"Eyebrows"),("eyelashes","eyelashes01","Eyelashes"),("teeth","teeth_base","Teeth"),("tongue","tongue01","Tongue")]
        for h_ in d.get("hair",()):P.append((*h_.split("/"),"Hair"))
        s.part={}
        for sub,f,ty in P:
            if f:s.part[ty if ty not in s.part else ty+"2"]=HumanService.add_mhclo_asset(find(f+".mhclo",sub),b,asset_type=ty)
        FaceService.load_targets(b,load_microsoft_visemes=False,load_meta_visemes=True,load_arkit_faceunits=True);FaceService.interpolate_targets(b)
        L=d.get("dheela",1.);s.cloth=[]
        if "kameez" in d:
            km=mat(name+"_kameez",d["kameez"],dirt=d.get("dirt",.35));hem=knee-.06*h/1.7
            up=ti&(z>hip-.05)&(z<neck+.035)&(x<wr-.015);s.cloth.append(piece(b,co,up,lambda c:L*(.005+.010*np.clip((neck-.12-c.z)/.4,0,1)),name+"_kameez",km))
            lo=sk&(z>hem);s.cloth.append(piece(b,co,lo,lambda c:L*(.014+.02*np.clip((hip-c.z)/.4,0,1)),name+"_daaman",km))
            sm=mat(name+"_shalwar",d.get("shalwar",d["kameez"]),dirt=d.get("dirt",.35));leg=ti&(z<hip+.10)&(z>ank+.035)
            s.cloth.append(piece(b,co,leg,lambda c:L*(.012+.045*np.sin(np.pi*np.clip((c.z-ank)/(hip-ank),0,1))**.7),name+"_shalwar",sm,smooth=3))
            g=b.vertex_groups["body"];hd=(i<13380)&(z<neck-.015)&(z>ank+.07)&(x<wr-.05);g.remove(np.nonzero(hd)[0].tolist())
        if "dupatta" in d:
            dm=mat(name+"_dupatta",d["dupatta"],dirt=.3);fr=co[hr][:,1].min();s.cloth.append(piece(b,co,hr,lambda c:.012,name+"_dupatta",dm,smooth=2))
        s.arm.scale=(d.get("scale",1.),)*3;s.tune()
        for o in set(bpy.data.objects)-old:
            for md in o.modifiers:
                if md.type=="SUBSURF":md.levels=0;md.render_levels=1
        if "SUBSURF" not in [q.type for q in b.modifiers]:q=b.modifiers.new("sub","SUBSURF");q.levels=0;q.render_levels=1
        s.objs=[o for o in bpy.data.objects if o not in old];s.arm["kirdar"]=name;s.b["kirdar_b"]=name;s.rig=Rig(s.arm)
    def tune(s):
        d=s.d
        for o in [s.b,*s.part.values()]:
            for m in o.data.materials:
                if not m or not m.use_nodes:continue
                N,K=m.node_tree.nodes,m.node_tree.links
                for p in [n for n in N if n.type=="BSDF_PRINCIPLED"]:
                    if o is s.b:
                        p.inputs["Roughness"].default_value=d.get("rough",.48);p.inputs["Subsurface Weight"].default_value=d.get("sss",.18);p.inputs["Subsurface Radius"].default_value=(1,.35,.2);p.inputs["Subsurface Scale"].default_value=.012;p.inputs["Specular IOR Level"].default_value=.45
                        tc=N.new("ShaderNodeTexCoord");n=N.new("ShaderNodeTexNoise");n.inputs["Scale"].default_value=d.get("pore",260);n.inputs["Detail"].default_value=6;K.new(tc.outputs["Object"],n.inputs["Vector"]);bp=N.new("ShaderNodeBump");bp.inputs["Strength"].default_value=d.get("skinbump",.12);bp.inputs["Distance"].default_value=.004;K.new(n.outputs["Fac"],bp.inputs["Height"]);K.new(bp.outputs[0],p.inputs["Normal"])
                    t=d.get("tint" if o is s.b else "hairtint" if o in [v for k,v in s.part.items() if k.startswith(("Hair","Eyeb"))] else "_")
                    if o is s.part.get("Eyes"):p.inputs["Roughness"].default_value=.05;t=d.get("eyetint")
                    if t:
                        i=p.inputs["Base Color"];mx=N.new("ShaderNodeMix");mx.data_type="RGBA";mx.blend_type="MULTIPLY";mx.inputs[0].default_value=1;mx.inputs[7].default_value=(*t,1)
                        if i.links:K.new(i.links[0].from_socket,mx.inputs[6])
                        else:mx.inputs[6].default_value=i.default_value
                        K.new(mx.outputs[2],i)
                    if o is s.part.get("Eyes") and d.get("eyeglow"):p.inputs["Emission Color"].default_value=(*d["eyeglow"][:3],1);p.inputs["Emission Strength"].default_value=d["eyeglow"][3]
