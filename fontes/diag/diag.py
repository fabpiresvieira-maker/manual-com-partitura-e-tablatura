from PIL import Image, ImageDraw, ImageFont
F="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"; FB="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
S=2  # scale
def font(sz,b=False): return ImageFont.truetype(FB if b else F, sz*S)
X=None
def chord(name, frets, fingers=None, barre=None, nfrets=4, sub=None, base=None):
    """frets: list 5º..1º, X=not played, 0=open. fingers same order. barre=(fret,from_idx,to_idx,finger)"""
    W,H=215*S,300*S
    im=Image.new("RGB",(W,H),"white"); d=ImageDraw.Draw(im)
    left,right=55*S,175*S; top=95*S; fh=42*S
    sx=[left+i*(right-left)/4 for i in range(5)]
    played=[f for f in frets if f not in (X,0)]
    if base is None:
        base=1
        if played and max(played)>nfrets: base=min(played)
    # title
    tw=d.textlength(name,font=font(30,True)); d.text(((W-tw)/2,8*S),name,fill="black",font=font(30,True))
    if sub:
        tw=d.textlength(sub,font=font(12)); d.text(((W-tw)/2,44*S),sub,fill="#444",font=font(12))
    # frets
    for k in range(nfrets+1):
        y=top+k*fh; w=(7 if (k==0 and base==1) else 2)*S
        d.line([(left,y),(right,y)],fill="black",width=w)
    for x in sx: d.line([(x,top),(x,top+nfrets*fh)],fill="black",width=2*S)
    R=15*S
    if base>1:
        tw=d.textlength(f"{base}ª",font=font(16,True)); d.text((left-R-6*S-tw,top+fh*0.5-10*S),f"{base}ª",fill="black",font=font(16,True))
    # open/x markers
    for i,f in enumerate(frets):
        y=top-20*S
        if f is X:
            r=7*S; d.line([(sx[i]-r,y-r),(sx[i]+r,y+r)],fill="black",width=3*S); d.line([(sx[i]-r,y+r),(sx[i]+r,y-r)],fill="black",width=3*S)
        elif f==0:
            r=8*S; d.ellipse([sx[i]-r,y-r,sx[i]+r,y+r],outline="black",width=3*S)
    if barre:
        bf,a,b,fg=barre; y=top+(bf-base+0.5)*fh
        d.rounded_rectangle([sx[a]-R*0.75,y-R*0.8,sx[b]+R*0.75,y+R*0.8],radius=R*0.8,fill="black")
        t=str(fg); tw=d.textlength(t,font=font(17,True)); d.text(((sx[a]+sx[b])/2-tw/2,y-11*S),t,fill="white",font=font(17,True))
    for i,f in enumerate(frets):
        if f in (X,0): continue
        if barre and f==barre[0] and barre[1]<=i<=barre[2]: continue
        y=top+(f-base+0.5)*fh
        d.ellipse([sx[i]-R,y-R,sx[i]+R,y+R],fill="black")
        if fingers and fingers[i]:
            t=str(fingers[i]); tw=d.textlength(t,font=font(17,True)); d.text((sx[i]-tw/2,y-11*S),t,fill="white",font=font(17,True))
    # pair labels
    for i,lab in enumerate(["5º","4º","3º","2º","1º"]):
        tw=d.textlength(lab,font=font(12)); d.text((sx[i]-tw/2,top+nfrets*fh+8*S),lab,fill="#555",font=font(12))
    return im
def row(ims,path,cols=None):
    cols=cols or len(ims); rows=(len(ims)+cols-1)//cols
    w,h=ims[0].size; out=Image.new("RGB",(w*cols,h*rows),"white")
    for k,im in enumerate(ims): out.paste(im,((k%cols)*w,(k//cols)*h))
    out.save(path)
D={
 'E':  dict(name="E", frets=[0,0,0,0,0]),
 'A':  dict(name="A", frets=[X,0,1,2,0], fingers=[0,0,1,2,0]),
 'B7': dict(name="B7", frets=[0,2,1,0,2], fingers=[0,2,1,0,3], sub="versão fácil"),
 'B7c':dict(name="B7", frets=[0,2,1,4,2], fingers=[0,2,1,4,3], sub="completo"),
 'Ac': dict(name="A", frets=[2,0,1,2,0], fingers=[3,0,1,2,0], sub="com o 5º par"),
 'Am': dict(name="Am", frets=[X,0,1,1,0], fingers=[0,0,1,2,0]),
 'E+': dict(name="E+", frets=[1,0,0,1,0], fingers=[1,0,0,2,0]),
 'F#7':dict(name="F#7", frets=[2,2,2,2,0], barre=(2,0,3,1)),
 'F#': dict(name="F#", frets=[2,2,2,2,2], barre=(2,0,4,1), sub="maior"),
 'F#m':dict(name="F#m", frets=[X,2,1,2,2], fingers=[0,2,1,3,4], sub="menor"),
 'F#+':dict(name="F#+", frets=[3,2,2,3,2], fingers=[2,0,0,3,0], barre=(2,0,4,1), sub="aumentado"),
 'F#°':dict(name="F#°", frets=[1,2,1,1,2], fingers=[0,2,0,0,3], barre=(1,0,4,1), sub="diminuto"),
 'F#°7':dict(name="F#°7", frets=[4,2,1,1,2], fingers=[4,2,1,1,3], sub="diminuto com 7ª"),
 'A5': dict(name="A", frets=[5,5,5,5,5], barre=(5,0,4,1), sub="maior",base=4),
 'Am5':dict(name="Am", frets=[X,5,4,5,5], fingers=[0,2,1,3,4], sub="menor",base=4),
 'A+5':dict(name="A+", frets=[6,5,5,6,5], fingers=[2,0,0,3,0], barre=(5,0,4,1), sub="aumentado",base=4),
 'A°5':dict(name="A°", frets=[4,5,4,4,5], fingers=[0,2,0,0,3], barre=(4,0,4,1), sub="diminuto",base=4),
}
def g(k): return chord(**D[k])
row([g('E'),g('A'),g('B7')],"tres.png")
row([g('Ac'),g('B7c')],"completos.png")
row([g('F#'),g('F#m'),g('F#+'),g('F#°')],"tipos_fs.png")
row([g('A5'),g('Am5'),g('A+5'),g('A°5')],"tipos_a.png")
row([g('E'),g('Am'),g('E+'),g('F#°7')],"faceis.png")
row([g('E'),g('A'),g('B7'),g('F#7')],"m2.png")
row([g('Am'),g('E+'),g('F#°7')],"abertos.png")
D['C#m']=dict(name="C#m", frets=[2,0,0,2,0], fingers=[1,0,0,2,0])
D['F#m7']=dict(name="F#m", frets=[X,2,1,2,2], fingers=[0,2,1,3,4])
row([g('E'),g('A'),g('B7'),g('C#m'),g('F#m7')],"m7.png")
D['E7']=dict(name="E7", frets=[0,0,0,3,0], fingers=[0,0,0,3,0])
D['C#7']=dict(name="C#7", frets=[0,1,0,2,1], fingers=[0,1,0,3,2])
D['G#m']=dict(name="G#m", frets=[X,4,3,4,4], fingers=[0,2,1,3,4], base=3)
row([g('E7'),g('F#7'),g('C#7'),g('F#m7'),g('G#m')],"m9.png")
