"""python studio.py <slug/vN> <folder>: Blender Studio ka muft (CC-BY) kirdar download (page cookie + referer zaroori)"""
import sys,os,re,urllib.request,http.cookiejar,zipfile,time
slug,out=sys.argv[1],sys.argv[2];os.makedirs(out,exist_ok=True);n=slug.split("/")[0]
if any(f.endswith(".blend") for f in os.listdir(out)):sys.exit(print("pehle se hai",n))
cj=http.cookiejar.CookieJar();op=urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cj));UA={"User-Agent":"Mozilla/5.0 (X11; Linux) horror3d-builder"}
page=f"https://studio.blender.org/characters/{slug}/"
for k in range(6):
    try:
        h=op.open(urllib.request.Request(page,headers=UA),timeout=60).read().decode("utf-8","replace");L=re.findall(r'/download-source/[^"]+',h);assert L
        u=L[0];r=op.open(urllib.request.Request("https://studio.blender.org"+u,headers={**UA,"Referer":page}),timeout=600);b=r.read();break
    except Exception as e:err=e;time.sleep(5+5*k)
else:raise SystemExit(f"{n}: {err}")
f=os.path.join(out,n+os.path.splitext(u)[1]);open(f,"wb").write(b);print(n,len(b)//1e6,"MB",u)
if f.endswith(".zip"):
    zipfile.ZipFile(f).extractall(out);os.remove(f)
print([os.path.relpath(os.path.join(a,x),out) for a,_,y in os.walk(out) for x in y if x.endswith(".blend")])
