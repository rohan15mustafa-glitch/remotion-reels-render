"""Putla ke 4 bolne wale kirdaron ki kathputli: rig_lib/chars/pt_<naam>/ (tasveer + rig.json)."""
import json, os, shutil, cv2, numpy as np
C = dict(
 faraz=dict(J=dict(neck=(688,172), pelvis=(690,505), sh_l=(602,218), el_l=(582,345), wr_l=(575,440), tip_l=(574,495), sh_r=(774,218), el_r=(794,345), wr_r=(802,440), tip_r=(802,495),
   hip_l=(650,515), kn_l=(642,620), an_l=(640,712), toe_l=(612,745), hip_r=(732,515), kn_r=(742,620), an_r=(742,712), toe_r=(772,745)),
   r=dict(arm=26, fore=22, hand=19, thigh=42, shin=38, foot=30, neckw=30), hem=540, eyes=[[671,100,9,4],[705,100,9,4]], iris=4, mouth=[687,135,22]),
 ammi=dict(J=dict(neck=(688,190), pelvis=(689,545), sh_l=(588,250), el_l=(552,360), wr_l=(548,470), tip_l=(548,510), sh_r=(790,250), el_r=(826,360), wr_r=(830,470), tip_r=(832,510),
   hip_l=(650,560), kn_l=(642,640), an_l=(640,705), toe_l=(625,735), hip_r=(728,560), kn_r=(738,640), an_r=(740,705), toe_r=(755,735)),
   r=dict(arm=28, fore=24, hand=20, thigh=46, shin=40, foot=30, neckw=36), hem=600, eyes=[[666,122,10,5],[708,122,10,5]], iris=5, mouth=[688,160,22], lock_arms=True),
 gulzar=dict(J=dict(neck=(689,185), pelvis=(689,535), sh_l=(600,225), el_l=(580,350), wr_l=(568,450), tip_l=(566,500), sh_r=(778,225), el_r=(800,350), wr_r=(812,450), tip_r=(812,500),
   hip_l=(645,548), kn_l=(640,630), an_l=(642,702), toe_l=(620,735), hip_r=(735,548), kn_r=(738,630), an_r=(738,702), toe_r=(760,735)),
   r=dict(arm=24, fore=20, hand=18, thigh=42, shin=36, foot=30, neckw=30), hem=578, eyes=[[669,107,9,4],[706,107,9,4]], iris=4, mouth=[687,141,20]),
 inaam=dict(J=dict(neck=(689,215), pelvis=(690,560), sh_l=(608,252), el_l=(592,375), wr_l=(585,470), tip_l=(583,525), sh_r=(773,252), el_r=(790,375), wr_r=(797,470), tip_r=(797,525),
   hip_l=(655,572), kn_l=(652,650), an_l=(650,715), toe_l=(625,745), hip_r=(728,572), kn_r=(730,650), an_r=(730,715), toe_r=(760,745)),
   r=dict(arm=24, fore=20, hand=18, thigh=34, shin=30, foot=30, neckw=28), hem=578, eyes=[[665,127,9,4],[709,127,9,4]], iris=4, mouth=[687,158,22]),
)
for n, c in C.items():
    d = f"../rig_lib/chars/pt_{n}"; os.makedirs(d, exist_ok=True); shutil.copy(f"src9/{n}_khara.jpg", f"{d}/{n}_khara.jpg")
    im = cv2.imread(f"src9/{n}_khara.jpg"); ex, ey = c["eyes"][0][:2]
    lid = [int(v) for v in np.median(im[ey - 20:ey - 14, c["mouth"][0] - 8:c["mouth"][0] + 8].reshape(-1, 3), 0)]
    R = dict(src=f"{n}_khara.jpg", key="pink", joints={k: list(v) for k, v in c["J"].items()}, r=c["r"], hem=c["hem"], eyes=c["eyes"], iris=c["iris"], mouth=c["mouth"], lid=lid)
    if c.get("lock_arms"): R["lock_arms"] = True
    json.dump(R, open(f"{d}/rig.json", "w"), indent=1); print(n, lid)
