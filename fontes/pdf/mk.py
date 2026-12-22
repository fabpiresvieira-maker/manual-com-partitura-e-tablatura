import re,glob,base64,sys,markdown
sys.path.insert(0,'../vi'); ns={}; exec(open('../vi/viola.py').read().split('# rotulos')[0],ns)
W=[112,140,140,122,118,128,120,96,140,142,132,128,140,140,118,132,138,112,132,124,138,140,140,140,120]
b64=lambda p:base64.b64encode(open(p,'rb').read()).decode()
def font(fam,f,w,s): return f"@font-face{{font-family:'{fam}';font-weight:{w};font-style:{s};src:url(data:font/woff2;base64,{b64(glob.glob('f/*/package/files/'+f)[0])})}}"
F=''.join([font('Lora','lora-latin-600-normal.woff2',600,'normal'),font('Lora','lora-latin-700-normal.woff2',700,'normal')]+[font('SS',f'source-sans-3-latin-{w}-normal.woff2',w,'normal') for w in(400,600)]+[font('SS','source-sans-3-latin-400-italic.woff2',400,'italic')])
CSS=F+'''
@page{size:A4;margin:17mm 20mm 18mm;@bottom-left{content:"Manual de Viola Caipira · NOME";font:9pt SS;color:#8a7a66}@bottom-right{content:counter(page);font:600 10pt SS;color:#8a5a34}}
@page capa{margin:0;@bottom-left{content:none}@bottom-right{content:none}}
*{box-sizing:border-box}html{-webkit-print-color-adjust:exact}body{margin:0;font:400 11.5pt/1.48 SS;color:#241c15}
.capa{page:capa;break-after:page;width:210mm;height:296.5mm;background:#f6ead2;position:relative;overflow:hidden}
.capa .faixa{position:absolute;left:0;top:0;bottom:0;width:9mm;background:#b3261e}
.capa h1{position:absolute;left:24mm;top:32mm;width:105mm;margin:0;font:700 45pt/1.06 Lora;color:#2b2118}
.capa .af{position:absolute;left:24mm;top:132mm;background:#b3261e;color:#fff;font:600 19pt SS;padding:2.5mm 6mm;border-radius:2mm}
.capa .t{position:absolute;left:24mm;top:154mm;width:82mm;font:400 15pt/1.4 SS;color:#4b3a29}
.capa .au{position:absolute;left:24mm;bottom:28mm;font:700 23pt Lora;color:#2b2118}.capa .au small{display:block;font:400 12.5pt SS;color:#6b5945;margin-top:1mm}
.capa svg{position:absolute;right:-14mm;top:10mm;height:278mm}
h2{font:700 21pt/1.2 Lora;color:#8a2a1e;margin:9mm 0 3mm;break-after:avoid}h3{font:600 14.5pt/1.25 Lora;margin:6mm 0 2mm;break-after:avoid}
h2.nova{break-before:page;margin-top:0}
p{margin:0 0 2.8mm;orphans:3;widows:3}ul,ol{margin:0 0 3.2mm;padding-left:6.5mm}li{margin-bottom:1mm;break-inside:avoid}li::marker{color:#b3261e;font-weight:600}
.junto{break-inside:avoid}.antes{break-after:avoid}
.fig{text-align:center;margin:2mm 0 4mm;break-inside:avoid}.fig img{max-width:100%;vertical-align:top}
table{width:100%;border-collapse:collapse;margin:1mm 0 4mm;font-size:10.8pt;break-inside:avoid}th{background:#8a5a34;color:#fff;text-align:left;font-weight:600}th,td{padding:1.5mm 2.5mm;border-bottom:.3mm solid #ddcdb2;vertical-align:top}tr:nth-child(even) td{background:#fbf5e8}
pre{background:#fbf5e8;border-left:1.2mm solid #b3261e;padding:2.5mm 4mm;margin:0 0 3mm;font:400 12.5pt/1.55 SS;white-space:pre-wrap;break-inside:avoid}pre b{color:#b3261e}
.mus{font:700 15.5pt Lora;color:#2b2118;margin:0 0 2.5mm;break-after:avoid}.mus.nova{break-before:page}
a{color:#8a2a1e}.sq{display:inline-block;width:4mm;height:4mm;border:.4mm solid #8a5a34;border-radius:.8mm;margin-right:2.5mm;vertical-align:-.6mm}.nob{list-style:none;padding-left:0}
.logo2{break-before:page}
'''
def make(k,nome):
    s=open(f'../../manuais/manual-{k}.md').read(); s=re.sub(r'^# .*\n+.*\n+','',s,count=1)
    n=[0]; ims=sorted(glob.glob(f'i{k}/*.png'))
    def im(m):
        i=n[0]; n[0]+=1; alt=m[1].replace('"','&quot;')
        return f'<div class="fig" id="g{i}"><img alt="{alt}" style="width:{W[i]}mm" src="data:image/png;base64,{b64(ims[i])}"></div>'
    s=re.sub(r'^\*Image: (.*)\*$',im,s,flags=re.M); assert n[0]==25==len(ims)
    h=markdown.markdown(s,extensions=['tables','fenced_code','sane_lists'])
    h=h.replace('<pre><code>','<pre>').replace('</code></pre>','</pre>')
    h=re.sub(r'<pre>.*?</pre>',lambda m:re.sub(r'\[([A-G]7?)\]',r'<b>[\1]</b>',m[0]),h,flags=re.S)
    h=re.sub(r'<li>\[ \] ',r'<li><span class="sq"></span>',h); h=re.sub(r'<ul>(\s*<li><span class="sq">)',r'<ul class="nob">\1',h)
    h=re.sub(r'<p><strong>(\d\. [^<]*acordes[^<]*)</strong></p>',lambda m:f'<p class="mus{" nova" if m[1][0] in "123" else ""}">{m[1]}</p>',h)
    # titulo curto gruda no que vem depois
    h=re.sub(r'<p>((?:(?!</p>).)*:)</p>',r'<p class="antes">\1</p>',h,flags=re.S)
    h=re.sub(r'<p>(<strong>[^<]*</strong>(?:[^<]{0,140}))</p>(\s*<(?:div|ul|ol|table))',r'<p class="antes">\1</p>\2',h)
    h=re.sub(r'<p>((?:(?!</p>).)*)</p>(\s*<div class="fig")',r'<p class="antes">\1</p>\2',h,flags=re.S)
    for t in NOVA: 
        h,c=re.subn(rf'<h2>({t})',r'<h2 class="nova">\1',h); assert c==1,t
    viola=f'<svg viewBox="330 30 620 1600">{ns["draw1"]}{ns["draw"]}</svg>'
    capa=f'<div class="capa"><div class="faixa"></div>{viola}<h1>Manual de Viola Caipira</h1><div class="af">Cebolão em {nome}</div><div class="t">Para iniciantes: suas primeiras músicas em 30 dias, com 3 acordes e 15 minutos por dia.</div><div class="au">Fabio Vieira<small>@fabio.vieirap · dezembro de 2026</small></div></div>'
    open(k+'.html','w').write(f'<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><title>Manual de Viola Caipira para Iniciantes: Cebolão em {nome}</title><style>{CSS.replace("NOME","Cebolão em "+nome)}</style></head><body>{capa}{h}</body></html>')
NOVA=['Conhecendo a viola','Postura e as','Os três primeiros','Primeiras batidas','Plano de estudo','Extra','Perguntas']
make('re','Ré'); make('mi','Mi')
