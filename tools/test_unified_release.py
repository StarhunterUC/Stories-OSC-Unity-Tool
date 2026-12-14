#!/usr/bin/env python3
"""Release ordering model and source checks (not Unity runtime tests)."""
from pathlib import Path
import re,json
root=Path(__file__).resolve().parents[1]
spec=json.loads((root/"unified-release.json").read_text())
s=(root/"StoriesOfYggdrasilOSCContactSystem.cs").read_text()
def order(tag):
    m=re.fullmatch(r"[vV]?(\d+)\.(\d+)\.(\d+)(?:-TB(\d+)(?:\.(\d+))?(?:-QoL\.(\d+))?)?",tag,re.I)
    if not m: return None
    a,b,c,tb,rev,qol=m.groups()
    return int(a),int(b),int(c),int(tb is None),int(tb or 0),int(rev or 0),int(qol or 0)
tag=spec["release_tag"]
assert order("v0.5.11") < order("v0.5.12-TB19.3") < order(tag)
assert order("v0.5.12-TB19.3-QoL.9") < order(tag) < order("v0.5.12-TB19.3-QoL.11") < order("v0.5.12-TB19.4") < order("v0.5.12")
assert order("v0.5.12-qol.7") is None
assert order("not-a-release") is None
for m in ('TryReleaseOrder(', 'OrderByDescending(item => item.tag_name', 'IsCompatibleUpdaterRelease(', 'DistributionReleaseTag', 'previousChannel != updateChannel', 'CanUseStandaloneUpdater()', 'asset.name == sourceName + ".sha256"'):
    assert m in s,m
assert 'FirstOrDefault(item => item != null && !item.draft)' not in s
print("Unified release ordering model and source checks passed.")
