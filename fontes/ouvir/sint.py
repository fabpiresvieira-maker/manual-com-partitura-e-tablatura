import numpy as np,soundfile as sf
rng=np.random.default_rng(1); SR=44100
O={1:(62,62),2:(57,57),3:(42+12,66),4:(50,62),5:(45,57)}
def ks(f,d):
    n=int(SR*d); N=int(SR/f); b=rng.uniform(-1,1,N); b=np.convolve(b,np.ones(4)/4,'same'); y=np.zeros(n)
    for i in range(0,n,N):
        m=min(N,n-i); y[i:i+m]=b[:m]; b=.996*.5*(b+np.roll(b,1))
    return y
S="2:0/1 2:0/1 3:0/.5 1:0/.5 2:4/.5 2:2/.5 2:0/1 3:0/1 2:2/1 2:2/1 3:1/.5 1:0/.5 2:4/.5 2:2/.5 2:0/1 2:0/1 2:0/1 1:0/1 1:0/.5 1:0/.5 1:2/.5 1:0/.5 2:4/1 2:0/1 2:2/1 2:0/1 2:4/.5 2:0/.5 3:1/.5 4:2/.5 4:0/1 4:0/1".split()
N=['Dó','Dó#','Ré','Ré#','Mi','Fá','Fá#','Sol','Sol#','Lá','Lá#','Si']
t=.4; y=np.zeros(SR*26); g=[]
for s in S:
    p,r=s.split(':'); f,d=r.split('/'); d=float(d)*.6
    for k,m in enumerate(O[int(p)]):
        q=ks(440*2**((m+int(f)-69+(.04 if k else 0))/12),d*1.25)*(1 if k==0 else .6); i=int((t+k*.006)*SR); y[i:i+len(q)]+=q
    g.append(N[(O[int(p)][0]+int(f))%12]); t+=d
y=y[:int((t+.6)*SR)]; y=y/abs(y).max()*.6+rng.normal(0,.006,int((t+.6)*SR)); sf.write('t.wav',y,SR); open('t.txt','w').write(' '.join(g))
