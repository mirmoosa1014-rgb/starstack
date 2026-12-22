import math,random
from statistics import mean,median
SIZE=32
FAMILIES=('clean','impacts','noisy','moving')
METHODS=('mean','median','clipped')
def scene(seed,family='impacts'):
    if type(seed)!=int or not 0<=seed<=100000:raise ValueError('seed must be an integer from 0 to 100000')
    if family not in FAMILIES:raise ValueError('unknown family')
    rng=random.Random(seed);stars=[(rng.uniform(5,27),rng.uniform(5,27),rng.uniform(35,100)) for _ in range(6)]
    frames=[];clean=[];masks=[]
    for t in range(9):
        truth=[];image=[];mask=[]
        for y in range(SIZE):
            for x in range(SIZE):
                signal=10+sum(a*math.exp(-((x-sx)**2+(y-sy)**2)/(2*1.1**2)) for sx,sy,a in stars)
                if family=='moving':signal+=120*math.exp(-((x-(5+2.5*t))**2+(y-16)**2)/(2*.7**2))
                noise=math.sqrt(signal+(64 if family=='noisy' else 9))
                observed=signal+rng.gauss(0,noise)
                hit=rng.random()<(0 if family=='clean' else .012)
                if hit:observed+=rng.uniform(100,500)
                truth.append(signal);image.append(observed);mask.append(hit)
        clean.append(truth);frames.append(image);masks.append(mask)
    target=[mean(v) for v in zip(*clean)]
    return dict(seed=seed,family=family,size=SIZE,frames=frames,target=target,impact_masks=masks,synthetic=True)

def combine(frames,method='clipped',threshold=3.):
    if method not in METHODS:raise ValueError('unknown method')
    if isinstance(threshold,bool) or not isinstance(threshold,(int,float)) or not math.isfinite(threshold) or threshold<=0:raise ValueError('positive finite threshold required')
    if not frames or not frames[0] or any(len(row)!=len(frames[0]) for row in frames):raise ValueError('nonempty matching exposures required')
    if any(isinstance(v,bool) or not isinstance(v,(int,float)) or not math.isfinite(v) for row in frames for v in row):raise ValueError('finite pixel values required')
    output=[];rejected=[]
    for values in zip(*frames):
        if method=='mean':value=mean(values);count=0
        elif method=='median':value=median(values);count=0
        else:
            center=median(values);scale=max(1.,1.4826*median(abs(v-center) for v in values))
            kept=[v for v in values if abs(v-center)<=threshold*scale]
            value=mean(kept);count=len(values)-len(kept)
        output.append(value);rejected.append(count)
    return dict(image=output,rejected=rejected)

def measure(target,image):
    if len(target)!=len(image) or not target:raise ValueError('matching nonempty images required')
    if any(isinstance(v,bool) or not isinstance(v,(int,float)) or not math.isfinite(v) for pixels in (target,image) for v in pixels):raise ValueError("finite numeric pixels required")
    errors=[v-t for v,t in zip(image,target)]
    # Integrated above-background flux; does not clip negative noisy values.
    flux=sum(t-10 for t in target)
    if flux==0:raise ValueError("nonzero reference flux required for percentage error")
    return dict(rmse=math.sqrt(mean(e*e for e in errors)),bias=mean(errors),flux_error_percent=100*sum(errors)/flux)
