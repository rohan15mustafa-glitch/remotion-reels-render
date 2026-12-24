"""MPFB ke andar ke services (extension ka naam har jagah alag hota hai, is liye dhoond kar)"""
import sys,importlib,bpy
if not any(m.endswith("mpfb.services.humanservice") for m in sys.modules):bpy.ops.preferences.addon_enable(module="bl_ext.user_default.mpfb")
def _g(p,k):
    for m in list(sys.modules):
        if m.endswith(p):return getattr(importlib.import_module(m),k)
    raise ImportError(p)
HumanService=_g("mpfb.services.humanservice","HumanService");TargetService=_g("mpfb.services.targetservice","TargetService")
AssetService=_g("mpfb.services.assetservice","AssetService");LocationService=_g("mpfb.services.locationservice","LocationService")
FaceService=_g("mpfb.services.faceservice","FaceService")
