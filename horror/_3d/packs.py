import sys,glob,os,zipfile
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from mp import AssetService,LocationService
for z in sorted(glob.glob(sys.argv[-1]+"/*.zip")):
    q=AssetService.check_asset_pack_zip(z);f=zipfile.ZipFile(z);print("PACK",os.path.basename(z),q,sorted({n.split("/")[0] for n in f.namelist()}))
    f.extractall(LocationService.get_user_data())
