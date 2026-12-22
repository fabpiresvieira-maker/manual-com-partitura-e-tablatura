import subprocess,os
from concurrent.futures import ThreadPoolExecutor
HEAD=r'''\version "2.24.0"
\header { tagline = ##f }
\paper { indent = 13\mm short-indent = 13\mm line-width = 130\mm ragged-right = ##f
  #(define fonts (set-global-fonts #:roman "DejaVu Sans" #:sans "DejaVu Sans")) }
viola = \stringTuning <a d' fis' a' d''>
tw = \once \override TextScript.font-size = #1
'''
def score(staff,tab,chords=None,lyr=[],notime=False,key=True):
    c=r'\new ChordNames { \transpose e d { \chordmode { %s } } }'%chords if chords else ''
    L=''.join(r'\new Lyrics \lyricmode { \override LyricText.font-size = #0 \override LyricText.self-alignment-X = #CENTER %s }'%l+'\n' for l in lyr)
    nt=r'\omit Staff.TimeSignature' if notime else ''
    return HEAD+r'''\score { <<
 %s
 \new Staff \with { instrumentName = \markup \fontsize #-1 "Partitura" } { \clef treble \numericTimeSignature %s \transpose e d { %s } }
 %s
 \new TabStaff \with { instrumentName = \markup \fontsize #-1 "Tablatura" stringTunings = \viola } { \transpose e d { %s } }
>> \layout { \context { \TabStaff \override TimeSignature.stencil = ##f \override Clef.stencil = ##f \override StaffSymbol.staff-space = #1.6 }
  \context { \Score \omit BarNumber } \context { \Staff \override InstrumentName.self-alignment-X = #RIGHT } } }
'''%(c,nt,staff,L,tab)
def ly(ws,d): return ' '.join('"%s"%s'%(w,d) for w in ws)
F={}
cad=r'\cadenzaOn '; 
n=['b','e\'','gis\'','b\'','e\'\'']
F['afinacao']=score(cad+r'\key e \major '+' '.join('%s1^\\markup \\fontsize #1 "%dº par"'%(p,5-i) for i,p in enumerate(n))+r' \bar "|."',
  cad+' '.join('%s1\\%d'%(p,5-i) for i,p in enumerate(n))+r' \bar "|."',lyr=[ly(['Lá','Ré','Fá#','Lá','Ré'],1),ly(['A','D','F#','A','D'],1)],notime=True)
E_="<b e' gis' b' e''>"; A_="<e' a' cis'' e''>"; B_="<b fis' a' b' fis''>"
Et=r"<b\5 e'\4 gis'\3 b'\2 e''\1>"; At=r"<e'\4 a'\3 cis''\2 e''\1>"; Bt=r"<b\5 fis'\4 a'\3 b'\2 fis''\1>"
F['nota-cifra']=score(cad+r"\key e \major e''1 a''1 b''1 "+r'\bar "||" '+f'{E_}1 {A_}1 {B_}1 '+r'\bar "|."',
  cad+r"e''1\1 a''1\1 b''1\1 "+r'\bar "||" '+f'{Et}1 {At}1 {Bt}1 '+r'\bar "|."',chords='s1*3 e1 a1 b1:7',lyr=[ly(['Ré','Sol','Lá'],1)],notime=True)
dn=r'''^\markup \with-color "#b3261e" \override #'(line-cap-style . round) \combine \path #0.24 #'((moveto 0.00 3.40) (lineto 0.21 3.32) (lineto 0.33 3.23) (lineto 0.33 3.15) (lineto 0.21 3.07) (lineto 0.00 2.98) (lineto -0.21 2.90) (lineto -0.33 2.82) (lineto -0.33 2.73) (lineto -0.21 2.65) (lineto -0.00 2.57) (lineto 0.21 2.48) (lineto 0.33 2.40) (lineto 0.33 2.32) (lineto 0.21 2.23) (lineto 0.00 2.15) (lineto -0.21 2.07) (lineto -0.33 1.98) (lineto -0.33 1.90) (lineto -0.21 1.82) (lineto -0.00 1.73) (lineto 0.21 1.65) (lineto 0.33 1.57) (lineto 0.33 1.48) (lineto 0.21 1.40) (lineto 0.00 1.32) (lineto -0.21 1.23) (lineto -0.33 1.15) (lineto -0.33 1.07) (lineto -0.21 0.98) (lineto -0.00 0.90)) \override #'(filled . #t) \path #0.05 #'((moveto -0.6 0.95) (lineto 0.6 0.95) (lineto 0 0) (closepath))'''
F['batida1']=score(r"\time 4/4 \key e \major "+' | '.join(' '.join(x+'4'+dn for _ in range(4)) for x in (E_,A_,B_,E_)).replace(E_+'4'+dn+' | '+A_,E_+'4'+dn+' | '+A_)+r' \bar "|."',
  r"\time 4/4 "+' | '.join(' '.join([x+'4']*4) for x in (Et,At,Bt,Et))+r' \bar "|."',chords='e1 a b:7 e',lyr=[ly(['1','2','3','4']*4,4)])
def toada(l): return r' | '.join(' '.join(l[i%len(l)] if 0 else x for x in b) for b in l)
P=r'''^\markup \fontsize #0 \override #'(font-name . "DejaVu Serif Bold") "P"'''; D=r'''^\markup \fontsize #0 \override #'(font-name . "DejaVu Serif Bold") "I"'''
def bar(b,hi,k,m): return ' '.join([b+k+P]+[hi+k+D]*m)
E2=("e'","<b' e''>"); A2=("a'","<cis'' e''>"); B2=("fis'","<b' fis''>")
Et2=("e'%s\\4",r"<b'\2 e''\1>"); At2=("a'%s\\3",r"<cis''\2 e''\1>"); Bt2=("fis'%s\\4",r"<b'\2 fis''\1>")
F['toada']=score(r"\time 2/4 \key e \major "+' | '.join(bar(*x,'8',1)+' '+bar(*x,'8',1)+(r' \break' if k==1 else '') for k,x in enumerate((E2,A2,B2,E2)))+r' \bar "|."',
  r"\time 2/4 "+' | '.join(' '.join([x[0]%'8',x[1]+'8']*2) for x in (Et2,At2,Bt2,Et2))+r' \bar "|."',chords='e2 a b:7 e',lyr=[ly(['pum','i']*8,8)])
