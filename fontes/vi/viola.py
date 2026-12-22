import random; random.seed(4)
cx=640; NUT=330; L=1000; SAD=NUT+L
fy=lambda n: NUT+L*(1-2**(-n/12))
nw=lambda y: 39+(y-NUT)/666*13   # meia largura do braco
o=[]; a=o.append
body=f"M{cx+46},830 C{cx+130},818 {cx+207},858 {cx+207},940 C{cx+207},1012 {cx+166},1032 {cx+166},1092 C{cx+166},1172 {cx+282},1230 {cx+282},1388 C{cx+282},1542 {cx+150},1614 {cx},1614 C{cx-150},1614 {cx-282},1542 {cx-282},1388 C{cx-282},1230 {cx-166},1172 {cx-166},1092 C{cx-166},1032 {cx-207},1012 {cx-207},940 C{cx-207},858 {cx-130},818 {cx-46},830 Z"
inner=f"translate({cx} 1225) scale(.955 .965) translate({-cx} -1225)"
a(f'<clipPath id="b"><path d="{body}"/></clipPath>')
a(f'<path d="{body}" fill="#f3dfbd"/>')
# hachura a lapis nas bordas
a('<g clip-path="url(#b)" stroke="#7a5a33" stroke-width="1.6" opacity=".5">')
for i in range(150):
    y=830+i*5.4; w=random.randint(24,70)
    a(f'<path d="M{cx+290},{y} l{-w-60},{(w+60)*.55}"/>')
for i in range(60):
    x=cx-250+i*8.4; a(f'<path d="M{x},1625 l{random.randint(18,34)},{-random.randint(40,75)}"/>')
a('</g>')
for k in (0,1): a(f'<path d="{body}" fill="none" stroke="#2b2118" stroke-width="{5-2.6*k}" transform="translate({k*2.5} {k*-1.5})"/>')
a(f'<path d="{body}" fill="none" stroke="#5a432a" stroke-width="2" transform="{inner}"/>')
# boca e roseta
by=1072
for r,w in ((92,2),(86,4),(70,3)): a(f'<circle cx="{cx}" cy="{by}" r="{r}" fill="none" stroke="#2b2118" stroke-width="{w}"/>')
import math
for i in range(28):
    t=i*2*math.pi/28; x=cx+78*math.cos(t); y=by+78*math.sin(t)
    a(f'<rect x="{x-4}" y="{y-4}" width="8" height="8" fill="#2b2118" transform="rotate({math.degrees(t)+45} {x} {y})"/>')
a(f'<circle cx="{cx}" cy="{by}" r="62" fill="#2b2118"/>')
# cavalete
a(f'<path d="M{cx-118},{SAD-6} C{cx-150},{SAD-14} {cx-150},{SAD+44} {cx-118},{SAD+34} L{cx-72},{SAD+40} L{cx+72},{SAD+40} L{cx+118},{SAD+34} C{cx+150},{SAD+44} {cx+150},{SAD-14} {cx+118},{SAD-6} L{cx+72},{SAD-14} L{cx-72},{SAD-14} Z" fill="#8a5a34" stroke="#2b2118" stroke-width="3.5"/>')
a(f'<rect x="{cx-66}" y="{SAD-5}" width="132" height="9" fill="#fffaf0" stroke="#2b2118" stroke-width="2.5"/>')
# braco
e=fy(19)+3
a(f'<path d="M{cx-nw(NUT)},{NUT} L{cx+nw(NUT)},{NUT} L{cx+nw(e)},{e} L{cx-nw(e)},{e} Z" fill="#a9774a" stroke="#2b2118" stroke-width="4"/>')
for n in range(1,20): a(f'<path d="M{cx-nw(fy(n))},{fy(n)} L{cx+nw(fy(n))},{fy(n)}" stroke="#fff6e2" stroke-width="5"/><path d="M{cx-nw(fy(n))},{fy(n)+3} L{cx+nw(fy(n))},{fy(n)+3}" stroke="#2b2118" stroke-width="1.8"/>')
# cabeca
a(f'<path d="M{cx-39},{NUT-4} C{cx-44},{NUT-24} {cx-66},{NUT-30} {cx-66},{NUT-54} L{cx-70},92 C{cx-70},60 {cx-40},76 {cx-28},58 C{cx-14},40 {cx+14},40 {cx+28},58 C{cx+40},76 {cx+70},60 {cx+70},92 L{cx+66},{NUT-54} C{cx+66},{NUT-30} {cx+44},{NUT-24} {cx+39},{NUT-4} Z" fill="#8a5a34" stroke="#2b2118" stroke-width="4.5"/>')
ys=[112,150,188,226,264]
for s in (-1,1):
    for y in ys:
        a(f'<path d="M{cx+s*68},{y} l{s*22},0" stroke="#2b2118" stroke-width="6"/><ellipse cx="{cx+s*104}" cy="{y}" rx="17" ry="12" fill="#efe6d2" stroke="#2b2118" stroke-width="3.5"/>')
        a(f'<circle cx="{cx+s*40}" cy="{y}" r="7.5" fill="#efe6d2" stroke="#2b2118" stroke-width="3"/>')
