src=open('mk.py').read().split("def make(")[0]; exec(src)
v=f'<svg class="v" viewBox="330 30 620 1600">{ns["draw1"]}{ns["draw"]}</svg>'
open('st.html','w').write(f'''<!DOCTYPE html><meta charset="utf-8"><style>{F}
*{{box-sizing:border-box;margin:0}}body{{width:1080px;height:1920px;background:#f6ead2;position:relative;overflow:hidden;font-family:SS;color:#2b2118}}
.b{{position:absolute;left:0;top:0;bottom:0;width:34px;background:#b3261e}}.v{{position:absolute;height:1560px;left:560px;top:215px}}
.x{{position:absolute;left:92px}}.g{{top:270px;background:#b3261e;color:#fff;font-weight:600;font-size:50px;padding:12px 34px;border-radius:14px}}
h1{{top:290px;font:700 104px/1.06 Lora;width:560px}}.p{{top:710px;width:460px;font-size:45px;line-height:1.36}}.p b{{font-weight:600;color:#8a2a1e}}
.c{{top:1165px;width:510px;background:#2b2118;color:#fff;border-radius:26px;padding:32px 38px;font-size:43px;line-height:1.25}}.c b{{display:block;font:700 84px/1.15 Lora;color:#ffd58a}}
.n{{top:1475px;font:700 40px Lora;}}</style>
<div class="b"></div>{v}<h1 class="x">Manual de Viola Caipira</h1>
<div class="x p">Para quem está começando do <b>zero</b>.<br><br><b>3 acordes</b><br><b>3 músicas</b><br><b>15 minutos</b> por dia</div>
<div class="x c">Me manda a palavra<b>MANUAL</b>e eu te envio o PDF</div><div class="x n">Fabio Vieira</div>''')