RS={'E':("<gis' b' e''>",r"<gis'\3 b'\2 e''\1>"),'A':("<a' cis'' e''>",r"<a'\3 cis''\2 e''\1>"),'B':("<a' b' fis''>",r"<a'\3 b'\2 fis''\1>")}
BA={'E':(E2,Et2),'A':(A2,At2),'B':(B2,Bt2)}
F['valsa']=score(r"\time 3/4 \key e \major "+' | \\noBreak '.join(bar(*x,'4',2) for x in (E2,B2,B2,E2))+r' \break '+' | \\noBreak '.join(BA[c][0][0]+'4'+P+(' '+RS[c][0]+'4'+dn)*2 for c in 'EBBE')+r' \bar "|."',
  r"\time 3/4 "+' | \\noBreak '.join(' '.join([x[0]%'4',x[1]+'4',x[1]+'4']) for x in (Et2,Bt2,Bt2,Et2))+' | '+' | \\noBreak '.join(BA[c][1][0]%'4'+(' '+RS[c][1]+'4')*2 for c in 'EBBE')+r' \bar "|."',chords='e2. b:7 b:7 e e b:7 b:7 e',lyr=[ly(['pum','i','i']*4+['pum','tchá','tchá']*4,4)]).replace('LyricText.font-size = #0','LyricText.font-size = #-1.5')
F['guarania']=score(r"\time 3/4 \key e \major "+' | '.join((BA[c][0][0]+'8'+P+' '+RS[c][0]+'8'+dn+' ')*2+BA[c][0][0]+'4'+P+(r' \break' if k==1 else '') for k,c in enumerate('EABE'))+r' \bar "|."',
  r"\time 3/4 "+' | '.join((BA[c][1][0]%'8'+' '+RS[c][1]+'8 ')*2+BA[c][1][0]%'4' for c in 'EABE')+r' \bar "|."',chords='e2. a b:7 e',lyr=['"pum"8 "tchá"8 "pum"8 "tchá"8 "pum"4 '*4])
hi="e'' fis'' gis'' a'' b'' cis''' dis''' e'''".split(); lo="cis'' dis'' e'' fis'' gis'' a'' b'' cis'''".split()
F['tercas']=score(cad+r"\key e \major "+' '.join('<%s %s>1^\\markup \\fontsize #1 \\circle "%d"'%(l,h,i+1) for i,(l,h) in enumerate(zip(lo,hi)))+r' \bar "|."',
  cad+' '.join('<%s\\2 %s\\1>1'%z for z in zip(lo,hi))+r' \bar "|."',
  lyr=[ly('Ré Mi Fá# Sol Lá Si Dó# Ré'.split(),1),ly('Si Dó# Ré Mi Fá# Sol Lá Si'.split(),1)],notime=True)
c="eis' fis' g' gis' a' ais' b' bis' cis'' d'' dis'' e''".split()
F['casas']=score(cad+' '.join('%s1^\\markup \\fontsize #1 \\bold "%s"'%z for z in zip(c,'D# E F F# G G# A A# B C C# D'.split()))+r' \bar "|."',
  cad+' '.join(x+'1\\4' for x in c)+r' \bar "|."',notime=True)
hi2="b' cis'' dis'' e'' fis'' gis'' a'' b''".split(); lo2="gis' a' b' cis'' dis'' e'' fis'' gis''".split()
F['tercas2']=score(cad+r"\key e \major "+' '.join('<%s %s>1^\\markup \\fontsize #1 \\circle "%d"'%(l,h,i+1) for i,(l,h) in enumerate(zip(lo2,hi2)))+r' \bar "|."',
  cad+' '.join('<%s\\3 %s\\2>1'%z for z in zip(lo2,hi2))+r' \bar "|."',
  lyr=[ly('Lá Si Dó# Ré Mi Fá# Sol Lá'.split(),1),ly('Fá# Sol Lá Si Dó# Ré Mi Fá#'.split(),1)],notime=True)
F_only=__import__('sys').argv[1:]
F={k:v for k,v in F.items() if not F_only or k in F_only}
def run(k):
    open(k+'.ly','w').write(F[k])
    r=subprocess.run(['lilypond','-dcrop','-dresolution=260','--png','-o',k,k+'.ly'],capture_output=True,text=True)
    return k,r.returncode,[l for l in r.stderr.splitlines() if 'error' in l.lower() or 'warning' in l.lower()][:4]
with ThreadPoolExecutor(4) as ex:
    for r in ex.map(run,F): print(r)
from PIL import Image
for k in F:
    im=Image.open(k+'.cropped.png').convert('RGB'); o=Image.new('RGB',(im.width+80,im.height+70),'white'); o.paste(im,(40,35)); o.save('f-'+k+'.png'); print(k,o.size)
ims=[Image.open('f-'+k+'.png') for k in F]
W=max(i.width for i in ims)
for n,g in enumerate((ims[:4],ims[4:])):
    s=Image.new('RGB',(W,sum(i.height for i in g)),'white'); y=0
    for i in g: s.paste(i,(0,y)); y+=i.height
    s.save('sheet%d.png'%n)
