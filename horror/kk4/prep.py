import zipfile,sys,cv2,numpy as np
names="rwound rfinal rbed scough sgrass bbones bspread gback gturn fogend threshold phonefloor pole firewave doorsmoke ceillight ladder sunrise gatejeep bedroom thumb phone3 jersey sparkback knotcut geyeflick bonelift gdrool shoulder gfoot gpass humaneye burnhand burnpaper memcard clock k1arm silspread k2tear bchoke k3burn bfire".split()
z=zipfile.ZipFile(sys.argv[1]);fs=[i.filename for i in z.infolist()][::-1];assert len(fs)==len(names),len(fs)
for n,f in zip(names,fs):cv2.imwrite(f"src9/{n}.jpg",cv2.resize(cv2.imdecode(np.frombuffer(z.read(f),np.uint8),1),(1344,756),interpolation=cv2.INTER_AREA),[1,96])
print("ok")
