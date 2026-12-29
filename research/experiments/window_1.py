"""Run from project root after verifying the Dallas–Miami archive."""
import matplotlib.pyplot as plt
import numpy as np
from window_data import ball, distance, ids, mid, moments, ms, names, nearest, speed, t

starts = np.r_[0, np.flatnonzero(np.diff(nearest)) + 1]
print(len(t), np.diff(ms).min(), np.diff(ms).max(), speed.max(), mid[speed.argmax()])
for k in starts:
    print(t[k], names[ids[nearest[k]]], ball[k], moments[k][2:4])

# Each color follows one player, even when the nearest player changes.
colors = ['#965587','#a11e34','#ba7114','#2559a1','#869c43',
          '#008579','#926447','#6652bb','#de5936','#347993']
fig, (height, velocity, gaps, strip) = plt.subplots(
    4, 1, sharex=True, figsize=(12, 9), height_ratios=[2, 2, 3, .45])
fig.subplots_adjust(left=.08, right=.81, top=.86, bottom=.1, hspace=.45)
fig.text(.08,.94,'Dallas at Miami   /   Where is the ball?',size=22,weight='bold')
fig.text(.08,.90,'1 Jan 2016     •     Window 1     •     Q1 11:46.62 – 11:40.64     •     150 observations')
for ax, title in zip((height, velocity, gaps, strip),
                     ('Ball height (ft)', 'Horizontal ball speed (ft/s) · raw interval estimates',
                      'Horizontal distance to ball (ft)', 'Nearest player in the floor plane')):
    ax.set_title(title,loc='left',size=11,weight='bold')
    ax.spines[:].set_visible(False)
    ax.set_axisbelow(True)
    ax.grid(color='#e3e8ed')
    ax.tick_params(length=0,pad=6)
    ax.set_ylim(bottom=0)
height.axhline(10,ls='--',color='#8997a5')
height.text(6.04,10,'Rim height',va='center')
height.plot(t,ball[:,2],color='#183856',lw=2)
velocity.plot(mid,speed,color='#183856',lw=1.6)
for ax in (height,velocity):
    ax.set_ylim(0, max(line.get_ydata().max() for line in ax.lines[-1:])*1.12)
for i, pid in enumerate(ids):
    gaps.plot(t,distance[:,i],color=colors[i],label=names[pid],lw=1.7)
gaps.set_ylim(0,distance.max()*1.05)
gaps.legend(frameon=False,loc='center left',bbox_to_anchor=(1, .5))
edges = np.r_[0,mid,t[-1]]
for k,end in zip(starts, np.r_[starts[1:],len(t)]):
    strip.axvspan(edges[k],edges[end],color=colors[nearest[k]],lw=0)
    if edges[end]-edges[k] > .5:
        strip.text((edges[k]+edges[end])/2,.5,names[ids[nearest[k]]],ha='center',va='center',color='white',weight='bold')
strip.set_yticks([])
strip.set_xlim(0,t[-1])
strip.set_xlabel('Elapsed tracking time (seconds)')
fig.savefig('research/window_1.png',dpi=150)
