"""Coverage check of a V-carve without a simulation: OP1 G-code (x = 87.8 - X, y = Y + 26.99, verso face at Z -0.15),
union of discs of radius = depth along the cutting moves, compared with the fill loops (even-odd) of one sketch.
Usage: python vcarve_check.py OP1.nc "08 V-carve" "VERSO FILLS" cam_engrave.json"""
import re, sys, json, math
from shapely.geometry import Polygon, Point, LineString
from shapely.ops import unary_union
fn, opname, sketch, js = sys.argv[1:5]
S=json.load(open(js))
polys=[Polygon(l) for l in S[sketch]]
g=Polygon()
for p in polys: g=g.symmetric_difference(p.buffer(0))
lines=open(fn).read().splitlines(); f=False; x=y=z=None; mode=None; discs=[]; prev=None
for l in lines:
    if l.startswith('(') and opname in l: f=True; continue
    if f and re.match(r'^\(\d\d ', l): break
    if not f: continue
    for k,v in re.findall(r'([GXYZ])(-?[\d.]+)', l):
        if k=='G' and v in('0','1','2','3'): mode=v
        if k=='X': x=float(v)
        if k=='Y': y=float(v)
        if k=='Z': z=float(v)
    if x is None or z is None: continue
    p=(87.8-x, y+26.99, z)
    if mode in('1','2','3') and prev and p[2]< -0.15 and prev[2] < -0.15:
        r=min(-0.15-p[2], -0.15-prev[2])
        if r>0.005: discs.append(LineString([prev[:2],p[:2]]).buffer(r, 8))
    prev=p
cov=unary_union(discs)
miss=g.difference(cov); big=[m for m in getattr(miss,'geoms',[miss]) if m.area>0.01]
print('missed pieces >0.01:', len(big), [ (round(m.centroid.x,2), round(m.centroid.y,2), round(m.area,3)) for m in sorted(big,key=lambda m:-m.area)[:6]])
print(opname, 'fill area %.2f covered %.2f missed %.3f overcut %.3f' % (g.area, cov.intersection(g).area, g.difference(cov).area, cov.difference(g.buffer(0.01)).area))
oc=cov.difference(g.buffer(0.01)); ob=[m for m in getattr(oc,'geoms',[oc]) if m.area>0.05]
print('overcut pieces', len(ob), [(round(m.centroid.x,2), round(m.centroid.y,2), round(m.area,2)) for m in sorted(ob,key=lambda m:-m.area)[:8]])
print('cov bounds', [round(c,1) for c in cov.bounds])
