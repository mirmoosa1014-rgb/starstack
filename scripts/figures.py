import json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
root=Path(__file__).resolve().parents[1];b=json.loads((root/'results/benchmark.json').read_text());s=json.loads((root/'results/replays.json').read_text())['moving']
plt.rcParams.update({'figure.facecolor':'#F3F0E8','axes.facecolor':'#F7F4EC','font.family':'DejaVu Sans','font.size':10,'svg.hashsalt':'starstack','axes.spines.top':False,'axes.spines.right':False})
fig,axs=plt.subplots(2,2,figsize=(13,9),layout='constrained');colors={'mean':'#111111','median':'#1D4E89','clipped':'#E10600'};families=list(b['summary'])
for j,(m,c) in enumerate(colors.items()):axs[0,0].bar([i+(j-1)*.25 for i in range(4)],[b['summary'][f][m]['rmse'] for f in families],.25,color=c,label=m)
axs[0,0].set(xticks=range(4),xticklabels=families,ylabel='Mean per-scene RMSE (counts)',title='A / Outlier suppression versus clean-image noise');axs[0,0].legend()
for i,f in enumerate(families):
 rows=[r for r in b['rows'] if r['family']==f and r['method']=='clipped'];axs[0,1].scatter([i+(j%5-2)*.04 for j in range(len(rows))],[r['flux_error_percent'] for r in rows],color='#E10600',s=20)
axs[0,1].axhline(0,color='#111111',ls='--');axs[0,1].set(xticks=range(4),xticklabels=families,ylabel='Integrated above-background flux error (%)',title='B / Every clipped-mean test scene')
for m,c in colors.items():axs[1,0].plot(range(32),s['results'][m]['image'][16*32:17*32],color=c,label=m)
axs[1,0].plot(range(32),s['target'][16*32:17*32],color='#1F6B4A',ls='--',label='clean temporal mean');axs[1,0].set(xlabel='Pixel column, row 16',ylabel='Counts',title='C / Moving-source cross-section, seed 300');axs[1,0].legend(fontsize=8)
for f,marker in zip(families,['o','s','^','x']):
 rows=[r for r in b['rows'] if r['family']==f and r['method']=='clipped'];axs[1,1].scatter([100*r['rejected_fraction'] for r in rows],[r['rmse'] for r in rows],label=f,marker=marker)
axs[1,1].set(xlabel='Rejected observations (%)',ylabel='RMSE (counts)',title='D / Rejection is not proof of accuracy');axs[1,1].legend()
for ax in axs.flat:ax.grid(alpha=.18);ax.set_axisbelow(True)
fig.suptitle('STARSTACK / 64 held-out synthetic scenes · 9 exposures each\nNo telescope measurements · frozen validation-selected threshold',fontsize=17)
for ext in ['png','svg']:fig.savefig(root/f'docs/images/evaluation.{ext}',dpi=160,metadata={'Date':None} if ext=='svg' else None)
p=root/'docs/images/evaluation.svg';p.write_text('\n'.join(x.rstrip() for x in p.read_text().splitlines())+'\n')
