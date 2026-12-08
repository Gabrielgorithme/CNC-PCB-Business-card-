"""Per-operation summary of posted G-code: tool, speed, feeds, Z range of cutting moves, X/Y extents (WCS).
Usage: python nc_check.py file.nc [...]"""
import re, sys
for fn in sys.argv[1:]:
    print('==', fn)
    op=None; st={}; x=y=z=None; mode=None
    def flush():
        if op: s=st; print(f"{op[:58]:58s} T{s.get('T')} S{s.get('S')} F{sorted(s.get('F',[]))[:4]} Zcut[{s.get('zmin'):.3f},{s.get('zmaxcut'):.3f}] X[{s.get('xmin',0):.1f},{s.get('xmax',0):.1f}] Y[{s.get('ymin',0):.1f},{s.get('ymax',0):.1f}]")
    for line in open(fn):
        line=line.strip()
        m=re.match(r'^\((\d\d .*)\)$', line)
        if m:
            flush(); op=m.group(1); st={'zmin':9,'zmaxcut':-9,'F':set()}; continue
        if op is None: continue
        for k,v in re.findall(r'([GXYZFST])(-?[\d.]+)', line):
            if k=='G' and v in ('0','1','2','3'): mode=v
            elif k=='X': x=float(v)
            elif k=='Y': y=float(v)
            elif k=='Z': z=float(v)
            elif k=='F': st['F'].add(float(v))
            elif k=='S': st['S']=v
            elif k=='T': st['T']=v
        if mode in ('1','2','3') and z is not None and re.search(r'[XYZ]', line):
            st['zmin']=min(st['zmin'],z); st['zmaxcut']=max(st['zmaxcut'],z)
            if x is not None:
                st['xmin']=min(st.get('xmin',1e9),x); st['xmax']=max(st.get('xmax',-1e9),x)
                st['ymin']=min(st.get('ymin',1e9),y); st['ymax']=max(st.get('ymax',-1e9),y)
    flush()
