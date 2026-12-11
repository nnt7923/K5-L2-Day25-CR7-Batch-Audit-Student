import sys, math, random, statistics as st
sys.path.insert(0,'src')
import batch_checks as bc
from pathlib import Path
lots = bc.find_lots(bc.Path('data'), None)
rng = random.Random("CR7")
def yawdiff(a,b):
    d=abs((a-b)%(2*math.pi)); return min(d,2*math.pi-d)
import json
out=[]
for name,(d,p) in lots.items():
    boxes=[b for b in bc.read_lot(p) if math.hypot(b['x'],b['y'])<=50]
    ctx=bc.LotContext(d, bc.read_lot(p))
    raw=json.loads(Path(p).read_text())['frames']
    ppid=lambda b, raw=raw: raw[b['frame']][int(b['box_id'][1:])-1].get('pp_id')
    rows=[]
    for b in boxes:
        gz=ctx.ground_z(b); pin=ctx.points_in(b)
        off=(float(pin[:,0].mean())-b['x'], float(pin[:,1].mean())-b['y']) if len(pin)>=5 else None
        rev=None
        if b['label']=='Cyclist':
            cars=[o for o in ctx.neighbors(b,8) if o['label']=='Car']
            if cars:
                o=min(cars,key=lambda o:math.hypot(o['x']-b['x'],o['y']-b['y'])); rev=math.degrees(yawdiff(b['yaw'],o['yaw']))
        rows.append(dict(b=b, dg=None if gz is None else bc.base(b)-gz, off=off, rev=rev, n=len(pin)))
    def pick(key, filt, k=3):
        c=[r for r in rows if filt(r)]; c.sort(key=key, reverse=True)
        res, seen = [], set()
        for r in c:
            if r['b']['frame'] in seen: continue
            res.append(r); seen.add(r['b']['frame'])
            if len(res)==k: break
        return res
    if name=='lo1': why='L-XY? lệch tâm lớn nhất (Cyclist/Ped)'; sel=pick(lambda r: math.hypot(*r['off']), lambda r: r['off'] and r['b']['label'] in ('Cyclist','Pedestrian') and r['n']>=20)
    elif name=='lo2': why='Car lệch x lớn nhất (kiểm có phải L-XY không)'; sel=pick(lambda r: -r['off'][0], lambda r: r['off'] and r['b']['label']=='Car' and r['n']>=30)
    elif name=='lo3': why='L-YAW? Cyclist ngược hướng Car gần nhất'; sel=pick(lambda r: r['rev'], lambda r: r['rev'] is not None)
    elif name=='lo4': why='L-SIZE? Car nhỏ nhất (theo l)'; sel=pick(lambda r: -r['b']['l'], lambda r: r['b']['label']=='Car' and r['n']>=30)
    elif name=='lo5': why='Ped đáy cao hơn mặt đất'; sel=pick(lambda r: r['dg'], lambda r: r['dg'] is not None and r['b']['label']=='Pedestrian')
    else: why='L-Z? Car đáy cao hơn mặt đất nhiều nhất'; sel=pick(lambda r: r['dg'], lambda r: r['dg'] is not None and r['b']['label']=='Car' and r['n']>=30)
    chosen={id(r['b']) for r in sel}
    maincls='Car'
    pool=[r for r in rows if r['b']['label']==maincls and id(r['b']) not in chosen]
    rnd=rng.choice(pool)
    out.append((name, why, ppid, [(r,'lệch nhất') for r in sel]+[(rnd,'ngẫu nhiên seed CR7')]))
for name, why, ppid, lst in out:
    print(f'### {name} · {why}')
    print('| # | frame | box_id | pp_id | class | x | y | z | l×w×h | đáy−đất | lệch tâm (dx,dy) | yaw vs Car | điểm | lý do |')
    print('|---|---|---|---|---|---|---|---|---|---|---|---|---|---|')
    for i,(r,t) in enumerate(lst,1):
        b=r['b']; off='' if r['off'] is None else f"{r['off'][0]:+.2f}, {r['off'][1]:+.2f}"
        dg='' if r['dg'] is None else f"{r['dg']:+.2f}"; rv='' if r['rev'] is None else f"{r['rev']:.0f}°"
        print(f"| {i} | {b['frame']} | {b['box_id']} | {ppid(b) or '—'} | {b['label']} | {b['x']:.1f} | {b['y']:.1f} | {b['z']:.2f} | {b['l']:.2f}×{b['w']:.2f}×{b['h']:.2f} | {dg} | {off} | {rv} | {r['n']} | {t} |")
    print()
