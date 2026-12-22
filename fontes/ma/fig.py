import sys; from maos import *
AC=sys.argv[1]
esc=lambda s:s.replace('&','&amp;')
def T(x,y,s,z=36,w='normal',a='start',c='#111'): return f'<text x="{x}" y="{y}" font-size="{z}" font-weight="{w}" text-anchor="{a}" fill="{c}">{esc(s)}</text>'
def lead(x1,y1,x2,y2): return f'<path d="M{x1},{y1} L{x2},{y2}" stroke="{RED}" stroke-width="4" fill="none"/><circle cx="{x2}" cy="{y2}" r="9" fill="{RED}"/>'
def ball(x,y,t,r=25,f=INK): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="#fff" stroke-width="3"/>'+T(x,y+r*.42,t,r*1.2,'bold','middle','#fff')
def arrow(x,y1,y2,w=9):
    d=1 if y2>y1 else -1
    return f'<path d="M{x},{y1} L{x},{y2-d*22}" stroke="{RED}" stroke-width="{w}"/><path d="M{x-20},{y2-d*26} L{x+20},{y2-d*26} L{x},{y2} Z" fill="{RED}"/>'
def worm(x,y1,y2):
    d=f'M{x},{y1}'; y=y1; s=1
    while y<y2-50: d+=f' q{s*26},13 0,26'; y+=26; s=-s
    return f'<path d="{d} L{x},{y2-24}" fill="none" stroke="{RED}" stroke-width="9"/><path d="M{x-22},{y2-28} L{x+22},{y2-28} L{x},{y2} Z" fill="{RED}"/>'
def view(x,y,w,h,vb,g): return f'<svg x="{x}" y="{y}" width="{w}" height="{h}" viewBox="{vb}">{g}</svg><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="#cbbfa8" stroke-width="3" rx="6"/>'
def page(n,w,h,g): open(n+'.html','w').write(f'<!DOCTYPE html><html><meta charset="utf-8"><body style="margin:0;background:#fff"><svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" style="font-family:\'DejaVu Sans\'"><rect width="{w}" height="{h}" fill="#fff"/>{g}</svg></body></html>')
pol=f'<path d="{P(POL)}" fill="{SK}" fill-opacity=".4" stroke="{INK}" stroke-width="2" stroke-dasharray="6 5"/>'
W=1400
# FIG 1: onde fica cada mao. escala .82 ; x=(X+1650)*.82+20 ; y=(Y+330)*.82+120
k=.82; fx=lambda X:(X+1650)*k+20; fY=lambda Y:(Y+330)*k+130
g=view(20,130,1360,545,"-1650 -330 1658.5 664.6",VIOLA+dir_()+ESQ)
g+=T(fx(-1130),50,'Mão direita',40,'bold','middle')+T(fx(-1130),96,'toca perto da boca',32,a='middle',c='#444')+lead(fx(-1130),110,fx(-1180),fY(-90))
g+=T(fx(-455),50,'Mão esquerda',40,'bold','middle')+T(fx(-455),96,'aperta as cordas no braço',32,a='middle',c='#444')+lead(fx(-455),110,fx(-438),fY(60))
g+=T(700,722,'Vista de quem está na sua frente. O 1º par é o de baixo.',30,a='middle',c='#444')
page('m-onde-'+AC,W,750,g)
# FIG 2: esquerda. janela -650..-300, -70..230 escala 3.6
k2=1340/390; ex=lambda X:(X+660)*k2+30; ey=lambda Y:(Y+103)*k2+100
g=T(30,56,'Mão esquerda de perto',42,'bold')+T(1370,56,'um dedo em cada casa',34,a='end',c='#444')
g+=view(30,100,1340,318*k2,"-660 -103 390 318",VIOLA+pol+ESQ)
for X,Y,n in ((-376,95,'1'),(-429,95,'2'),(-478,97,'3'),(-528,95,'4')): g+=ball(ex(X),ey(Y),n,30)
for n in (1,2,3,4): g+=T(ex(-(fy(n-1)+fy(n))/2),ey(-51),f'casa {n}',32,'bold','middle')
g+=T(ex(-455),146,'Polegar atrás do braço, na altura do dedo 2',30,'bold','middle')+f'<path d="M{ex(-440)},162 L{ex(-440)},{ey(-26)}" stroke="{RED}" stroke-width="4"/><circle cx="{ex(-440)}" cy="{ey(-26)}" r="9" fill="{RED}"/>'
yb=100+318*k2
for i,q in enumerate(['1 indicador','2 médio','3 anelar','4 mínimo']): g+=T(1050,yb-190+i*50,q,34,'bold')
# paineis de baixo
y0=yb+70
g+=T(30,y0,'O braço cortado, visto de lado',36,'bold')
ox,oy,s_=300,y0+300,2.6
# corte: braco em D
pal=limb([(-6,150,34),(-20,200,40),(-30,250,44)])
th=limb([(-52,-6,15),(-62,50,18),(-40,130,28)])
fi=limb([(17,1,12),(50,14,13.5),(56,70,15),(20,140,24)])
hu=unary_union([pal,th,fi]).buffer(6).buffer(-6)
c=f'<path d="{P(hu)}" fill="{SK}" stroke="{INK}" stroke-width="3"/>'
c+=f'<path d="M0,-46 L0,46 C-34,46 -38,20 -38,0 C-38,-20 -34,-46 0,-46 Z" fill="#8a5a34" stroke="{INK}" stroke-width="3"/><rect x="-8" y="-46" width="8" height="92" fill="#a9774a" stroke="{INK}" stroke-width="2"/>'
for j,Y in enumerate((-32,-16,0,16,32)):
    X=2.5 if Y==0 else 5
    c+=f'<circle cx="{X}" cy="{Y-2.6}" r="2.2" fill="#111"/><circle cx="{X}" cy="{Y+2.6}" r="1.8" fill="#111"/>'
