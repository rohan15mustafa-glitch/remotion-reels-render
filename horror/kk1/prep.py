import zipfile,sys,os,cv2,numpy as np
Z=sys.argv[1];D=sys.argv[2]
names="saad svlog sscared swalk sground sback rida rtorch rcry rwalk rcount rback raza rzswing rzscared rzwalk rzhand rzback baba blow bpoint bwalk bback hand handdust gstand gscream gcrawl ghang glunge eye teeth fingers saya sayabend tunnel road jeep gate mouth liftdown rails helmets cage helmets2 crack cage2 vent sunlight boulders wall board lock helmrow cable battooth phone nvscreen nvghoul palm drops calfnails calfwound cabledrip".split()
z=zipfile.ZipFile(Z);fs=[i.filename for i in z.infolist()][::-1];assert len(fs)==len(names)==64
for n,f in zip(names,fs):
    m=cv2.resize(cv2.imdecode(np.frombuffer(z.read(f),np.uint8),1),(1344,756),interpolation=cv2.INTER_AREA)
    if n=="sayabend":
        c=np.median(m[6:60,6:60].reshape(-1,3),0);m[440:,:520]=c
    cv2.imwrite(f"src9/{n}.jpg",m,[1,96])
print("ok")
