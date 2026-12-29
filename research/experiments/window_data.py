"""Run from project root after verifying the Dallas–Miami archive."""
import json
import numpy as np


with open("data/raw/0021500491.json") as source:
    event = json.load(source)["events"][0]
moments = event["moments"]
names = {p["playerid"]: p["lastname"] for team in ("home", "visitor")
         for p in event[team]["players"]}
ids = sorted(row[1] for row in moments[0][5] if row[1] != -1)
frames = []
for m in moments:
    xyz = {row[1]: row[2:5] for row in m[5]}
    if len(m[5]) != 11 or len(xyz) != 11 or xyz.keys() != set(ids + [-1]):
        raise ValueError(f"Unexpected entities at {m[1]}")
    frames.append([xyz[i] for i in [-1] + ids])

ms = np.array([m[1] for m in moments])
t = (ms - ms[0]) / 1000
if np.any(np.diff(ms) <= 0):
    raise ValueError("Timestamps must increase")
positions = np.array(frames)
ball = positions[:, 0]
distance = np.linalg.norm(positions[:, 1:, :2] - ball[:, None, :2], axis=2)
nearest = distance.argmin(axis=1)
speed = np.linalg.norm(np.diff(ball[:, :2], axis=0), axis=1) / np.diff(t)
mid = (t[1:] + t[:-1]) / 2
