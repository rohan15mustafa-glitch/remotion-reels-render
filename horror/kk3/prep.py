import zipfile,sys,cv2,numpy as np
names="rzbreak sphone sbat rpages rkneel rflint bsad sayapoint inside7b bones chute larder railblood cartslope phonelow handbones tinbox knot choke spark flintdark batblood scratch glick cartcrash rockarm rockfinger slip k1wrist k2tied k3shadow k3wall k4palm sdrag".split()
z=zipfile.ZipFile(sys.argv[1]);fs=[i.filename for i in z.infolist()][::-1];assert len(fs)==len(names),len(fs)
for n,f in zip(names,fs):cv2.imwrite(f"src9/{n}.jpg",cv2.resize(cv2.imdecode(np.frombuffer(z.read(f),np.uint8),1),(1344,756),interpolation=cv2.INTER_AREA),[1,96])
print("ok")
