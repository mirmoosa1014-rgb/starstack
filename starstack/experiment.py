import argparse,json,csv
from pathlib import Path
from statistics import mean
from .core import scene,combine,measure,FAMILIES,METHODS

def save(path,value):path.write_text(json.dumps(value,indent=2,allow_nan=False)+'\n')
def run(output,quick=False):
    output.mkdir(parents=True,exist_ok=True);validation=list(range(100,102 if quick else 108));test=list(range(300,302 if quick else 316));candidates=[]
    validation_scenes=[scene(seed,'impacts') for seed in validation]
    for threshold in (1.5,2.5,3.5,5.):
        score=mean(measure(s['target'],combine(s['frames'],threshold=threshold)['image'])['rmse'] for s in validation_scenes)
        candidates.append(dict(threshold=threshold,rmse=score))
    selected=min(candidates,key=lambda r:r['rmse']);rows=[];replays={}
    for family in FAMILIES:
        for seed in test:
            s=scene(seed,family);results={}
            for method in METHODS:
                result=combine(s['frames'],method,selected['threshold']);metrics=measure(s['target'],result['image']);results[method]=dict(**result,metrics=metrics)
                rows.append(dict(family=family,seed=seed,method=method,**metrics,rejected_fraction=sum(result['rejected'])/(9*32*32)))
            if seed==test[0]:replays[family]=dict(**s,results=results)
    summary={f:{m:{k:mean(r[k] for r in rows if r['family']==f and r['method']==m) for k in ('rmse','bias','flux_error_percent','rejected_fraction')} for m in METHODS} for f in FAMILIES}
    report=dict(synthetic=True,validation_seeds=validation,test_seeds=test,candidates=candidates,selected=selected,summary=summary,rows=rows)
    save(output/'benchmark.json',report);save(output/'replays.json',replays)
    with (output/'metrics.csv').open('w',newline='') as file:
        writer=csv.DictWriter(file,fieldnames=list(rows[0]),lineterminator='\n');writer.writeheader();writer.writerows(rows)
    print(json.dumps(dict(selected=selected,summary=summary),indent=2))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--quick',action='store_true');p.add_argument('--output',type=Path);a=p.parse_args();run(a.output or Path('results/quick' if a.quick else 'results'),a.quick)
