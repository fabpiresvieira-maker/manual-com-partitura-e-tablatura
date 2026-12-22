import sys,subprocess,warnings,logging; warnings.filterwarnings('ignore'); logging.disable(50)
import numpy as np,librosa
N=['Dó','Dó#','Ré','Ré#','Mi','Fá','Fá#','Sol','Sol#','Lá','Lá#','Si']
def melodia(a):
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',a,'-ac','1','-ar','22050','/tmp/_o.wav'],check=True)
    y,sr=librosa.load('/tmp/_o.wav',sr=None); H=256
    f,v,p=librosa.pyin(y,fmin=75,fmax=1000,sr=sr,hop_length=H,frame_length=2048)
    af=librosa.estimate_tuning(y=y,sr=sr); on=librosa.onset.onset_detect(y=y,sr=sr,hop_length=H,backtrack=False,delta=.09,wait=8)
    out=[]
    for a_,b in zip(on,list(on[1:])+[len(f)]):
        s=f[a_+2:max(a_+4,min(b-1,a_+45))]; s=s[~np.isnan(s)]
        if len(s)<3: continue
        m=np.median(librosa.hz_to_midi(s))-af; out.append((a_*H/sr,int(round(m)),(m-round(m))*100))
    return out,af
if __name__=='__main__':
    o,af=melodia(sys.argv[1]); print('desvio geral da afinacao: %+.0f cents'%(af*100)); L=[N[m%12] for _,m,_ in o]; print(len(L),' '.join(L))
    if len(sys.argv)>2:
        import difflib; g=open(sys.argv[2]).read().split(); print(len(g),' '.join(g)); print('IGUAL' if g==L else [x for x in difflib.SequenceMatcher(None,g,L).get_opcodes() if x[0]!='equal'])
