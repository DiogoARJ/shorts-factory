"""Rótulo Restolho v5 — gera rotulo-restolho-v5.svg (fontes embebidas)."""
import math, random, base64, pathlib
random.seed(11)
W,H=900,1200; cx=450
here=pathlib.Path(__file__).parent
b64=lambda p: base64.b64encode((here/'fontes'/p).read_bytes()).decode()
out=[]
def path(d,w): out.append(f'<path d="{d}" stroke-width="{w}"/>')
def rot(v,a):
    c,s=math.cos(a),math.sin(a); return (v[0]*c-v[1]*s, v[0]*s+v[1]*c)

# ---------- molho de espigas ----------
K=11; base_y=572; waist_y=480
order=sorted(range(-K,K+1), key=lambda i: -abs(i))   # de trás (fora) para a frente
for i in order:
    t=i/K
    bx=cx+i*6.6+random.uniform(-1.5,1.5)
    wx=cx+i*1.7
    spread=150+random.uniform(-12,12)
    topx=cx+t*spread+random.uniform(-6,6)
    topy=318-(1-t*t)*78+abs(t)**1.6*55+random.uniform(-10,10)
    cpx=cx+t*36; cpy=392+random.uniform(-8,8)
    path(f'M{bx:.1f} {base_y} L{wx:.1f} {waist_y} Q{cpx:.1f} {cpy:.1f} {topx:.1f} {topy:.1f}',0.95)
    dx,dy=topx-cpx,topy-cpy; L=math.hypot(dx,dy); u=(dx/L,dy/L)
    n=random.choice([6,7,7,8]); step=9.2
    tip=(topx+u[0]*n*step, topy+u[1]*n*step)
    path(f'M{topx:.1f} {topy:.1f} L{tip[0]:.1f} {tip[1]:.1f}',0.7)   # ráquis
    for g in range(n):
        shrink=1-0.35*(g/(n-1))**2
        px=topx+u[0]*g*step; py=topy+u[1]*g*step
        for side in (-1,1):
            v=rot(u,side*0.42); nv=(-v[1],v[0])
            ln=13*shrink; wd=3.4*shrink
            c=(px+v[0]*ln*0.55, py+v[1]*ln*0.55)
            p0=(c[0]-v[0]*ln/2,c[1]-v[1]*ln/2); p2=(c[0]+v[0]*ln/2,c[1]+v[1]*ln/2)
            p1=(c[0]+nv[0]*wd*2,c[1]+nv[1]*wd*2); p3=(c[0]-nv[0]*wd*2,c[1]-nv[1]*wd*2)
            out.append(f'<path d="M{p0[0]:.1f} {p0[1]:.1f} Q{p1[0]:.1f} {p1[1]:.1f} {p2[0]:.1f} {p2[1]:.1f} Q{p3[0]:.1f} {p3[1]:.1f} {p0[0]:.1f} {p0[1]:.1f}Z" stroke-width="0.8" fill="#fff"/>')
    for a in (-0.22,-0.07,0.07,0.22):
        v=rot(u,a); l=random.uniform(30,44)
        path(f'M{tip[0]:.1f} {tip[1]:.1f} L{tip[0]+v[0]*l:.1f} {tip[1]+v[1]*l:.1f}',0.6)

# atilho de palha torcida
for k in range(3):
    y=waist_y-8+k*7
    path(f'M{cx-27} {y} Q{cx} {y+12} {cx+27} {y}',1.1)
path(f'M{cx+8} {waist_y+12} q10 20 2 44 M{cx+8} {waist_y+12} q-6 22 -20 36',0.9)

# campo de restolho: tufos de caules cortados
gy=base_y+3
x=258
while x<644:
    if abs(x-cx)<62: x+=9; continue
    d=abs(x-cx)/190
    hmax=max(8,28*(1-d*0.8))
    for k in range(random.choice([2,3])):
        h=hmax*random.uniform(0.55,1.0)
        lean=(k-1)*random.uniform(2.5,4.5)+(x-cx)/190*3
        sx=x+k*2.2
        path(f'M{sx:.1f} {gy} L{sx+lean:.1f} {gy-h:.1f}',0.85)
    x+=random.uniform(10,15)
path(f'M240 {gy} L660 {gy}',1.3)
art='\n    '.join(out)

svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="90mm" height="120mm" viewBox="0 0 {W} {H}">
  <style>
    @font-face{{font-family:"Bodoni Moda";src:url(data:font/ttf;base64,{b64("BodoniModa.ttf")}) format("truetype");font-style:normal;font-weight:400 900}}
    @font-face{{font-family:"Bodoni Moda";src:url(data:font/ttf;base64,{b64("BodoniModa-Italic.ttf")}) format("truetype");font-style:italic;font-weight:400 900}}
    text{{font-family:"Bodoni Moda",serif;fill:#000;text-anchor:middle;font-kerning:normal}}
    .name{{font-size:112px;letter-spacing:13px;font-variation-settings:"opsz" 96,"wght" 420}}
    .sub{{font-size:46px;font-style:italic;font-variation-settings:"opsz" 48,"wght" 400}}
    .kind{{font-size:31px;letter-spacing:1px;font-variation-settings:"opsz" 24,"wght" 420}}
    .vint{{font-size:28px;font-style:italic;font-variation-settings:"opsz" 24,"wght" 420}}
    .foot{{font-size:20px;letter-spacing:.5px;font-variation-settings:"opsz" 11,"wght" 450}}
    g.ln *{{fill:none;stroke:#000;stroke-linecap:round;stroke-linejoin:round}}
    g.ln path[fill]{{fill:#fff}}
  </style>
  <rect width="{W}" height="{H}" fill="#fff"/>
  <g class="ln">
    <rect x="38" y="38" width="824" height="1124" stroke-width="1.5"/>
    <rect x="49" y="49" width="802" height="1102" stroke-width="0.7"/>
    {art}
    <path d="M400 858 L500 858" stroke-width="0.9"/>
    <path d="M448 996 L568 996" stroke-width="0.9"/>
    <path d="M96 1112 L156 1112" stroke-width="0.9"/>
  </g>
  <text x="456" y="748" class="name">RESTOLHO</text>
  <text x="450" y="815" class="sub">Reserva Privada</text>
  <text x="450" y="935" class="kind">Vinho tinto</text>
  <text x="436" y="994" class="vint" style="text-anchor:end">Colheita</text>
  <text x="162" y="1110" class="foot" style="text-anchor:start">% vol.</text>
  <text x="450" y="1110" class="foot">Portugal</text>
  <text x="804" y="1110" class="foot" style="text-anchor:end">75 cl</text>
</svg>'''
(here/'rotulo-restolho-v5.svg').write_text(svg)
