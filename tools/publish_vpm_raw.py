#!/usr/bin/env python3
"""Verify and assemble an immutable public preview listing in a dedicated worktree."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import shutil
import zipfile
from build_vpm_preview import PACKAGE, SCRIPT

BASE = "https://raw.githubusercontent.com/StarhunterUC/Stories-OSC-Unity-Tool/vcc-packages/"
INDEX = BASE + "index.json"
VERSION = json.loads((Path(__file__).resolve().parents[1] / "unified-release.json").read_text())["package_version"]
REPO_ID = PACKAGE + ".repo"
VERSION_RE = re.compile(r"0\.5\.12-qol\.[1-9][0-9]*\Z")

def check(version, entry, archive):
    if not VERSION_RE.fullmatch(version):
        raise ValueError("Only explicitly versioned experimental QoL packages are allowed")
    name = PACKAGE + "-" + version + ".zip"
    if entry["name"] != PACKAGE or entry["version"] != version or entry["url"] != BASE + "packages/" + name:
        raise ValueError("Invalid archive identity or origin")
    if hashlib.sha256(archive.read_bytes()).hexdigest() != entry["zipSHA256"]:
        raise ValueError("Archive checksum mismatch")
    with zipfile.ZipFile(archive) as z:
        names = z.namelist()
        if len(set(names)) != len(names) or any(n.startswith("/") or ".." in Path(n).parts or "\\" in n for n in names):
            raise ValueError("Invalid ZIP paths")
        if z.testzip() is not None or sum(x.file_size for x in z.infolist()) > 20*1024*1024:
            raise ValueError("Invalid ZIP")
        manifest = json.loads(z.read("package.json"))
        if manifest != {k:v for k,v in entry.items() if k != "zipSHA256"}:
            raise ValueError("Manifest and listing differ")
        if [n for n in names if n.endswith(".cs")] != ["Editor/" + SCRIPT]:
            raise ValueError("Expected one editor source")
        if any(k in manifest for k in ("legacyFolders","legacyFiles","legacyPackages")):
            raise ValueError("Automatic legacy removal not permitted")
        asm = json.loads(z.read("Editor/StoriesOfYggdrasil.OSC.Editor.asmdef"))
        if asm["includePlatforms"] != ["Editor"]:
            raise ValueError("Editor-only assembly required")
    return name

def entries(listing):
    if listing["id"] != REPO_ID or listing["url"] != INDEX or set(listing["packages"]) != {PACKAGE}:
        raise ValueError("Unexpected repo identity")
    return listing["packages"][PACKAGE]["versions"]

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--preview", type=Path, required=True)
    p.add_argument("--destination", type=Path, required=True)
    a=p.parse_args()
    dest=a.destination.resolve()
    candidate=json.loads((a.preview/"index.candidate.json").read_text())
    current=entries(candidate)
    if set(current) != {VERSION}:
        raise ValueError("Wrong publication version")
    source=a.preview/(PACKAGE+"-"+VERSION+".zip")
    name=check(VERSION,current[VERSION],source)
    target=dest/"index.json"
    packages=dest/"packages"
    old={}
    if target.exists():
        old=entries(json.loads(target.read_text()))
        for version, entry in old.items():
            if not VERSION_RE.fullmatch(version): raise ValueError("Invalid retained version")
            check(version,entry,packages/(PACKAGE+"-"+version+".zip"))
    elif packages.exists():
        raise ValueError("Archive directory exists without listing")
    if VERSION in old and old[VERSION]!=current[VERSION]:
        raise ValueError("Version already published with different bytes")
    packages.mkdir(exist_ok=True)
    shutil.copyfile(source, packages/name)
    (packages/(name+".sha256")).write_text(current[VERSION]["zipSHA256"]+"  "+name+"\n")
    candidate["packages"][PACKAGE]["versions"]={**old,**current}
    target.write_text(json.dumps(candidate,indent=2)+"\n")
    (dest/"README.md").write_text("# Stories of Yggdrasil VCC experimental packages\n\nAdd this repository URL in VCC Settings > Packages:\n\n"+INDEX+"\n\nEnable prereleases. Use a duplicate project. Remove the legacy editor script and its meta before installing; preserve generated avatar assets. Unity runtime validation is pending.\n")
    print("Prepared verified public listing", INDEX, VERSION)
if __name__ == "__main__":
    main()
