import sys; sys.path.insert(0,'../cb')
src=open('../diag/diag.py').read().split('row([g(')[0]; exec(src+'''
N={'E':'D','A':'G','B7':'A7','B7c':'A7','Ac':'G','Am':'Gm','E+':'D+','F#':'E','F#m':'Em','F#+':'E+','F#°':'E°','F#°7':'E°7','A5':'G','Am5':'Gm','A+5':'G+','A°5':'G°'}
for k,v in N.items(): D[k]['name']=v
''')
from PIL import Image,ImageDraw
def dg(k):
    im=chord(**D[k],nfrets=3); return im.crop((0,0,im.width,258*S)).resize((int(im.width*.8),int(258*S*.8)),Image.LANCZOS)
C={'batida1':['E','A','B7'],'toada':['E','A','B7'],'valsa':['E','B7'],'guarania':['E','A','B7'],'ciranda':['E','B7'],'cravo':['E','B7'],'peixe':['E','A','B7']}
for k,cs in C.items():
    a=Image.open('f-%s.png'%k).convert('RGB'); ds=[dg(c) for c in cs]; gap=40
    w=sum(d.width for d in ds)+gap*(len(ds)-1); h=ds[0].height
    o=Image.new('RGB',(a.width,a.height+h+45),'white'); o.paste(a,(0,0))
    ImageDraw.Draw(o).line([(60,a.height+5),(a.width-60,a.height+5)],fill='#bbbbbb',width=2)
    x=(a.width-w)//2
    for d in ds: o.paste(d,(x,a.height+28)); x+=d.width+gap
    o.save('c-'+k+'.png'); print(k,o.size)