draw1='\n'.join(o); o.clear()
# cordas: 5 pares; esquerda = 5o par
nx=[-30,-15,0,15,30]; bx=[-52,-26,0,26,52]
for p in range(5):
    for k in (0,1):
        d=(-3.2,3.2)[k]; thick=3.0 if (p<3 and k==0) else 1.5
        x1=cx+nx[p]+d*.8; x2=cx+bx[p]+d*1.3
        idx=p*2+k
        if idx<5: px,py=cx-40,ys[4-idx]
        else: px,py=cx+40,ys[idx-5]
        a(f'<path d="M{px},{py} L{x1},{NUT} L{x2},{SAD+18}" fill="none" stroke="#1d1d1d" stroke-width="{thick}"/>')
a(f'<rect x="{cx-41}" y="{NUT-7}" width="82" height="12" fill="#fffaf0" stroke="#2b2118" stroke-width="3"/>')
draw='\n'.join(o)
# rotulos
lab=[]
def L_(side,y,t,sub,tx,ty,num):
    X=1000 if side>0 else 345
    anc='start' if side>0 else 'end'
    lab.append(f'<path d="M{X-side*14},{y-10} L{tx},{ty}" stroke="#b3261e" stroke-width="3" fill="none"/><circle cx="{tx}" cy="{ty}" r="7" fill="#b3261e"/>')
    lab.append(f'<text x="{X}" y="{y}" text-anchor="{anc}" class="t">{t}</text><text x="{X}" y="{y+32}" text-anchor="{anc}" class="s">{sub}</text>')
L_(1,120,'Cabeça (mão)','a ponta do braço',cx+52,84,1)
L_(-1,190,'Tarraxas','(cravelhas) giram para afinar',cx-112,188,2)
L_(1,300,'Pestana','onde o braço começa',cx+36,NUT-1,3)
L_(-1,372,'1ª casa','espaço entre os trastes',cx-22,(NUT+fy(1))/2,4)
L_(1,470,'Trastes','filetes de metal',cx+nw(fy(3))-6,fy(3),5)
L_(-1,640,'Braço','a mão esquerda aperta',cx-nw(640)+8,650,6)
L_(1,760,'Cordas','10 cordas, em 5 pares',cx+33,735,7)
L_(1,1010,'Boca','a mão direita toca aqui perto',cx+45,1055,8)
L_(-1,1010,'Cintura','apoia na perna',cx-166,1092,9)
L_(-1,1250,'Tampo','a madeira da frente',cx-190,1290,10)
L_(1,1290,'Rastilho','apoia as cordas',cx+62,SAD,11)
L_(1,1440,'Cavalete','segura as cordas',cx+122,SAD+24,12)
svg=f'''<html><body style="margin:0;background:#fff"><svg xmlns="http://www.w3.org/2000/svg" width="1420" height="1680" viewBox="-40 0 1420 1680" style="font-family:'DejaVu Sans'">
<defs><filter id="r" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".018" numOctaves="3" seed="7"/><feDisplacementMap in="SourceGraphic" scale="7"/></filter><filter id="r2"><feTurbulence type="fractalNoise" baseFrequency=".01" numOctaves="2" seed="3"/><feDisplacementMap in="SourceGraphic" scale="2.5"/></filter></defs>
<style>.t{{font-size:34px;font-weight:bold;fill:#111}}.s{{font-size:23px;fill:#444}}</style>
<g filter="url(#r)">{draw1}</g><g filter="url(#r2)">{draw}</g>{''.join(lab)}</svg></body></html>'''
open('viola.html','w').write(svg)
