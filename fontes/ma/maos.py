import sys,re,math
from shapely.geometry import Point,MultiPoint
from shapely.ops import unary_union
sys.path.insert(0,'../vi')
src=open('../vi/viola.py').read().split('# rotulos')[0]
ns={}; exec(src,ns); D1,D2,fy=ns['draw1'],ns['draw'],ns['fy']
INK='#2b2118'; SK='#eebd94'; SH='#d99f74'; NAIL='#fbe3d2'; RED='#b3261e'
VIOLA=f'<g transform="rotate(90) translate(-640 0)">{D1}{D2}</g>'
def limb(pts):
    g=[Point(x,y).buffer(r,32) for x,y,r in pts]
    return unary_union([unary_union([g[i],g[i+1]]).convex_hull for i in range(len(g)-1)]).buffer(6).buffer(-10).buffer(4)
def P(g):
    if g.geom_type!='Polygon': g=max(g.geoms,key=lambda q:q.area)
    return 'M'+' L'.join(f'{x:.1f},{y:.1f}' for x,y in g.exterior.coords)+'Z'
def hand(fingers,palm,sw=3,behind=None):
    """fingers: lista (pontos, unha?) na ordem de tras pra frente"""
    F=[limb(f[0]) for f in fingers]; pal=unary_union([limb(p) for p in palm]).buffer(40).buffer(-62).buffer(22)
    s=''
    allu=unary_union(F+[pal]).buffer(5).buffer(-5)
    s+=f'<path d="{P(pal)}" fill="{SK}" stroke="{INK}" stroke-width="{sw}"/>'
    for f,g in zip(fingers,F):
        s+=f'<path d="{P(g)}" fill="{SK}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round"/>'
        pts=f[0]
        # dobras nas juntas
        for i in range(1,len(pts)-1):
            x,y,r=pts[i]; dx=pts[i+1][0]-pts[i-1][0]; dy=pts[i+1][1]-pts[i-1][1]; n=math.hypot(dx,dy); ux,uy=dx/n,dy/n
            if i<=f[2]:
              for k in (-2.5,2.5):
                a=(x+ux*k-uy*r*.5,y+uy*k+ux*r*.5); b=(x+ux*k+uy*r*.5,y+uy*k-ux*r*.5)
                s+=f'<path d="M{a[0]:.1f},{a[1]:.1f} Q{x+ux*k*2.2:.1f},{y+uy*k*2.2:.1f} {b[0]:.1f},{b[1]:.1f}" fill="none" stroke="{SH}" stroke-width="{sw*.6}" stroke-linecap="round"/>'
        if f[1]:
            x,y,r=pts[0]; x2,y2,_=pts[1]; an=math.degrees(math.atan2(y2-y,x2-x))
            s+=f'<rect x="{-r*.75}" y="{-r*.62}" width="{r*1.5}" height="{r*1.24}" rx="{r*.55}" transform="translate({x} {y}) rotate({an})" fill="{NAIL}" stroke="{INK}" stroke-width="{sw*.5}"/>'
    # emenda dedo/palma sem linha
    s+=f'<path d="{P(pal.buffer(-sw*.5))}" fill="{SK}"/>'
    s+=f'<path d="{P(allu)}" fill="none" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round"/>'
    return s
c1=-(fy(1)-13); c2=-(fy(2)-12)
# --- mao esquerda (desenho do G/A: dedo 1 no 3o par casa 1, dedo 2 no 2o par casa 2)
mid=lambda n:-(fy(n-1)*.42+fy(n)*.58)
K1,K2,K3,K4=[mid(n) for n in (1,2,3,4)]
ESQ=hand([
 ([(K4,17,11),(-531,72,12.5),(-524,128,14.5)],True,1),
 ([(K3,16,12),(-474,72,14),(-483,130,16)],True,1),
 ([(K2,16,12.5),(-420,70,14.5),(-441,130,16.5)],True,1),
 ([(K1,17,12.5),(-366,72,14.5),(-399,132,16.5)],True,1)],
 [[(-402,146,26),(-441,150,28),(-485,150,28),(-516,146,24)],[(-436,165,46),(-456,215,48),(-484,300,42),(-510,420,46)],[(-494,170,40),(-484,230,44)]])
POL=limb([(-440,-28,14),(-442,10,16),(-452,135,19)])
# --- mao direita
def dir_(ab=False):
    return hand([
     ([(-1262,34,10),(-1264,2,12),(-1246,-48,14)],False,1),
     ([(-1222,46,11.5),(-1228,8,13.5),(-1210,-58,16)],False,1),
     ([(-1176,50,12),(-1186,8,14),(-1172,-68,16.5)],False,1),
     ([(-1122,36,12),(-1146,-4,14),(-1134,-74,16.5)],False,1),
     ([(-1052,-30,14),(-1084,-62,16.5),(-1140,-112,20)],True,1)],
     [[(-1134,-84,20),(-1172,-80,22),(-1210,-70,22),(-1246,-58,18)],[(-1192,-108,50),(-1230,-170,44),(-1290,-260,38),(-1390,-390,46)],[(-1150,-118,24),(-1200,-170,34)]])

def ras():
    return hand([
     ([(-1290,64,10),(-1284,22,12),(-1252,-48,14)],True,1),
     ([(-1240,86,11.5),(-1238,34,13.5),(-1214,-58,16)],True,1),
     ([(-1186,92,12),(-1190,38,14),(-1172,-68,16.5)],True,1),
     ([(-1130,78,12),(-1142,26,14),(-1134,-74,16.5)],True,1),
     ([(-1062,-72,14),(-1092,-88,16.5),(-1140,-116,20)],True,1)],
     [[(-1134,-84,20),(-1172,-80,22),(-1210,-70,22),(-1246,-58,18)],[(-1192,-108,50),(-1230,-170,44),(-1290,-260,38),(-1390,-390,46)],[(-1150,-118,24),(-1200,-170,34)]])
