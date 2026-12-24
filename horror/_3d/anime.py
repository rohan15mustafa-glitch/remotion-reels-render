"""Anime 3D kirdar: VRoid CC0 model (chars/*.vrm) -> Cycles materials, rang badalna, bhoot banana."""
import bpy,os
Z=os.path.dirname(os.path.abspath(__file__))
def _img(m):
    try:
        x=m.vrm_addon_extension.mtoon1.pbr_metallic_roughness.base_color_texture.index.source
        if x:return x
    except Exception:pass
    im=[n.image for n in (m.node_tree.nodes if m.use_nodes else []) if n.type=="TEX_IMAGE" and n.image]
    return max(im,key=lambda i:i.size[0]*i.size[1]) if im else None
def _alpha(m):
    try:return m.vrm_addon_extension.mtoon1.alpha_mode
    except Exception:return "BLEND" if m.blend_method!="OPAQUE" else "OPAQUE"
class Anime:
    def __init__(s,name,d):
        """d: vrm, scale, tint{material shabd:(r,g,b)}, glow{shabd:(r,g,b,taqat)}, black (bhoot), rough"""
        old=set(bpy.data.objects);bpy.ops.import_scene.vrm(filepath=os.path.join(Z,"chars",d["vrm"]+".vrm"))
        s.objs=[o for o in bpy.data.objects if o not in old];s.arm=next(o for o in s.objs if o.type=="ARMATURE");s.arm.scale=(d.get("scale",1.),)*3
        s.arm["kirdar"]=name;s.name=name
        for o in s.objs:
            for i,m in enumerate(o.data.materials if o.type=="MESH" else []):
                if m and not m.name.startswith(name+"_"):o.data.materials[i]=s.mat(m,d)
            if o.type=="MESH":
                for p in o.data.polygons:p.use_smooth=True
                if not d.get("black"):q=o.modifiers.new("sub","SUBSURF");q.levels=0;q.render_levels=1
                else:
                    tx=bpy.data.textures.get("jhabar") or bpy.data.textures.new("jhabar","CLOUDS");tx.noise_scale=.035;tx.noise_depth=3
                    q=o.modifiers.new("jhabar","DISPLACE");q.texture=tx;q.strength=d.get("shaggy",.05);q.mid_level=.35
        print("ANIME",name,len(s.objs),[b.name for b in s.arm.data.bones if "Bip_C" in b.name][:8],[(o.name,len(o.data.shape_keys.key_blocks)) for o in s.objs if o.type=="MESH" and o.data.shape_keys])
    def mat(s,m,d):
        n=m.name;im=_img(m);al=_alpha(m);M=bpy.data.materials.new(s.name+"_"+n);M.use_nodes=True;N,K=M.node_tree.nodes,M.node_tree.links;b=N["Principled BSDF"]
        skin="SKIN" in n;eye="EYE" in n or "Eyeline" in n or "Eyelash" in n or "Brow" in n
        b.inputs["Roughness"].default_value=d.get("rough",.55);b.inputs["Specular IOR Level"].default_value=.35 if not eye else .6
        col=None
        if im:t=N.new("ShaderNodeTexImage");t.image=im;t.interpolation="Cubic";col=t.outputs["Color"]
        if al!="OPAQUE" and im:K.new(t.outputs["Alpha"],b.inputs["Alpha"]);M.blend_method="HASHED" if hasattr(M,"blend_method") else None
        for k,v in d.get("tint",{}).items():
            if k in n and col is not None:
                mx=N.new("ShaderNodeMix");mx.data_type="RGBA";mx.blend_type="MULTIPLY";mx.inputs[0].default_value=1;K.new(col,mx.inputs[6]);mx.inputs[7].default_value=(*v,1);col=mx.outputs[2]
        if d.get("black") and not ("Iris" in n or "Highlight" in n or "EyeWhite" in n):
            col=None;b.inputs["Base Color"].default_value=(.012,.010,.012,1);b.inputs["Roughness"].default_value=.7
        if col is not None:K.new(col,b.inputs["Base Color"])
        if skin and not d.get("black"):b.inputs["Subsurface Weight"].default_value=.12;b.inputs["Subsurface Radius"].default_value=(1,.4,.25);b.inputs["Subsurface Scale"].default_value=.02
        for k,v in d.get("glow",{}).items():
            if k in n:
                b.inputs["Emission Color"].default_value=(*v[:3],1);b.inputs["Emission Strength"].default_value=v[3]
                if d.get("black"):b.inputs["Base Color"].default_value=(*v[:3],1)
        if "Highlight" in n and col is not None:K.new(col,b.inputs["Emission Color"]);b.inputs["Emission Strength"].default_value=.8
        return M
