import math
segs=[(0,5,'Quem é você'),(5,10,'O que te<br>irrita'),(10,20,'Um projeto<br>por assunto'),(20,25,'Limpa a<br>memória'),(25,30,'Testa de novo')]
cols=['#24338F','#3B4AA3','#F2D43B','#5664B5','#24338F']
cx,cy,R=540,800,260
stops=[];lab=""
for (a,b,t),c in zip(segs,cols):
    stops.append(f"{c} {a*12}deg {b*12-0.8}deg, #F3F1EA {b*12-0.8}deg {b*12}deg")
    ang=math.radians((a+b)/2*12-90)
    lx=cx+(R+36)*math.cos(ang); ly=cy+(R+36)*math.sin(ang)
    co=math.cos(ang)
    if abs(co)<0.2: pos=f"left:{lx-130:.0f}px;text-align:center"; top=ly if math.sin(ang)>0 else ly-90
    elif co>0: pos=f"left:{lx:.0f}px;text-align:left"; top=ly-40
    else: pos=f"right:{1080-lx:.0f}px;text-align:right"; top=ly-40
    lab+=f'<div class="lab" style="{pos};top:{top:.0f}px"><div class="m">{a}–{b} min</div><div class="t">{t}</div></div>'
html=f'''<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="base.css"><style>
h1{{position:absolute;left:88px;right:88px;top:96px;font-size:104px}}
.dial{{position:absolute;left:{cx-R}px;top:{cy-R}px;width:{2*R}px;height:{2*R}px;border-radius:50%;background:conic-gradient({",".join(stops)});box-shadow:0 30px 60px rgba(22,24,29,.22)}}
.in{{position:absolute;left:{cx-R+62}px;top:{cy-R+62}px;width:{2*R-124}px;height:{2*R-124}px;border-radius:50%;background:var(--papel);display:flex;flex-direction:column;align-items:center;justify-content:center;box-shadow:inset 0 6px 14px rgba(22,24,29,.12)}}
.in .v{{font:600 120px/1 SSerif4;color:var(--coo);letter-spacing:-.03em}}
.in .k{{font:600 24px Plex;letter-spacing:.14em;text-transform:uppercase;color:var(--grafite);margin-top:10px}}
.knob{{position:absolute;left:{cx-34}px;top:{cy-R-52}px;width:68px;height:40px;border-radius:10px 10px 4px 4px;background:var(--tinta)}}
.lab{{position:absolute;width:260px}}
.lab .m{{font:600 24px Plex;color:var(--grafite);letter-spacing:.04em}}
.lab .t{{font:600 36px/1.08 SSerif4}}
</style></head><body><div class="page">
<h1 class="d">Clona você<br>na sua IA.<br><span class="i">Em 30 minutos.</span></h1>
<div class="knob"></div><div class="dial"></div><div class="in"><div class="v">30:00</div><div class="k">uma vez só</div></div>
{lab}
<div class="sig">Vinicius Castelli</div>
</div></body></html>'''
open('27-1830-clona.html','w').write(html)
