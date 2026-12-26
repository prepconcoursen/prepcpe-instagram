import glob,os,base64,io,datetime,json
from PIL import Image
RAW="https://raw.githubusercontent.com/prepconcoursen/prepcpe-instagram/claude/project-thread-uhvbxt/"
days=[datetime.date(2026,12,26)+datetime.timedelta(i) for i in range(0,35)]
def find(d):
    k=d.isoformat()
    for base in ("posts/auto","posts/brouillons-15-29-janvier"):
        g=glob.glob(f"{base}/{k}-*")
        if g: return g[0]
data={}
for d in days:
    f=find(d)
    if not f: continue
    cap=open(f+"/LEGENDE.md").read().strip().split("\n")[0]
    import re
    cap=re.sub(r"^[^\w«\"']+","",cap)
    cap=cap.strip()
    im=Image.open(f+"/01.jpg").resize((150,188)); b=io.BytesIO(); im.save(b,"JPEG",quality=70)
    st="publié" if d==datetime.date(2026,12,26) else ("à valider" if "brouillons" in f else "prêt")
    data[d]=dict(f=f,t=cap,img=base64.b64encode(b.getvalue()).decode(),st=st)
json.dump({k.isoformat():dict(f=v['f'],t=v['t'],st=v['st']) for k,v in data.items()},open("/tmp/retro.json","w"),ensure_ascii=False,indent=1)
mois=["janv.","févr."]
def lab(d): return f"{d.day} {'déc.' if d.month==12 else 'janv.'}"
col={"publié":"#2f6b4f","prêt":"#c98a1b","à valider":"#9b3d5a"}
rows=""
start=datetime.date(2026,12,21)
for w in range(6):
    cells=""
    for i in range(7):
        d=start+datetime.timedelta(7*w+i)
        v=data.get(d)
        if not v: cells+="<td class=e></td>"; continue
        url=RAW+v['f']+"/planche.jpg"
        cells+=f"<td><a href='{url}'><img src='data:image/jpeg;base64,{v['img']}'></a><div class=d>{lab(d)} <b style='color:{col[v['st']]}'>{v['st']}</b></div><div class=t>{v['t'][:62]}</div></td>"
    rows+=f"<tr>{cells}</tr>"
html=f"""<html><head><meta charset=utf-8><style>
body{{font-family:Helvetica,Arial,sans-serif;margin:18px;width:1500px;color:#2b2233}}
h1{{font-size:24px;margin:0 0 4px}} .s{{font-size:13px;margin-bottom:10px}}
table{{border-collapse:collapse;width:100%;table-layout:fixed}} th{{background:#4a2545;color:#fff;font-size:13px;padding:4px}}
td{{border:1px solid #ddd;vertical-align:top;padding:5px;text-align:center;height:250px}} td.e{{background:#f5f1ea}}
img{{width:130px;height:163px;border-radius:6px}} .d{{font-size:12px;margin-top:3px}} .t{{font-size:11px;line-height:1.25;margin-top:2px}}
</style></head><body><h1>Rétro-planning Instagram : 27 déc. 2026 au 29 janv. 2027</h1>
<div class=s>Une publication par jour à 13 h, écrit uniquement. <b style='color:#2f6b4f'>publié</b> · <b style='color:#c98a1b'>prêt (validé)</b> · <b style='color:#9b3d5a'>brouillon à valider (15 au 29 janv.)</b>. Cliquer sur une image ouvre les 8 visuels du post.</div>
<table><tr><th>Lundi</th><th>Mardi</th><th>Mercredi</th><th>Jeudi</th><th>Vendredi</th><th>Samedi</th><th>Dimanche</th></tr>{rows}</table></body></html>"""
open("/tmp/retro.html","w").write(html)
