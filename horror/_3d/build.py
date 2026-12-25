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
_miss=0
for _im in list(bpy.data.images):
    if _im.packed_file or _im.source not in("FILE","SEQUENCE","TILED"):continue
    try:_im.pack()
    except Exception:_miss+=1
for _lib in (getattr(bpy.data,"fonts",[]),getattr(bpy.data,"sounds",[])):
    for _x in _lib:
        try:_x.packed_file or _x.pack()
        except Exception:_miss+=1
print("PACK: gum files",_miss);bpy.ops.wm.save_as_mainfile(filepath=os.path.join(d,"scene.blend"),compress=True);print("BUILD OK")
