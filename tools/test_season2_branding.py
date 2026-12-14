#!/usr/bin/env python3
import base64,hashlib,json,re,struct
from pathlib import Path
root=Path(__file__).resolve().parents[1]
s=(root/"StoriesOfYggdrasilOSCContactSystem.cs").read_text()
m=json.loads((root/"SEASON2_BRANDING.json").read_text())
for name,kind in [("Season2IconPng","icon"),("Season2TitleArtPng","img")]:
    asset=next(x for x in m["assets"] if x["kind"]==kind)
    body=s.split("private const string "+name+" =",1)[1].split(";",1)[0]
    data=base64.b64decode("".join(re.findall(r'"([A-Za-z0-9+/=]+)"',body)),validate=True)
    assert data[:8]==b"\x89PNG\r\n\x1a\n"
    assert list(struct.unpack(">II",data[16:24]))==asset["size"]
    assert hashlib.sha256(data).hexdigest()==asset["png_sha256"]
for marker in ("new Color32(182, 51, 49, 255)","new Color32(226, 182, 106, 255)","HideFlags.HideAndDontSave","EnsureSeason2Branding();","ReleaseSeason2Branding();","Open Write Defaults audit / conversion","colorVisionMode == ColorVisionMode.Standard"):
    assert marker in s,marker
assert 'private const string BuildNumber = "TB19.3";' in s
assert "private const int OscProtocolVersion = 21;" in s
print("Season II artwork hashes, palette and source checks passed.")
