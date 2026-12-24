"""Jagah (set), props aur roshni. Sab texture/props Poly Haven CC0 (fetch.py laata hai)."""
import bpy,os,numpy as np
from mathutils import Vector
LIB="lib"
def tex(name,size=2.,tint=(1,1,1),bump=1.,rough=1.):
    m=bpy.data.materials.new(name);m.use_nodes=True;N,K=m.node_tree.nodes,m.node_tree.links;b=N["Principled BSDF"];tc=N.new("ShaderNodeTexCoord");mp=N.new("ShaderNodeMapping");mp.inputs["Scale"].default_value=(1/size,)*3;K.new(tc.outputs["Object"],mp.inputs[0])
    def im(k,cs):
        p=f"{LIB}/{name}_{k}.jpg"
        if not os.path.exists(p):return None
        n=N.new("ShaderNodeTexImage");n.image=bpy.data.images.load(os.path.abspath(p));n.image.colorspace_settings.name=cs;n.projection="BOX";n.projection_blend=.2;K.new(mp.outputs[0],n.inputs[0]);return n.outputs[0]
    d=im("diff","sRGB");mx=N.new("ShaderNodeMix");mx.data_type="RGBA";mx.blend_type="MULTIPLY";mx.inputs[0].default_value=1;mx.inputs[7].default_value=(*tint,1);K.new(d,mx.inputs[6])
    # seelan ke daagh
    n=N.new("ShaderNodeTexNoise");n.inputs["Scale"].default_value=.7;n.inputs["Detail"].default_value=9;K.new(tc.outputs["Object"],n.inputs["Vector"]);r=N.new("ShaderNodeValToRGB");r.color_ramp.elements[0].position=.36;r.color_ramp.elements[0].color=(.34,.31,.27,1);r.color_ramp.elements[1].position=.6;K.new(n.outputs[0],r.inputs[0])
    m2=N.new("ShaderNodeMix");m2.data_type="RGBA";m2.blend_type="MULTIPLY";m2.inputs[0].default_value=.8;K.new(mx.outputs[2],m2.inputs[6]);K.new(r.outputs[0],m2.inputs[7]);K.new(m2.outputs[2],b.inputs["Base Color"])
    g=im("rough","Non-Color")
    if g:K.new(g,b.inputs["Roughness"])
    # box projection par normal map ghalat hota hai: us ki jagah tasveer se bump
    bp=N.new("ShaderNodeBump");bp.inputs["Strength"].default_value=.5*bump;bp.inputs["Distance"].default_value=.02;K.new(d,bp.inputs["Height"]);K.new(bp.outputs[0],b.inputs["Normal"]);return m
def box(name,a,b,m,bevel=.0):
    a,b=np.array(a,float),np.array(b,float);bpy.ops.mesh.primitive_cube_add(size=1,location=((a+b)/2).tolist());o=bpy.context.object;o.name=name;o.scale=(b-a).tolist();bpy.ops.object.transform_apply(location=True,scale=True);o.data.materials.append(m)
    if bevel:q=o.modifiers.new("b","BEVEL");q.width=bevel;q.segments=3
    return o
def prop(name,at,face=0,h=None,w=None,tag=None):
    """Poly Haven ka prop: h = oonchai ya w = sab se lambi taraf (meter)"""
    old=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=os.path.abspath(f"{LIB}/{name}/{name}.gltf"));new=[o for o in bpy.data.objects if o not in old]
    bpy.context.view_layer.update();P=np.array([list(o.matrix_world@Vector(c)) for o in new if o.type=="MESH" for c in o.bound_box]);lo,hi=P.min(0),P.max(0);s=h/(hi-lo)[2] if h else w/max(hi-lo) if w else 1.
    e=bpy.data.objects.new(tag or name,None);bpy.context.collection.objects.link(e);c=(lo+hi)/2
    for o in new:
        if o.parent not in new:o.parent=e;o.location=Vector(o.location)-Vector((c[0],c[1],lo[2]))
    e.scale=(s,)*3;e.location=at;e.rotation_euler=(0,0,np.radians(face));print("PROP",name,((hi-lo)*s).round(2),"tris",sum(len(o.data.polygons) for o in new if o.type=="MESH"));return e
def lamp(kind,name,at,energy,col,size=.1,to=None,**k):
    d=bpy.data.lights.new(name,kind);d.energy=energy;d.color=col
    if kind in("POINT","SPOT"):d.shadow_soft_size=size
    if kind=="AREA":d.size=size
    if kind=="SUN":d.angle=size
    for a,v in k.items():setattr(d,a,v)
    o=bpy.data.objects.new(name,d);bpy.context.collection.objects.link(o);o.location=at
    if to is not None:o.rotation_euler=(Vector(to)-Vector(at)).to_track_quat("-Z","Y").to_euler()
    return o
def world(col,s):
    w=bpy.data.worlds.new("w");bpy.context.scene.world=w;w.use_nodes=True;b=w.node_tree.nodes["Background"];b.inputs[0].default_value=(*col,1);b.inputs[1].default_value=s
def kamra(wall="worn_plaster_wall",floor="dirt_floor",wood="dark_wooden_planks"):
    """purana kamra: x -3..3, y -4..3. Darwaza peeche (y=3), khirki daayen (x=3) salakhon ke saath, chhat par shehteer"""
    W,F,D=tex(wall,2.4,(.80,.86,.82)),tex(floor,2.2,(.8,.72,.62)),tex(wood,1.2,(.55,.42,.32));t=.25
    box("farsh",(-3,-4,-.2),(3,3,0),F);box("chhat",(-3,-4,3),(3,3,3.2),D)
    box("d_left",(-3-t,-4,0),(-3,3,3),W);box("d_front",(-3,-4-t,0),(3,-4,3),W)
    box("d_b1",(-3,3,0),(-.1,3+t,3),W);box("d_b2",(1.0,3,0),(3,3+t,3),W);box("d_b3",(-.1,3,2.15),(1.0,3+t,3),W)
    box("d_r1",(3,-4,0),(3+t,-.6,3),W);box("d_r2",(3,.6,0),(3+t,3,3),W);box("d_r3",(3,-.6,0),(3+t,.6,1),W);box("d_r4",(3,-.6,2.2),(3+t,.6,3),W)
    for i in range(6):box(f"salakh{i}",(3.1,-.5+i*.2-.012,1),(3.124,-.5+i*.2+.012,2.2),D)
    for k,(a,b) in enumerate((((2.97,-.66,.94),(3.05,-.58,2.26)),((2.97,.58,.94),(3.05,.66,2.26)),((2.97,-.66,2.2),(3.05,.66,2.28)),((2.93,-.7,.92),(3.05,.7,1.0)))):box(f"chokhat{k}",a,b,D,.008)
    for i in range(5):box(f"shehteer{i}",(-3,-3.4+i*1.5,2.82),(3,-3.24+i*1.5,3),D,.01)
    for k,(a,b) in enumerate((((-.18,2.94,0),(-.08,3.06,2.23)),((.98,2.94,0),(1.08,3.06,2.23)),((-.18,2.94,2.13),(1.08,3.06,2.23)))):box(f"dchokhat{k}",a,b,D,.01)
    for i in range(5):box(f"takhta{i}",(-.08+i*.212,3.02,0),(-.08+i*.212+.206,3.07,2.13),D,.006)
    for z in(.45,1.65):box(f"patti{z}",(-.06,2.985,z),(.96,3.02,z+.13),D,.008)