c+=f'<path d="M22,-9 L32,-5" stroke="{INK}" stroke-width="0"/>'
g+=f'<svg x="30" y="{y0+30}" width="640" height="560" viewBox="-145 -100 290 253.75">{c}</svg><rect x="30" y="{y0+30}" width="640" height="560" fill="none" stroke="#cbbfa8" stroke-width="3" rx="6"/>'
sx=lambda X:(X+145)*2.207+30; sy=lambda Y:(Y+100)*2.207+y0+30
g+=T(50,y0+84,'Polegar',32,'bold')+lead(110,y0+98,sx(-54),sy(-4))
g+=T(650,y0+84,'Dedo curvado,',32,'bold','end')+T(650,y0+124,'aperta com a ponta',30,a='end',c='#444')+lead(560,y0+140,sx(30),sy(3))
g+=T(sx(4),sy(76),'vão livre',30,'bold','middle',RED)
# traste
X0=730
g+=T(X0,y0,'Onde a ponta do dedo aperta',36,'bold')
def tr(y,off,ok,t1,t2):
    q=f'<rect x="{X0}" y="{y+96}" width="330" height="34" fill="#a9774a" stroke="{INK}" stroke-width="3"/>'
    for X in (X0+110,X0+250): q+=f'<path d="M{X-9},{y+96} a9,12 0 0 1 18,0 Z" fill="#fff6e2" stroke="{INK}" stroke-width="3"/>'
    tx=X0+110+off
    press=92 if off else 82
    q+=f'<path d="M{X0},{y+80} L{X0+110},{y+82} L{tx},{y+press} L{X0+250},{y+82} L{X0+330},{y+80}" fill="none" stroke="#111" stroke-width="4"/>'
    f=limb([(tx,y+press-31,25),(tx+6,y+10,28),(tx+14,y-16,30)])
    q+=f'<clipPath id="k{int(y)}"><rect x="{X0}" y="{y-6}" width="330" height="140"/></clipPath><g clip-path="url(#k{int(y)})"><path d="{P(f)}" fill="{SK}" stroke="{INK}" stroke-width="4"/></g>'
    col='#1d7a3a' if ok else RED
    q+=T(X0+355,y+46,'Certo' if ok else 'Errado',36,'bold',c=col)+T(X0+355,y+88,t1,29,c='#333')+T(X0+355,y+124,t2,29,c='#333')
    return q
g+=tr(y0+46,42,True,'logo atrás','do traste')+tr(y0+246,0,False,'em cima do','traste: abafa')+tr(y0+446,104,False,'longe do','traste: zumbe')
page('m-esq-'+AC,W,int(y0+620),g)
# FIG 3: direita
def pares(ox,oy,vx,vy,kk,X): 
    return ''.join(ball(ox+20,oy+((Y)-vy)*kk,f'{n}º',21,'#5a432a') for n,Y in ((5,-43),(4,-21.5),(3,0),(2,21.5),(1,43)))
kk=1340/480; vh=300
def scene(y,h): return view(30,y,1340,vh*kk,f"-1400 -165 480 {vh}",VIOLA+h)
rx=lambda X:(X+1400)*kk+30
y1=100; ry=lambda Y,y:(Y+165)*kk+y
zona=lambda y:f'<rect x="{rx(-1265)}" y="{ry(-62,y)}" width="{(1265-1035)*kk}" height="{124*kk}" rx="16" fill="{RED}" fill-opacity=".0" stroke="{RED}" stroke-width="5" stroke-dasharray="16 12"/>'
def nums(y): return ''.join(ball(rx(-945),ry(Y,y),f'{n}º',25,'#5a432a') for n,Y in ((5,-42),(4,-21),(3,0),(2,21),(1,42)))
g=T(30,56,'Mão direita de perto: polegar e indicador',42,'bold')
g+=scene(y1,dir_())+nums(y1)
g+=arrow(rx(-1024),ry(-78,y1),ry(-18,y1),12)+ball(rx(-1024),ry(-90,y1),'P',34)
g+=arrow(rx(-1088),ry(92,y1),ry(36,y1),12)+ball(rx(-1088),ry(104,y1),'I',34)
def box(x,y,w,a,b): return f'<rect x="{x}" y="{y}" width="{w}" height="104" rx="8" fill="#fff" opacity=".93"/>'+T(x+16,y+44,a,34,'bold')+T(x+16,y+86,b,30,c='#444')
g+=box(870,120,480,'Polegar para baixo','nos pares 5º, 4º e 3º')
g+=box(385,y1+vh*kk-124,480,'Indicador para cima','puxa o 2º e o 1º juntos')
y2=int(y1+vh*kk+130)
g+=T(30,y2-44,'Rasqueado: as unhas varrem as cordas',42,'bold')
g+=scene(y2,ras())+nums(y2)+worm(rx(-1012),ry(-66,y2),ry(72,y2))
g+=box(870,y2+20,480,'Costas das unhas','para baixo, num gesto só')
y3=int(y2+vh*kk)
g+=T(700,y3+52,'Toque sempre perto da boca da viola. Os números são os pares.',32,a='middle',c='#444')
page('m-dir-'+AC,W,y3+80,g)
