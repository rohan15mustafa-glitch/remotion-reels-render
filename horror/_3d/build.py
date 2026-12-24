"""blender -b -P build.py -- <film folder>: kirdar + set -> scene.blend"""
import sys,os
Z=os.path.dirname(os.path.abspath(__file__));d=os.path.abspath(sys.argv[-1]);sys.path[:0]=[Z,d];os.chdir(d)
import bpy
bpy.ops.wm.read_homefile(use_empty=True,use_factory_startup=False)
import kirdar,mahol,film
film.build_set(mahol)
for n,k in film.CAST.items():
    c=kirdar.Kirdar(n,k)
    for o in c.objs:o["k"]=n
bpy.ops.file.pack_all();bpy.ops.wm.save_as_mainfile(filepath=os.path.join(d,"scene.blend"),compress=True);print("BUILD OK")
