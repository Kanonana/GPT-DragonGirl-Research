import re, pathlib, subprocess
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
font=font_manager.FontProperties(fname='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc')
plt.rcParams['font.family']=font.get_name()
src=pathlib.Path('manuscript/DragonGirl_Science_v2.1.md').read_text()
out=pathlib.Path('build');out.mkdir(exist_ok=True)
i=0
def render(m):
 global i
 i+=1
 body=m.group(1).strip()
 path=out/f'figure-{i}.pdf'
 if body.startswith('flowchart'):
  direction='LR' if i==5 else 'TB'
  nodes={};edges=[]
  for line in body.splitlines()[1:]:
   a,b=line.strip().split('-->')
   label=''
   if b.strip().startswith('|'):
    _,label,b=b.strip().split('|',2)
   def node(s):
    x=re.match(r'\s*(\w+)(?:[\[\{](.*)[\]\}])?',s.strip())
    k,v=x.groups()
    if v:nodes[k]=v
    return k
   edges.append((node(a),node(b),label))
  import json
  q=lambda x:json.dumps(x,ensure_ascii=False)
  dot='digraph G { rankdir='+direction+'; graph [bgcolor="transparent"]; node [shape=box,style="rounded,filled",fillcolor="#edf3f8",fontname="Noto Sans CJK SC",fontsize=12]; edge [fontname="Noto Sans CJK SC",color="#40566b"];'
  dot+=''.join(k+' [label='+q(v)+'];' for k,v in nodes.items())
  dot+=''.join(a+' -> '+b+' [label='+q(l)+'];' for a,b,l in edges)+'}'
  subprocess.run(['dot','-Tpdf','-o',str(path)],input=dot.encode(),check=True)
 else:
  labels=re.search(r'x-axis \[(.*?)\]',body).group(1)
  import json
  labels=json.loads('['+labels+']')
  typ,values=re.search(r'(line|bar) \[(.*?)\]',body).groups()
  vals=json.loads('['+values+']')
  fig,ax=plt.subplots(figsize=(6.4,3.1))
  if typ=='line':ax.plot(labels,vals,marker='o',color='#254d70')
  else:
   bars=ax.bar(labels,vals,color=['#254d70','#6c9cae']*(len(vals)//2))
   ax.bar_label(bars,padding=3)
  ax.set_ylim(0,max(vals)*1.18)
  ax.set_ylabel(re.search(r'y-axis "(.*?)"',body).group(1),fontproperties=font)
  for t in ax.get_xticklabels():t.set_fontproperties(font)
  ax.spines[['top','right']].set_visible(False)
  ax.grid(axis='y',alpha=.2)
  fig.tight_layout();fig.savefig(path);plt.close(fig)
 return '![]('+str(path)+'){ width=85% }\n'
src=re.sub(r'~~~mermaid\n([\s\S]*?)~~~',render,src)
assert i==7
src=src.replace('\\[','$$').replace('\\]','$$')
title,rest=src.split('\n',1)
src='---\ntitle: "'+title[2:]+'"\nlang: zh-CN\n---\n'+rest
(out/'paper.md').write_text(src)
