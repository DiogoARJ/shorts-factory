import math, random
random.seed(3)
W,H=900,1200
cx=450
out=[]
def P(d,w=1.0): out.append(f'<path d="{d}" stroke-width="{w}"/>')

# ---- molho de espigas ----
K=9
base_y, waist_y = 560, 470
for i in range(-K,K+1):
    t=i/K
    bx=cx+i*7.5
    wx=cx+i*2.0
    topx=cx+t*150
    topy=300-(1-t*t)*70+abs(t)*40
    cpx=cx+t*40; cpy=380
    P(f'M{bx:.1f} {base_y} L{wx:.1f} {waist_y} Q{cpx:.1f} {cpy} {topx:.1f} {topy:.1f}',0.9)
    # direção da espiga
    dx,dy=topx-cpx, topy-cpy
    L=math.hypot(dx,dy); ux,uy=dx/L,dy/L; nx,ny=-uy,ux
    n=7; gl=11
    for g in range(n):
        px=topx+ux*g*gl*0.8; py=topy+uy*g*gl*0.8
        for side in (-1,1):
            # grão: pequena elipse inclinada
            gx=px+nx*side*5+ux*4; gy=py+ny*side*5+uy*4
            ang=math.degrees(math.atan2(uy+ny*side*0.6, ux+nx*side*0.6))
            out.append(f'<ellipse cx="{gx:.1f}" cy="{gy:.1f}" rx="6.5" ry="3" transform="rotate({ang:.1f} {gx:.1f} {gy:.1f})" stroke-width="0.8"/>')
    # pragana (awns)
    ex=topx+ux*n*gl*0.8; ey=topy+uy*n*gl*0.8
    for side in (-1,0,1):
        ax=ex+(ux+nx*side*0.35)*38; ay=ey+(uy+ny*side*0.35)*38
        P(f'M{ex:.1f} {ey:.1f} L{ax:.1f} {ay:.1f}',0.65)
# atilho
P(f'M{cx-32} {waist_y-6} Q{cx} {waist_y+10} {cx+32} {waist_y-6}',1.4)
P(f'M{cx-30} {waist_y+6} Q{cx} {waist_y+22} {cx+30} {waist_y+6}',1.4)
P(f'M{cx+6} {waist_y+14} q14 22 4 40 M{cx+6} {waist_y+14} q-8 24 -22 34',0.9)
# campo de restolho
gy=base_y+4
for j in range(34):
    x=300+j*9+random.uniform(-2,2)
    if abs(x-cx)<70: continue
    d=abs(x-cx)/150
    h=max(6,26*(1-d*0.8))*random.uniform(0.7,1.0)
    lean=(x-cx)/150*4
    P(f'M{x:.1f} {gy} L{x+lean:.1f} {gy-h:.1f} M{x+lean-3:.1f} {gy-h+2:.1f} L{x+lean+3:.1f} {gy-h-2:.1f}',0.8)
P(f'M270 {gy} L630 {gy}',1.2)
P(f'M330 {gy+10} L570 {gy+10}',0.7)

art='\n  '.join(out)
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="90mm" height="120mm" viewBox="0 0 {W} {H}">
  <style>
    text{{font-family:"Cormorant Garamond","Garamond","EB Garamond","Times New Roman",serif;fill:#000;text-anchor:middle}}
    .name{{font-size:104px;letter-spacing:14px;font-weight:400}}
    .script{{font-size:46px;font-style:italic;letter-spacing:1px}}
    .caps{{font-size:24px;letter-spacing:7px}}
    .tiny{{font-size:16px;letter-spacing:4px}}
    g.ln *{{fill:none;stroke:#000;stroke-linecap:round}}
  </style>
  <rect width="{W}" height="{H}" fill="#fff"/>
  <g class="ln">
  <rect x="36" y="36" width="828" height="1128" stroke-width="1.6"/>
  <rect x="46" y="46" width="808" height="1108" stroke-width="0.7"/>
  {art}
  <!-- filete com ornamento -->
  <path d="M300 860 L425 860 M475 860 L600 860" stroke-width="0.9"/>
  <path d="M450 850 L460 860 L450 870 L440 860 Z" stroke-width="0.9"/>
  <path d="M425 860 L438 860 M462 860 L475 860" stroke-width="0.7"/>
  <!-- linhas para preencher -->
  <path d="M395 1000 L505 1000" stroke-width="0.9"/>
  <path d="M90 1112 L160 1112" stroke-width="0.8"/>
  </g>
  <text x="457" y="740" class="name">RESTOLHO</text>
  <text x="450" y="810" class="script">Reserva Privada</text>
  <text x="450" y="940" class="caps">VINHO TINTO</text>
  <text x="370" y="998" class="caps" style="font-size:22px">–</text>
  <text x="530" y="998" class="caps" style="font-size:22px">–</text>
  <text x="168" y="1110" class="tiny" style="text-anchor:start">% VOL</text>
  <text x="810" y="1110" class="tiny" style="text-anchor:end">750 ML</text>
  <text x="450" y="1110" class="tiny" style="font-size:13px">PORTUGAL</text>
</svg>'''
open('rotulo-restolho-v4.svg','w').write(svg)
