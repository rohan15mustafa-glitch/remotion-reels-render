import sys,glob,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from mp import AssetService,LocationService
for z in sorted(glob.glob(sys.argv[-1]+"/*.zip")):
    r=AssetService.install_asset_pack_zip(z,LocationService.get_user_data(),"FIX");print("PACK",os.path.basename(z),r[:3])
    assert r[0],r
