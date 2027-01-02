"""Asli tasveerein: Openverse API (cc0/pdm/by/by-sa) -> workspace/<vid>/cand/<key>_<n>.jpg + sheet; phir: python v1226_ov.py pick naam=key_n ..."""
import json,sys,time,io,urllib.parse,urllib.request
from pathlib import Path
from PIL import Image,ImageDraw
V="v1226";W=Path(f"../workspace/{V}/cand");W.mkdir(parents=True,exist_ok=True);UA={"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) EditHelper/1.0"}
def get(u): return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=40).read()
def search(Q):
    """Wikipedia ka File: search (Commons samet), sirf free license."""
    import re
    M=W/"meta.json";meta=json.loads(M.read_text()) if M.exists() else {}
    for k,q in Q.items():
        if any(x.startswith(k+"_") for x in meta): continue
        p=[]
        for a in range(4):
            try:
                d=json.loads(get("https://en.wikipedia.org/w/api.php?"+urllib.parse.urlencode(dict(action="query",format="json",generator="search",gsrnamespace=6,gsrsearch=q+" filetype:bitmap",gsrlimit=12,prop="imageinfo",iiprop="url|extmetadata|size",iiurlwidth=2560))))
                p=sorted(d.get("query",{}).get("pages",{}).values(),key=lambda x:x["index"]);break
            except Exception as e: print(k,"ERR",str(e)[:60],flush=True);time.sleep(10*(a+1))
        n=0
        for x in p:
            if n==4: break
            ii=(x.get("imageinfo") or [{}])[0];m=ii.get("extmetadata",{});lic=m.get("LicenseShortName",{}).get("value","")
            if not ii or ii["width"]<1800 or ii["width"]<ii["height"]*1.1: continue
            if m.get("NonFree",{}).get("value") or not re.search(r"public domain|^pd|cc0|cc by|fal|attribution",lic,re.I) or re.search(r"\bnc\b|-nc|\bnd\b|-nd",lic,re.I): continue
            try: im=Image.open(io.BytesIO(get(ii.get("thumburl") or ii["url"]))).convert("RGB")
            except Exception as e: time.sleep(4);continue
            im.save(W/f"{k}_{n}.jpg",quality=93)
            meta[f"{k}_{n}"]=dict(lic=lic,artist=re.sub("<[^>]+>","",m.get("Artist",{}).get("value","")).strip()[:50],title=x["title"],src="Wikimedia Commons");n+=1;time.sleep(1)
        M.write_text(json.dumps(meta));print(k,n,flush=True);time.sleep(1.5)
def sheet(keys,out):
    s=Image.new("RGB",(1920,-(-len(keys)//2)*135))
    for i,k in enumerate(keys):
        for n in range(4):
            f=W/f"{k}_{n}.jpg"
            if f.exists():
                im=Image.open(f);im.thumbnail((238,133));ImageDraw.Draw(im).text((3,3),f"{k} {n}",fill="yellow",stroke_width=2,stroke_fill="black");s.paste(im,(i%2*960+n*240,i//2*135))
    s.save(out,quality=82)
def pick(ps):
    meta=json.loads((W/"meta.json").read_text());C=Path(f"public/{V}img/credits.json");cr=json.loads(C.read_text(encoding="utf-8"))
    for p in ps:
        k,c=p.split("=");m=meta[c]
        im=Image.open(W/f"{c}.jpg").convert("RGB")
        im.thumbnail((2560,2560));im.save(f"public/{V}img/{k}.jpg",quality=93);cr[k]={"file":m["title"],"license":m["lic"],"artist":m["artist"],"src":m["src"]};print(k,im.size,m["lic"],m["artist"],flush=True)
    C.write_text(json.dumps(cr,ensure_ascii=False,indent=1),encoding="utf-8")
if sys.argv[1]=="pick": pick(sys.argv[2:])
else:
    Q=json.loads(Path(sys.argv[2]).read_text());search(Q);sheet(list(Q),sys.argv[3])
