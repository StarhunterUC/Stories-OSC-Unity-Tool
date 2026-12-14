#!/usr/bin/env python3
"""Exercise local site build, history retention and rejected mutations."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
from urllib.parse import quote
from build_vpm_preview import PACKAGE, VERSION, ZIP
from build_vpm_site import INDEX, checked_archive

preview, site = map(Path, sys.argv[1:3])
index = json.loads((site / "index.json").read_text())
versions = index["packages"][PACKAGE]["versions"]
entry = versions[VERSION]
data = (site / "packages" / ZIP).read_bytes()
checked_archive(VERSION, entry, data)
assert data == (preview / ZIP).read_bytes()
page = (site / "index.html").read_text()
assert "vcc://vpm/addRepo?url=" + quote(INDEX, safe="") in page
assert INDEX in page and "Experimental" in page
assert (site / ".nojekyll").exists()
for version, manifest in versions.items():
    checked_archive(version, manifest, (site / "packages" / (PACKAGE + "-" + version + ".zip")).read_bytes())
try:
    checked_archive(VERSION, entry, data + b"tampered")
except ValueError:
    pass
else:
    raise AssertionError("Corrupted archive was accepted")
with tempfile.TemporaryDirectory() as temp:
    out = Path(temp) / "retained"
    subprocess.run([sys.executable, str(Path(__file__).with_name("build_vpm_site.py")),
                    "--preview", str(preview), "--output", str(out), "--previous-site", str(site)], check=True)
    assert json.loads((out / "index.json").read_text()) == index
    assert (out / "packages" / ZIP).read_bytes() == data
print("VPM listing, ZIP integrity, one-click URL, and version retention checks passed.")
