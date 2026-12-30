import datetime as dt
D=dt.date
fr=[("2024-01-25",125.0),("2024-02-29",125.9),("2024-04-09",126.3),("2024-05-13",128.6),("2024-06-20",130.0),("2024-09-12",135.2),("2024-12-17",141.1),("2025-02-24",141.3),("2025-03-31",144.3),("2025-04-16",146.9),("2025-06-10",147.3),("2025-08-07",150.0),("2025-10-07",151.5),("2025-11-18",152.7),("2025-12-11",157.2),("2026-03-05",160.3),("2026-04-23",163.0),("2026-06-09",163.6),("2026-07-24",164.3),("2026-09-01",166.2),("2026-09-03",169.4),("2026-11-09",172.1),("2026-12-11",174.8),("2026-12-21",177.4)]
op=[("2024-04-23",116.1),("2024-06-24",119.0),("2024-12-12",129.7),("2025-03-05",136.4),("2025-04-29",136.7),("2025-07-30",138.1),("2026-02-24",143.9),("2026-04-02",145.9),("2026-04-22",146.7),("2026-08-14",150.7),("2026-11-20",151.0),("2026-12-18",156.3)]
W,H=824,510; L,R,T,B=34,34,40,58
x0=D(2024,1,1); x1=D(2027,12,31)
y0,y1=112,186
def X(s):
    d=D.fromisoformat(s) if isinstance(s,str) else s
    return L+(d-x0).days/(x1-x0).days*(W-L-R)
def Y(v): return T+(y1-v)/(y1-y0)*(H-T-B)
def line(a,b): return f'M{X(a[0]):.1f} {Y(a[1]):.1f} L{X(b[0]):.1f} {Y(b[1]):.1f}'
# trends
fr_sol=line(("2024-01-25",123.79),("2026-12-21",173.88)); fr_dash=line(("2026-12-21",173.88),("2027-06-01",181.53))
op_sol=line(("2024-04-23",119.78),("2026-12-21",156.0)); op_dash=line(("2026-12-21",156.0),("2027-12-31",168.5))
g=[]
for yr in (2024,2025,2026,2027):
    x=X(D(yr,1,1)); g.append(f'<line x1="{x:.1f}" y1="{T}" x2="{x:.1f}" y2="{H-B}" stroke="#CFCBBF" stroke-width="1.5"/>')
    g.append(f'<text x="{x+8:.1f}" y="{H-B+34}" font-family="PlexSansVC" font-weight="500" font-size="20" fill="#55575C">{yr}</text>')
hx=X("2026-12-22")
g.append(f'<rect x="{hx:.1f}" y="{T}" width="{X(x1)-hx:.1f}" height="{H-B-T}" fill="#24338F" fill-opacity="0.06"/>')
g.append(f'<text x="{hx+10:.1f}" y="{H-B-14}" font-family="PlexSansVC" font-weight="600" font-size="19" fill="#55575C">PROJEÇÃO</text>')
g.append(f'<path d="{fr_sol}" stroke="#24338F" stroke-width="5" stroke-linecap="round"/>')
g.append(f'<path d="{fr_dash}" stroke="#24338F" stroke-width="5" stroke-dasharray="10 10" stroke-linecap="round"/>')
g.append(f'<path d="{op_sol}" stroke="#16181D" stroke-width="9" stroke-linecap="round"/><path d="{op_sol}" stroke="#F2D43B" stroke-width="5" stroke-linecap="round"/>')
g.append(f'<path d="{op_dash}" stroke="#16181D" stroke-width="9" stroke-dasharray="12 10"/><path d="{op_dash}" stroke="#F2D43B" stroke-width="5" stroke-dasharray="12 10"/>')
for d,v in fr: g.append(f'<circle cx="{X(d):.1f}" cy="{Y(v):.1f}" r="6" fill="#24338F"/>')
for d,v in op: g.append(f'<circle cx="{X(d):.1f}" cy="{Y(v):.1f}" r="8" fill="#F2D43B" stroke="#16181D" stroke-width="2.5"/>')
ya=Y(150); xa=X("2025-08-04")+10; xb=X("2026-07-18")-12
g.append(f'<path d="M{xa:.1f} {ya:.1f} L{xb:.1f} {ya:.1f}" stroke="#16181D" stroke-width="2.5"/><path d="M{xa+12:.1f} {ya-8:.1f} L{xa:.1f} {ya:.1f} L{xa+12:.1f} {ya+8:.1f}" stroke="#16181D" stroke-width="2.5"/><path d="M{xb-12:.1f} {ya-8:.1f} L{xb:.1f} {ya:.1f} L{xb-12:.1f} {ya+8:.1f}" stroke="#16181D" stroke-width="2.5"/>')
g.append(f'<text x="{X("2024-03-01"):.1f}" y="{Y(140):.1f}" font-family="PlexSansVC" font-weight="600" font-size="24" fill="#24338F">IA de ponta</text>')
g.append(f'<text x="{X("2025-02-01"):.1f}" y="{Y(121):.1f}" font-family="PlexSansVC" font-weight="600" font-size="24" fill="#16181D">Cabe no notebook</text>')
svg=f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" fill="none" role="img" aria-label="Gráfico da Epoch AI: a IA de ponta e os modelos abertos que cabem no notebook sobem juntos, com cerca de 11 meses de distância">'+''.join(g)+'</svg>'
tpl=open('main.tpl.html').read()
open('canvas/project/Main.dc.html','w').write(tpl.replace('%%SVG%%',svg))
print(len(svg))
