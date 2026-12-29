"""Single-game feasibility experiment. Run with Python 3.11+, NumPy and Matplotlib."""
import json, sys
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle, Arc

def sample(path):
    game=json.loads(Path(path).read_bytes())
    assert game['gameid']=='0021500491'
    windows={e['eventId']:e['moments'] for e in game['events']}
    print('events, empty',len(game['events']),sum(not e['moments'] for e in game['events']))
    assert windows['206']==windows['207']
    frames={}
    for key in ('205','207'):
        for f in windows[key]:
            if f[0]==2 and 71.35<=f[2]<=82.5:
                assert frames.setdefault(f[1],f)==f
    m=[frames[t] for t in sorted(frames)]
    t=np.array(sorted(frames))/1000
    t-=t[0]
    c=np.array([f[2] for f in m])
    print('frames, delta range',len(t),np.diff(t).min(),np.diff(t).max())
    assert np.diff(t).max()<.05
    ids={p[1] for p in m[0][5]}
    assert len(ids)==11 and all(len(f[5])==11 and {p[1] for p in f[5]}==ids for f in m)
    xyz={i:np.array([next(p[2:] for p in f[5] if p[1]==i) for f in m]) for i in ids}
    return t,c,xyz,[p[1] for p in m[0][5] if p[0]==1610612742]

def analyze(t,c,x,defense):
    idx=lambda a: int(np.argmin(abs(c-a)))
    b=x[-1]
    i,j=idx(74.17),idx(73.58)
    speeds=[np.linalg.norm(b[v,:2]-b[u,:2])/(t[v]-t[u]) for u in range(i-1,i+2) for v in range(j-1,j+2)]
    print('pass ft/s nominal, range',speeds[4],min(speeds),max(speeds))
    for k in (i,j,idx(72.79)):
        print(c[k], 'nearest to Wade, Bosh',*[min(np.linalg.norm(x[d][k,:2]-x[p][k,:2]) for d in defense) for p in (2548,2547)])
    mask=(c<=72.59)&(c>=71.60)
    coef=np.polyfit(t[mask]-t[mask][0],b[mask,2],2)
    print('vertical acceleration, residual RMS',2*coef[0],np.mean((np.polyval(coef,t[mask]-t[mask][0])-b[mask,2])**2)**.5)
    for h in (1,3,5):
        v=np.diff(x[2548][::h,:2],axis=0)/np.diff(t[::h])[:,None]
        print('stride, Wade p95 acceleration magnitude',h,np.percentile(np.linalg.norm(np.diff(v,axis=0),axis=1)/(.04*h),95))
    fig,(ax,z)=plt.subplots(2,1,figsize=(11,8),gridspec_kw={'height_ratios':[3,1]},layout='constrained')
    ax.set_aspect('equal')
    ax.set(xlim=(-1,95),ylim=(-1,51))
    ax.add_patch(Rectangle((0,0),94,50,fill=False))
    ax.axvline(47,color='silver')
    ax.add_patch(Circle((47,25),6,fill=False,color='silver'))
    for s in [1,-1]:
        a=0 if s==1 else 94
        ax.add_patch(Rectangle((a,17),19*s,16,fill=False,color='silver'))
        ax.add_patch(Circle((a+s*5.25,25),.75,fill=False))
        for y in (3,47): ax.plot([a,a+s*14.2],[y,y],color='silver')
        ax.add_patch(Arc((a+s*5.25,25),47.5,47.5,theta1=-67.9 if s==1 else 112.1,theta2=67.9 if s==1 else 247.9,color='silver'))
    for p in sorted(x):
        if p==-1: continue
        color='#245988' if p in defense else '#ad284b'
        ax.scatter(*x[p][i,:2],s=110,color=color)
        if p in [2547,2548]: ax.text(*x[p][i,:2]+[-6,-2.4],{2547:'Bosh',2548:'Wade'}[p],color=color)
    for start,end,color,label in [(idx(80.67),i,'#768899','Advance'),(i,j,'#d87900','Pass window'),(j,len(t)-1,'#008276','Catch through basket')]:
        r=slice(start,end+1)
        ax.plot(*b[r,:2].T,color=color,lw=2.5,label=label)
        z.plot(t[r]-t[i],b[r,2],color=color,lw=2.5)
    ax.legend(loc='upper left',ncol=3)
    ax.set_title('Dallas at Miami   /   Jan 1, 2016     •     Players frozen at Q2 1:14.17     •     Miami red, Dallas blue',loc='left')
    z.axhline(10,color='silver',ls='--')
    z.set(xlabel='Seconds relative to estimated pass start',ylabel='Ball height (ft)')
    z.grid(alpha=.15)
    fig.savefig('Wade-Bosh.png',dpi=145)

if __name__=='__main__':
    analyze(*sample(sys.argv[1]))
