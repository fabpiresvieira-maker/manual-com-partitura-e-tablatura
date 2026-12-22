exec(open('mk.py').read().split("def make(")[0])
im=lambda p:'data:image/png;base64,'+b64(p)
for nome,H,ft,ty,fs,by in(('stories',1920,90,235,98,1345),('feed',1350,-215,48,84,955)):
    open(f'ev-{nome}.html','w').write(f'''<!DOCTYPE html><meta charset="utf-8"><style>{F}
*{{box-sizing:border-box;margin:0}}body{{width:1080px;height:{H}px;background:#14161a;position:relative;overflow:hidden;font-family:SS;color:#fff}}
.f{{position:absolute;left:0;top:{ft}px;width:1080px}}
.g{{position:absolute;inset:0;background:linear-gradient(180deg,#14161a 0,rgba(20,22,26,.93) {ty+90}px,rgba(20,22,26,.55) {ty+290}px,rgba(20,22,26,0) {ty+420}px,rgba(20,22,26,0) {by-150}px,rgba(20,22,26,.9) {by+110}px,#14161a 100%)}}
.t{{position:absolute;left:72px;right:60px;top:{ty}px}}.t span{{font-weight:600;font-size:44px;color:#ffd58a}}h1{{font:700 {fs}px/1.06 Lora;margin-top:6px}}
.h{{position:absolute;left:72px;top:{by}px;width:560px}}.q{{display:inline-block;background:#b3261e;font:700 64px/1 Lora;padding:18px 30px 22px;border-radius:14px}}
.o{{white-space:nowrap;font-size:38px;line-height:1.3;margin-top:20px}}.o b{{font-weight:600}}.m{{white-space:nowrap;font-size:34px;line-height:1.3;margin-top:22px;padding-top:20px;border-top:2px solid rgba(255,213,138,.5)}}.m b{{color:#ffd58a;font-weight:600}}
.c{{position:absolute;width:225px;border-radius:5px;box-shadow:0 12px 34px rgba(0,0,0,.65)}}
</style><img class="f" src="{im('foto.png')}"><div class="g"></div>
<div class="t"><span>Fabio Vieira</span><h1>Sentir a vida<br>até a Raiz</h1></div>
<div class="h"><div class="q">Hoje, 21h</div><div class="o"><b>Ao vivo</b> no Instagram e no YouTube<br>@fabio.vieirap</div>
<div class="m">Para quem quiser, a gente compartilha<br>o <b>Manual de Viola Caipira</b>.</div></div>
<img class="c" style="left:800px;top:{by+35}px;transform:rotate(7deg)" src="{im('capa-Mi.png')}"><img class="c" style="left:690px;top:{by+10}px;transform:rotate(-6deg)" src="{im('capa-Re.png')}">''')
