import subprocess
from concurrent.futures import ThreadPoolExecutor
src=open('gen.py').read(); HEAD=src.split("HEAD=r'''")[1].split("'''")[0].replace('indent = 13','indent = 13').replace('130\\mm ragged','135\\mm ragged')
S={"b":5,"dis'":5,"e'":4,"fis'":4,"gis'":3,"a'":3,"b'":2,"cis''":2,"dis''":2,"e''":1,"fis''":1}
def tabify(m):
    o=[]
    for w in m.split():
        import re
        g=re.match(r"^([a-g](?:is)?'*)(\d+)(.*)$",w)
        if g and g[1] in S: o.append(g[1]+g[2]+'\\'+str(S[g[1]])+g[3].replace('(','').replace(')',''))
        else: o.append(w)
    return ' '.join(o)
def song(meter,part,mel,ch,ly):
    pre=r'\time %s \key e \major \partial %s '%(meter,part)
    return HEAD+r'''\score { <<
 \new ChordNames { \set chordChanges = ##f \transpose e d { \chordmode { %s } } }
 \new Staff \with { instrumentName = \markup \fontsize #-1 "Partitura" } { \clef treble \numericTimeSignature \new Voice = "m" { \transpose e d { %s %s \bar "|." } } }
 \new Lyrics \lyricsto "m" { \override LyricText.font-size = #-0.5 %s }
 \new TabStaff \with { instrumentName = \markup \fontsize #-1 "Tablatura" stringTunings = \viola } { \transpose e d { %s %s \bar "|." } }
>> \layout { \context { \TabStaff \override TimeSignature.stencil = ##f \override Clef.stencil = ##f \override StaffSymbol.staff-space = #1.6 }
 \context { \Score \omit BarNumber } } }
'''%(ch,pre,mel,ly,pre.replace(r'\key e \major',''),tabify(mel))
F={}
F['ciranda']=song('2/4','8',r"b8 | e'8 e'8 gis'8 gis'8 | b'8 b'8 a'8 gis'8 | fis'8 a'8 gis'8 fis'8 | e'4 \break gis'8 b'8 | a'8 gis'8 fis'8 e'8 | dis'8 b8 a'8 fis'8 | gis'8 e'8 fis'8 dis'8 | e'4 r8",
 "s8 e2 s b:7 e s b:7 s e4.",
 'Ci -- ran -- da, ci -- ran -- di -- nha, va -- mos to -- dos ci -- ran -- dar. Va -- mos dar a mei -- a vol -- ta, vol -- "ta e" mei -- a va -- mos dar.')
F['cravo']=song('3/4','4',r"b'4 | b'4 gis'8 e''8 dis''8 cis''8 | b'4 a'4 cis''4 | cis''4 a'8 e''8 dis''8 cis''8 | b'4 b'4 \break b'4 | e''4 e''8 e''8 fis''8 e''8 | dis''4 cis''4 cis''4 | b'4 dis''8 b'8 a'8 fis'8 | e'4 e'4",
 "s4 e2. b:7 s e s b:7 s e2",
 'O cra -- vo bri -- gou "com a" ro -- sa de -- bai -- xo "de u" -- ma sa -- ca -- da. O cra -- vo sa -- iu fe -- ri -- do, "e a" ro -- sa des -- pe -- da -- ça -- da.')
A=r"b'8 a'8 a'8 cis''8 | cis''8 b'8 gis'8 b'8 | "
F['peixe']=song('2/4','4',r"gis'8 b'8 | "+A+r"b'8 a'8 fis'8 a'8 | a'8 gis'8 \break gis'8 b'8 | "+A+r"b'8 a'8 fis'8 gis'8 | e'8 e'8 \break e'16 e'16 r8 | cis''8 cis''8 dis''8 e''8 | cis''4 e'8 e'8 | cis''8 dis''8 e''8 dis''8 | cis''8( b'8) \break gis'8 b'8 | ".replace(r"e'16 e'16 r8",r"e'8 e'8")+A+r"b'8 a'8 fis'8 gis'8 | e'8 e'8 r4",
 "e4 b2:7 e b:7 e b:7 e b:7 e a s s e b:7 e b:7 e",
 'Co -- mo po -- "de o" pei -- xe vi -- vo vi -- ver fo -- ra "da á" -- gua fri -- a? Co -- mo po -- "de o" pei -- xe vi -- vo vi -- ver fo -- ra "da á" -- gua fri -- a? Co -- mo po -- de -- rei vi -- ver, co -- mo po -- de -- rei vi -- ver sem a tu -- a, sem a tu -- a, sem a tu -- a com -- pa -- nhi -- a?')
F={'ciranda':F['ciranda']}
def run(k):
    open(k+'.ly','w').write(F[k]); r=subprocess.run(['lilypond','-dcrop','-dresolution=260','--png','-o',k,k+'.ly'],capture_output=True,text=True)
    return k,r.returncode,[l for l in r.stderr.splitlines() if 'error' in l.lower() or 'warning' in l.lower()][:5]
with ThreadPoolExecutor(3) as ex:
    for r in ex.map(run,F): print(r)
from PIL import Image
for k in F:
    im=Image.open(k+'.cropped.png').convert('RGB'); o=Image.new('RGB',(im.width+80,im.height+70),'white'); o.paste(im,(40,35)); o.save('f-'+k+'.png'); print(k,o.size)
