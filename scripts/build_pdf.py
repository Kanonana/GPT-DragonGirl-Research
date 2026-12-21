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
  direction='LR' if i in (1,2,5) else 'TB'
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
 return '![]('+str(path)+'){ width=78% }\n'
src=re.sub(r'~~~mermaid\n([\s\S]*?)~~~',render,src)
assert i==7
src=src.replace('\\[','$$').replace('\\]','$$')
# Build a compact bilingual title block; bypass Pandoc's oversized default title layout.
lines=src.splitlines()
zh_title=lines[0].removeprefix('# ').strip()
en_title=lines[2].strip().strip('*').strip()
src='\n'.join(lines[5:]).lstrip()
title_tex=r'''\begin{center}
{\fontsize{20pt}{26pt}\selectfont\bfseries '''+zh_title+r'''\par}
\vspace{0.35em}
{\rmfamily\fontsize{12pt}{15pt}\selectfont\bfseries '''+en_title+r'''\par}
\vspace{0.45em}
{\rmfamily\fontsize{11pt}{13pt}\selectfont ChatGPT\par}
\end{center}
\vspace{0.6em}

'''
src=title_tex+src
# Center every table column, including the header row.
src=re.sub(r'(?m)^(\|[^\n]*\|)\n(\|(?:\s*:?-+:?\s*\|)+)',lambda m:m.group(1)+'\n'+re.sub(r':?-+:',':---:',m.group(2)),src)
# Number every display equation and remap existing textual references.
eq=0
mapping={}
def number_equation(m):
 global eq
 eq+=1
 body=m.group(1).strip()
 old=re.search(r'\\tag\{(\d+)\}',body)
 if old:mapping[int(old.group(1))]=eq
 body=re.sub(r'\\tag\{\d+\}','',body).strip()
 return '\n\\begin{equation}\n'+body+'\n\\end{equation}\n'
src=re.sub(r'[$][$]([\s\S]*?)[$][$]',number_equation,src)
src=re.sub(r'式[（(](\d+)[）)]',lambda m:'式('+str(mapping[int(m.group(1))])+')',src)
titles=['研究层次与核心变量','龙娘博士角色特征与控制方式','傲娇与温暖表达的组合','交替反馈稳态计算','耦合系数与最优表达强度','可爱性评价维度与锚点','摸头反馈饱和模型计算','多目标优化策略示例','反馈间隔与稳态响应','记忆调用阈值示例','顺序组件消融条件','E10 实验结果','X09 实验结果','X12 实验结果','X12 逐轮行为核验','配对实验联合结果','建议的扩展实验矩阵','返工损失与成本计算','失效模式及处置','返工参数敏感性','经济与验收判据']
idx=0
def table_caption(m):
 global idx
 title=titles[idx];idx+=1
 return '\nTable: '+title+'\n\n'+m.group(0)
src=re.sub(r'(?m)(?:^\|[^\n]*\n)+',table_caption,src)
assert idx==len(titles)
# Render figures as bounded, nonfloating blocks with centered captions.
src=re.sub(r'!\[\]\((build/figure-\d+\.pdf)\)\{ width=78% \}\s*\n\*\*(图\d+.*?)\*\*',lambda m:'\n\\begin{center}\n\\begin{minipage}{0.95\\linewidth}\n\\centering\n\\includegraphics[width=0.85\\linewidth,height=0.28\\textheight,keepaspectratio]{'+m.group(1)+'}\n\\par\\smallskip\\small '+m.group(2)+'\n\\end{minipage}\n\\end{center}\n',src)
(out/'paper.md').write_text(src)
print(f'Figures: {i}; tables: {idx}; equations: {eq}; reference mapping: {mapping}')
(out/'layout.tex').write_text(r'''\usepackage{fontspec}
\usepackage{xeCJK}
\setmainfont{TeX Gyre Termes}
\setCJKmainfont{Noto Serif CJK SC}
\usepackage{indentfirst}
\setlength{\parindent}{2em}
\setlength{\parskip}{0pt}
\emergencystretch=3em

\usepackage{graphicx}
\usepackage{amsmath}
\usepackage{caption}
\captionsetup{justification=centering,singlelinecheck=false,position=top,font=small}
\captionsetup[figure]{justification=centering}
\captionsetup[table]{justification=centering}
\renewcommand{\tablename}{表}
\setlength{\tabcolsep}{5pt}
\renewcommand{\arraystretch}{1.15}
\raggedbottom
\setlength{\parskip}{0pt}
\setlength{\abovedisplayskip}{7pt}
\setlength{\belowdisplayskip}{7pt}
''')

