"""From project root, regenerate the private window 1 replay after archive verification."""
import json
from pathlib import Path
from window_data import distance, event, ids, moments, ms, nearest, positions, speed

assert event['eventId'] == '1' and len(ms) == 150
assert positions[:, :, 0].min() >= 47 and positions[:, :, 0].max() <= 94
players = []
for team in ('home', 'visitor'):
    for p in event[team]['players']:
        pid = p['playerid']
        if pid in ids:
            players.append(dict(i=ids.index(pid), team=team, name=p['lastname'],
                                number=p['jersey'], pid=pid))
assert sorted(p['i'] for p in players) == list(range(10))
frames = []
for k, m in enumerate(moments):
    frames.append(dict(time=int(ms[k]-ms[0]), clock=m[2], shot=m[3],
                       xyz=positions[k].tolist(), near=int(nearest[k]),
                       gap=distance[k].tolist(), speed=float(speed[k-1]) if k else None))
template = Path(__file__).with_name('replay.html').read_text()
payload = json.dumps([players, frames], allow_nan=False).replace('<', r'\u003c')
out = Path('data/window_1.html')
out.write_text(template.replace('/*DATA*/', payload))
print(out.resolve())
