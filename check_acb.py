"""Count ball detection flags during running clocks in one SkillCorner game."""
import gzip
import json
import sys
from collections import Counter

counts = Counter()
with gzip.open(sys.argv[1], 'rt') as frames:
    for line in frames:
        frame = json.loads(line)
        if frame['gameClockStopped'] is False:
            counts[frame['ball'].get('isDetected')] += 1
with open(sys.argv[2]) as source:
    events = json.load(source)
print({key: len(events[key]) for key in ('possessions', 'passes', 'shots')})
print('Running clock ball flags', counts)
