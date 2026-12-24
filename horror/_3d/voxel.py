"""Blocky (voxel) duniya code se: har cube ka apna rang, ek mesh mein (tez render)."""
import bpy,bmesh,numpy as np
_M={}
def vmat(name,rough=.8,emit=0.,wet=False):
    if name in _M:return _M[name]
    m=bpy.data.materials.new(name);m.use_nodes=True;N,K=m.node_tree.nodes,m.node_tree.links;b=N["Principled BSDF"];a=N.new("ShaderNodeAttribute");a.attribute_name="col";a.attribute_type="GEOMETRY"
    tc=N.new("ShaderNodeTexCoord");n=N.new("ShaderNodeTexNoise");n.inputs["Scale"].default_value=9;n.inputs["Detail"].default_value=4;K.new(tc.outputs["Object"],n.inputs["Vector"])
    mx=N.new("ShaderNodeMix");mx.data_type="RGBA";mx.blend_type="MULTIPLY";mx.inputs[0].default_value=.35;K.new(a.outputs["Color"],mx.inputs[6]);K.new(n.outputs["Color"],mx.inputs[7]);K.new(mx.outputs[2],b.inputs["Base Color"])
    b.inputs["Roughness"].default_value=rough
    if wet:
        w=N.new("ShaderNodeTexNoise");w.inputs["Scale"].default_value=.9;w.inputs["Detail"].default_value=3;K.new(tc.outputs["Object"],w.inputs["Vector"]);r=N.new("ShaderNodeMapRange");r.inputs[1].default_value=.42;r.inputs[2].default_value=.58;r.inputs[3].default_value=.05;r.inputs[4].default_value=.6;K.new(w.outputs["Fac"],r.inputs[0]);K.new(r.outputs[0],b.inputs["Roughness"])
    if emit:K.new(a.outputs["Color"],b.inputs["Emission Color"]);b.inputs["Emission Strength"].default_value=emit
    bv=N.new("ShaderNodeBevel");bv.inputs["Radius"].default_value=.012;K.new(bv.outputs[0],b.inputs["Normal"]);_M[name]=m;return m
class Vox:
    """V.add(x,y,z, rang, naap) ... V.make('naam', material) - har cube ek alag block"""
    def __init__(s,size=.25,seed=1):s.s=size;s.c=[];s.r=np.random.default_rng(seed)
    def add(s,x,y,z,col,sz=None,var=.12):
        v=1+s.r.uniform(-var,var);s.c.append(((x,y,z),tuple(min(1,max(0,c*v)) for c in col),sz or (s.s,)*3))
    def fill(s,a,b,col,var=.12,keep=1.,step=None):
        st=step or s.s;X=np.arange(a[0],b[0]-1e-6,st);Y=np.arange(a[1],b[1]-1e-6,st);Zs=np.arange(a[2],b[2]-1e-6,st)
        for x in X:
            for y in Y:
                for z in Zs:
                    if keep>=1 or s.r.random()<keep:s.add(x+st/2,y+st/2,z+st/2,col,(st,)*3,var)
    def make(s,name,mat):
        me=bpy.data.meshes.new(name);bm=bmesh.new();cols=[]
        for (x,y,z),c,(a,b,h) in s.c:
            r=bmesh.ops.create_cube(bm,size=1.)["verts"]
            for v in r:v.co.x=x+v.co.x*a;v.co.y=y+v.co.y*b;v.co.z=z+v.co.z*h
            cols+= [c]*6
        bm.to_mesh(me);bm.free();at=me.color_attributes.new("col","FLOAT_COLOR","FACE")
        at.data.foreach_set("color",np.array([(*c,1) for c in cols],np.float32).ravel());me.materials.append(mat)
        o=bpy.data.objects.new(name,me);bpy.context.collection.objects.link(o);s.c=[];return o
