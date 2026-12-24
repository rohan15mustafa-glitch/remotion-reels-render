"""blender -b -P probe_rigs.py -- <blend> <naam> <out folder>: rig ki jaanch + tasveerein"""
import bpy,sys,os,json,math
a=sys.argv[sys.argv.index("--")+1:];f,n,out=a;os.makedirs(out,exist_ok=True)
bpy.ops.wm.open_mainfile(filepath=f);S=bpy.context.scene;R={"file":f,"scenes":[s.name for s in bpy.data.scenes],"engine":S.render.engine}
R["collections"]=[c.name for c in bpy.data.collections][:60]
R["objects"]=[(o.name,o.type,len(o.data.shape_keys.key_blocks) if o.type=="MESH" and o.data.shape_keys else 0,[m.type for m in o.modifiers][:8]) for o in bpy.data.objects][:150]
for o in bpy.data.objects:
    if o.type=="ARMATURE":
        b=[x.name for x in o.pose.bones];R.setdefault("rigs",{})[o.name]=dict(n=len(b),props=[k for k in o.keys()][:40],
          DEF=[x for x in b if x.startswith("DEF")][:120],ctl=[x for x in b if not x.startswith(("DEF","MCH","ORG","ORG-","VIS","WGT"))][:400],
          boneprops={x.name:[k for k in x.keys()] for x in o.pose.bones if len(x.keys())}, )
R["actions"]=[(x.name,bool(x.asset_data)) for x in bpy.data.actions][:300]
R["pose_assets"]={x.name:sorted({fc.data_path.split('"')[1] for fc in (x.fcurves if hasattr(x,"fcurves") else []) if '"' in fc.data_path})[:60] for x in bpy.data.actions if x.asset_data}
R["shapes"]={o.name:[k.name for k in o.data.shape_keys.key_blocks][:200] for o in bpy.data.objects if o.type=="MESH" and o.data.shape_keys}
R["texts"]=[t.name for t in bpy.data.texts];R["images"]=len(bpy.data.images);R["libs"]=[l.filepath for l in bpy.data.libraries]
R["addons_needed"]=[t.name for t in bpy.data.texts if t.name.endswith(".py")]
for o in bpy.data.objects:
    if o.type=="ARMATURE":
        open(f"{out}/{n}_{o.name}_bones.txt","w").write("\n".join(f"{b.name}\t{b.parent.name if b.parent else '-'}\t{b.rotation_mode}\t{len(b.constraints)}\t{tuple(round(x,3) for x in o.data.bones[b.name].head_local)}\t{b.bone.use_deform}" for b in o.pose.bones))
json.dump(R,open(f"{out}/{n}.json","w"),indent=1)
# tasveer: saamne se
import mathutils
ms=[o for o in S.objects if o.type=="MESH" and o.visible_get()]
if ms:
    P=[o.matrix_world@mathutils.Vector(c) for o in ms for c in o.bound_box];lo=mathutils.Vector([min(p[i] for p in P) for i in range(3)]);hi=mathutils.Vector([max(p[i] for p in P) for i in range(3)]);c=(lo+hi)/2;h=hi.z-lo.z
    cam=bpy.data.objects.new("pc",bpy.data.cameras.new("pc"));S.collection.objects.link(cam);S.camera=cam
    for k,(pos,to,lens) in enumerate(((c+mathutils.Vector((0,-h*1.6,0)),c,50),(mathutils.Vector((c.x,lo.y-h*.35,hi.z-h*.07)),mathutils.Vector((c.x,c.y,hi.z-h*.08)),60))):
        cam.location=pos;cam.rotation_euler=(to-pos).to_track_quat("-Z","Y").to_euler();cam.data.lens=lens
        S.render.engine="CYCLES";S.cycles.samples=24;S.render.image_settings.file_format="PNG";S.cycles.use_denoising=True;S.render.resolution_x,S.render.resolution_y=960,540;S.render.resolution_percentage=100
        if not any(o.type=="LIGHT" and o.visible_get() for o in S.objects):
            l=bpy.data.objects.new("pl",bpy.data.lights.new("pl","SUN"));l.data.energy=3;l.rotation_euler=(.9,0,.5);S.collection.objects.link(l)
        S.render.filepath=f"{out}/{n}_{k}.png";bpy.ops.render.render(write_still=True)
print("PROBE OK",n)
