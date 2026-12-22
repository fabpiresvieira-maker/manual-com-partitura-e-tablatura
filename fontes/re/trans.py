import re
s=open('mi.md').read()
def R(a,b,n=None):
    global s
    c=s.count(a); assert c>=1 and (n is None or c==n),(a,c); s=s.replace(a,b)
R('# Manual de Viola Caipira para Iniciantes','# Manual de Viola Caipira para Iniciantes: Cebolão em Ré',1)
s=re.sub(r'@@DATE.*','<?claude block asof?> · <?claude block me?>\n\nEste manual é para viola afinada em **Cebolão em Ré**. Se a sua está em Cebolão em Mi, use o [manual em Mi](https://claude.ai/artifact/AHfrdJHGehTu9x4qdaNvpf). As lições e as posições dos dedos são as mesmas; mudam os nomes das notas e das cifras.',s,count=1)
# blocos com texto proprio
R('## Afinação Cebolão em Mi','## Afinação Cebolão em Ré',1)
R('O manual usa a afinação Cebolão em Mi, a mais comum para quem começa: com as cordas soltas, a viola já soa o acorde E.','O manual usa a afinação Cebolão em Ré, em que as cordas ficam mais macias: com as cordas soltas, a viola já soa o acorde D.',1)
R('5º par Si (B), 4º par Mi (E), 3º par Sol sustenido (G#), 2º par Si (B), 1º par Mi (E)','5º par Lá (A), 4º par Ré (D), 3º par Fá sustenido (F#), 2º par Lá (A), 1º par Ré (D)',1)
i=s.index('**Cebolão em Ré:** é a mesma'); j=s.index('\n',i)
s=s[:i]+'**Cebolão em Mi:** é a mesma afinação, um tom acima (Si, Mi, Sol#, Si, Mi). As posições dos dedos são idênticas; só o som fica mais agudo e as cordas mais duras. Nela, os mesmos desenhos de dedo formam os acordes E, A e B7 (em vez de D, G e A7).'+s[j:]
K='\x01%d\x01'; keep=[]
def hold(t):
    global s
    assert t in s,t; keep.append(t); s=s.replace(t,K%(len(keep)-1))
hold(s[s.index('**Cebolão em Mi:** é'):s.index('\n',s.index('**Cebolão em Mi:** é'))])
hold('A = Lá, B = Si, C = Dó, D = Ré, E = Mi, F = Fá, G = Sol')
hold(s[s.index('Este manual é para viola'):s.index('\n',s.index('Este manual é para viola'))])
hold('5º par Lá (A), 4º par Ré (D), 3º par Fá sustenido (F#), 2º par Lá (A), 1º par Ré (D)')
hold('soa o acorde D.')
R('Na afinação Cebolão em Mi, o E não','Na afinação Cebolão em Ré, o D não',1)
R('No Cebolão Mi, a pestana','No Cebolão Ré, a pestana',1)
# notas
R('Mi, Fá#, Sol#, Lá, Si, Dó#, Ré#, Mi, a escala de Mi maior','Ré, Mi, Fá#, Sol, Lá, Si, Dó#, Ré, a escala de Ré maior',1)
hold('Ré, Mi, Fá#, Sol, Lá, Si, Dó#, Ré, a escala de Ré maior')
R('as notas Mi (solto), Lá (casa 5) e Si (casa 7)','as notas Ré (solto), Sol (casa 5) e Lá (casa 7)',1)
R('nome da nota: Mi, Lá, Si.','nome da nota: Ré, Sol, Lá.',1)
R('escrita pelo nome (Mi, Lá, Si)','escrita pelo nome (Ré, Sol, Lá)',1)
R('em Mi maior','em Ré maior',3); R('no tom de Mi.','no tom de Ré.',1)
R('E = acorde de Mi maior, A = Lá maior, B7 = Si com sétima','D = acorde de Ré maior, G = Sol maior, A7 = Lá com sétima',1); hold('D = acorde de Ré maior, G = Sol maior, A7 = Lá com sétima')
R('F, F#, G, G#, A, A#, B, C, C#, D, D#, E]','D#, E, F, F#, G, G#, A, A#, B, C, C#, D]',1); hold('D#, E, F, F#, G, G#, A, A#, B, C, C#, D]')
R('(também Eaug ou E5+)','(também Daug ou D5+)',1); R('(também Edim)','(também Ddim)',1)
# cifras
M={'E':'D','A':'G','B7':'A7','F#':'E','Am':'Gm','Em':'Dm','F#m':'Em','E+':'D+','A+':'G+','F#+':'E+','E°':'D°','A°':'G°','F#°':'E°','F#°7':'E°7','A°7':'G°7','C°7':'A#°7','D#°7':'C#°7'}
tok=re.compile(r"(?<![\wÀ-ÿ#@/])(F#°7|D#°7|A°7|C°7|F#°|F#\+|F#m|F#|Am|Em|E\+|A\+|E°|A°|B7|E|A)(?![\wÀ-ÿ#+°])")
log=[]
def f(m):
    t=m.group(1); st=m.string; a,b=m.start(),m.end()
    bef=st[max(0,a-12):a]; aft=st[b:b+12]
    if t in('E','A') and bef[-1:]!='[' :
        # artigo / conjuncao no inicio de frase
        if re.match(r"\s(partitura|viola caipira|rosa|promessa|regra|cintura|mão|se |cifra)",aft) or re.match(r", se ",aft): log.append(('KEEP',bef,t,aft)); return t
    log.append((M[t],bef,t,aft)); return M[t]
import sys
out=[]
for ln in s.split('\n'):
    # nao mexe em nomes de links
    out.append(tok.sub(f,ln))
s='\n'.join(out)
R('](blob/','](blob/')
s=re.sub('\x01(\\d+)\x01',lambda m:keep[int(m.group(1))],s); s=re.sub('\x01(\\d+)\x01',lambda m:keep[int(m.group(1))],s)
open('re.md','w').write(s)
a=open('mi.md').read().split('\n')
import difflib
for l in difflib.unified_diff(a,s.split('\n'),n=0,lineterm=''):
    if l.startswith('+'): print(l[:520])
print([x for x in log if x[0]=='KEEP'])
