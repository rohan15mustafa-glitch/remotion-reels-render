import zipfile,sys,cv2,numpy as np
names="rzsleep rzhurt rzlast slantern sreg rpage rangry btired gburn gceil restroom stairs cupboard gallery door7 inside7 lantern flint calendar regcover reglines regpage meter latch doorgap tapfing handprint camscreen gdoor k1bite k1wall k2lantern k2burn k3tie".split()
z=zipfile.ZipFile(sys.argv[1]);fs=[i.filename for i in z.infolist()][::-1];assert len(fs)==len(names),len(fs)
for n,f in zip(names,fs):cv2.imwrite(f"src9/{n}.jpg",cv2.resize(cv2.imdecode(np.frombuffer(z.read(f),np.uint8),1),(1344,756),interpolation=cv2.INTER_AREA),[1,96])
print("ok")
