import sys, math, json, statistics as st, subprocess
sys.path.insert(0,'src'); import batch_checks as bc
from pathlib import Path
def measure(path, lotdir='data/lo1'):
    boxes=bc.read_lot(path); ctx=bc.LotContext(lotdir, boxes); res={}
    for cls in ('Car','Cyclist','Pedestrian'):
        g=[b for b in boxes if b['label']==cls and math.hypot(b['x'],b['y'])<=50]
        dg=[];dx=[];dy=[];n=[]
        for b in g:
            gz=ctx.ground_z(b)
            if gz is not None: dg.append(bc.base(b)-gz)
            p=ctx.points_in(b); n.append(len(p))
            if len(p)>=5: dx.append(float(p[:,0].mean())-b['x']); dy.append(float(p[:,1].mean())-b['y'])
        res[cls]=(round(st.median(dg),3), round(st.median(dx),2), round(st.median(dy),2), st.median(n))
    return res
cands=[(0,0),(-0.4,0.35),(-0.2,0.2),(-0.2,0.25),(-0.3,0.3),(-0.5,0.35)]
for dx,dy in cands:
    out=f'local/try/lo1_{dx}_{dy}.json'
    if (dx,dy)==(0,0): out='data/lo1/prelabel.json'
    else: subprocess.run([sys.executable,'scripts/fix_lot.py','data/lo1/prelabel.json','--out',out,'--force','--dx',str(dx),'--dy',str(dy)],check=True,capture_output=True)
    print((dx,dy), measure(out))
