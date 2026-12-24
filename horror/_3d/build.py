"""blender -b -P build.py -- <film folder>: kirdar + set -> scene.blend"""
import sys,os
Z=os.path.dirname(os.path.abspath(__file__));d=os.path.abspath(sys.argv[-1]);sys.path[:0]=[Z,d];os.chdir(d)
import bpy
bpy.ops.wm.read_homefile(use_empty=True,use_factory_startup=False)
import mahol,film
film.build_set(mahol)
for n,k in film.CAST.items():
    if "vrm" in k:import anime;c=anime.Anime(n,k)
    elif "studio" in k:
        import studio_rig,glob;f=sorted(glob.glob(os.path.join(d,"rigs",k["studio"],"**","*.blend"),recursive=True))[0];c=studio_rig.Studio(n,k,f)
    elif k.get("ghoul"):import ghoul;c=ghoul.ghoul(n)
    elif k.get("saya"):import ghoul;c=ghoul.saya(n,k.get("h",2.6))
    else:import kirdar;c=kirdar.Kirdar(n,k)
    if hasattr(film,"after_char"):film.after_char(n,c)
    for o in c.objs:o["k"]=n
if hasattr(film,"after_build"):film.after_build(bpy)
for im in bpy.data.images:                               # jo file mili hi nahi, use pack mat karo (warna pack_all fail)
    if not im.packed_file and im.source=="FILE" and not os.path.exists(bpy.path.abspath(im.filepath)):print("TASVEER nahi",im.name);im.filepath=""
try:bpy.ops.file.pack_all()
except Exception as e:print("PACK masla",e);bpy.ops.wm.save_as_mainfile(filepath=os.path.join(d,"scene.blend"),compress=True);print("BUILD OK")
