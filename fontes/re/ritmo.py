import math
W=1240; G=170; INK='#1d1a17'; RED='#b3261e'
def worm(x,y,h=74,w=9,c=RED):
    n=36; pts=[(x+w*math.sin(i/n*3*2*math.pi),y+i/n*(h-20)) for i in range(n+1)]
    return f'<path d="M'+' L'.join(f'{a:.1f},{b:.1f}' for a,b in pts)+f' L{x},{y+h-14}" fill="none" stroke="{c}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/><path d="M{x-15},{y+h-22} L{x+15},{y+h-22} L{x},{y+h} Z" fill="{c}"/>'
def P(x,y,r=27): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{INK}"/><text x="{x}" y="{y+r*.42}" text-anchor="middle" font-size="{r*1.2}" font-weight="bold" fill="#fff" font-family="DejaVu Serif">P</text>'
def I(x,y,r=27): return f'<circle cx="{x}" cy="{y}" r="{r-2}" fill="#fff" stroke="{INK}" stroke-width="4"/><text x="{x}" y="{y+r*.42}" text-anchor="middle" font-size="{r*1.2}" font-weight="bold" fill="{INK}" font-family="DejaVu Serif">I</text>'
def T(x,y,t,s=30,b=False,a='middle',c=INK): return f'<text x="{x}" y="{y}" text-anchor="{a}" font-size="{s}" {"font-weight=\'bold\'" if b else ""} fill="{c}">{t}</text>'
def page(name,body,h,w=W): open(name+'.html','w').write(f'<html><body style="margin:0"><svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" style="font-family:\'DejaVu Sans\';background:#fff">{body}</svg></body></html>')
# legenda
b=''
for k,(sym,t,l1,l2) in enumerate([(worm(0,-48,96,11),'Rasqueado','“tchá”: as unhas','varrem para baixo'),(P(0,0,44),'P = polegar','“pum”: toca','o par grave'),(I(0,0,44),'I = indicador','“i”: puxa o 2º','e o 1º pares juntos')]):
    x=75+k*410; b+=f'<g transform="translate({x} 95)">{sym}</g>'+T(x+62,72,t,32,True,'start')+T(x+62,110,l1,27,False,'start','#333')+T(x+62,143,l2,27,False,'start','#333')
page('legenda',b,190)
def song(name,beats,pick,lines,groups=None,ways=('PI','PR')):
    n=len(ways); BH=84*n; o='';y=20;bw=(W-G-20)/2; last=None
    for li,bars in enumerate(lines):
        if groups and li in groups: o+=T(G,y+30,groups[li],27,True,'start',RED); y+=48
        if n>1:
            for q in range(n): o+=T(G-20,y+93+84*q,f'{q+1}º jeito',25,False,'end','#444')
        if li==0: o+=T(G-14,y+42+BH+44,pick,34,True,'end')
        for bi,(ch,sy) in enumerate(bars):
            x0=G+bi*bw; cell=bw/len(sy)
            o+=f'<rect x="{x0}" y="{y+42}" width="{bw}" height="{BH}" fill="{"#faf5ea" if bi%2==0 else "#fff"}" stroke="{INK}" stroke-width="2.5"/>'
            for q in range(1,n): o+=f'<path d="M{x0},{y+42+84*q} L{x0+bw},{y+42+84*q}" stroke="#c9bfae" stroke-width="1.5"/>'
            ch=ch or {0:last}; last=ch[max(ch)]
            for p,c in ch.items(): o+=T(x0+cell*(p+.5),y+32,c,36,True)
            bt=bw/beats
            for q,w in enumerate(ways):
                cy=y+84+84*q; hit=I if w[1]=='I' else (lambda x,yy: worm(x,yy-37))
                for k in range(beats):
                    cx=x0+bt*k+cell/2
                    if beats==2: o+=P(cx,cy)+hit(cx+cell,cy)
                    else: o+=(P if k==0 else hit)(cx,cy)
            for k,t in enumerate(sy):
                if t: o+=T(x0+cell*(k+.5),y+42+BH+44,t,34 if beats==2 else 32,True)
        y+=BH+112
    page(name,o,y)
E_,B={0:'D'},{0:'A7'}; N={}
song('r-ciranda',2,'Ci-',[
 [(E_,['ran-','da,','ci-','ran-']),(N,['di-','nha,','va-','mos'])],
 [(B,['to-','dos','ci-','ran-']),(E_,['dar.','','Va-','mos'])],
 [(B,['dar','a','mei-','a']),(N,['vol-','ta,','vol-','ta e'])],
 [({0:'D',2:'A7'},['mei-','a','va-','mos']),(E_,['dar.','','',''])]],ways=('PI',))
song('r-cravo',3,'O',[
 [(E_,['cra-','vo bri-','gou com a']),(B,['ro-','sa','de-'])],
 [(N,['bai-','xo de u-','ma sa-']),(E_,['ca-','da.','O'])],
 [(N,['cra-','vo sa-','iu fe-']),(B,['ri-','do,','e a'])],
 [(N,['ro-','sa des-','peda-']),(E_,['ça-','da.',''])]])
song('r-peixe',2,'Co-mo',[
 [(B,['po-','de o','pei-','xe']),(E_,['vi-','vo','vi-','ver'])],
 [(B,['fo-','ra','da á-','gua']),(E_,['fri-','a?','Co-','mo'])],
 [({0:'G'},['po-','de-','rei','vi-']),(N,['ver,','','co-','mo'])],
 [(N,['po-','de-','rei','vi-']),(E_,['ver','','sem','a'])],
 [(B,['tu-','a,','sem','a']),(E_,['tu-','a,','sem','a'])],
 [(B,['tu-','a','com-','pa-']),(E_,['nhi-','a?','',''])]],{0:'Cante estas duas linhas 2 vezes',2:'Depois siga até o fim'})
n4=['1','e','2','e']
song('r-treino',2,'',[[(E_,n4),(E_,n4)],[(B,n4),(E_,n4)],[({0:'G'},n4),(E_,n4)],[(B,n4),(E_,n4)]])
