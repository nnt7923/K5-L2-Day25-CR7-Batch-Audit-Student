import sys, math, statistics as st
sys.path.insert(0,'src')
import batch_checks as bc
lots = bc.find_lots(bc.Path('data'), None)
for name,(d,p) in lots.items():
    boxes = bc.read_lot(p); ctx = bc.LotContext(d, boxes)
    for cls in ('Car','Cyclist','Pedestrian'):
        g=[b for b in boxes if b['label']==cls and math.hypot(b['x'],b['y'])<=50]
        if len(g)<5: continue
        dg=[]; dx=[]; dy=[]; npts=[]
        for b in g:
            gz=ctx.ground_z(b)
            if gz is not None: dg.append(bc.base(b)-gz)
            pin=ctx.points_in(b); npts.append(len(pin))
            if len(pin)>=5:
                dx.append(float(pin[:,0].mean())-b['x']); dy.append(float(pin[:,1].mean())-b['y'])
        rev=None
        if cls=='Cyclist':
            r=[];
            for b in g:
                cars=[o for o in ctx.neighbors(b,8) if o['label']=='Car']
                if not cars: continue
                o=min(cars,key=lambda o:math.hypot(o['x']-b['x'],o['y']-b['y']))
                dd=abs((b['yaw']-o['yaw'])%(2*math.pi)); dd=min(dd,2*math.pi-dd)
                r.append(dd>math.radians(135))
            rev=(round(sum(r)/len(r),2),len(r)) if r else None
        f=lambda v: round(st.median(v),2) if v else None
        print(name,cls,len(g),'base-ground',f(dg),len(dg),'dx',f(dx),'dy',f(dy),'npts',f(npts),'rev',rev)
