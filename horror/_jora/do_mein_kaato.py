"""Jore wali image ko safed lakeer par 2 mein kaato.
python data/do_mein_kaato.py <image ya folder> <naya folder>  ->  naam_1.png (oopar), naam_2.png (neeche)"""
import sys,os,glob
import numpy as np
from PIL import Image
src,out=sys.argv[1:3]; os.makedirs(out,exist_ok=True)
fs=sorted(sum((glob.glob(os.path.join(src,'*.'+e)) for e in('png','jpg','jpeg','webp')),[])) if os.path.isdir(src) else [src]
for f in fs:
    n=os.path.splitext(os.path.basename(f))[0]; im=Image.open(f).convert('RGB'); a=np.asarray(im).min(2); h=len(a)
    if im.width/im.height>1.5: print(n,'chori image hai, jora nahi: chhori'); continue
    s=int(h*.42); w=(a[s:int(h*.58)]>205).mean(1); ok=np.where(w>.9)[0]
    if not len(ok): print(n,'LAKEER NAHI MILI: dobara banwao ya haath se dekho'); continue
    c=ok[np.argmin(abs(ok+s-h/2))]; t=b=c
    while t>0 and w[t-1]>.5:t-=1
    while b<len(w)-1 and w[b+1]>.5:b+=1
    m=max(2,h//400); im.crop((0,0,im.width,s+t-m)).save(f'{out}/{n}_1.png'); im.crop((0,s+b+1+m,im.width,h)).save(f'{out}/{n}_2.png'); print(n,'theek',s+t,s+b)
