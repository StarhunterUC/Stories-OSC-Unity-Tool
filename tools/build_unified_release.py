#!/usr/bin/env python3
"""One canonical source, two distribution formats, no publication side effects."""
from pathlib import Path
import argparse, gzip, hashlib, json, re, shutil, subprocess, sys, tarfile, zipfile
from build_release import build_unitypackage, write_checksum
from publish_vpm_raw import BASE, INDEX, PACKAGE, check
ROOT = Path(__file__).resolve().parents[1]
SCRIPT = "StoriesOfYggdrasilOSCContactSystem.cs"
ASSET = "Assets/Stories Of Yggdrasil/Editor/" + SCRIPT
def digest(data): return hashlib.sha256(data).hexdigest()
def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    spec=json.loads((ROOT/"unified-release.json").read_text())
    version, tag = spec["package_version"], spec["release_tag"]
    match=re.fullmatch(r"0\.5\.12-qol\.([1-9][0-9]*)",version)
    assert match and tag=="v0.5.12-TB19.3-QoL."+match[1]
    assert spec["channel"]=="experimental" and spec["avatar_build"]=="TB19.3" and spec["osc_protocol"]==21
    source=(ROOT/SCRIPT).read_bytes()
    assert source==(ROOT/ASSET).read_bytes()
    for marker in (f'private const string DistributionVersion = "{version}";',f'private const string DistributionReleaseTag = "{tag}";','private const string BuildNumber = "TB19.3";','private const int OscProtocolVersion = 21;'):
        assert marker.encode() in source, marker
    out=a.output.resolve()
    if out.exists(): raise SystemExit("Choose new output directory")
    manual=out/"manual"
    manual.mkdir(parents=True)
    vpm=out/"vpm"
    zip_name=PACKAGE+"-"+version+".zip"
    subprocess.run([sys.executable,str(ROOT/"tools/build_vpm_preview.py"),"--output",str(vpm),"--author-email","19701472+StarhunterUC@users.noreply.github.com","--package-version",version,"--download-url",BASE+"packages/"+zip_name,"--listing-url",INDEX],check=True)
    listing=json.loads((vpm/"index.candidate.json").read_text())
    entry=listing["packages"][PACKAGE]["versions"][version]
    check(version,entry,vpm/zip_name)
    (manual/SCRIPT).write_bytes(source)
    package=manual/("Stories-OSC-Unity-Tool-"+tag+".unitypackage")
    build_unitypackage(ROOT/SCRIPT,package,ASSET)
    package.write_bytes(gzip.compress(gzip.decompress(package.read_bytes()),mtime=0))
    with tarfile.open(package,"r:gz") as t:
        payloads=[t.extractfile(x).read() for x in t.getmembers() if x.name.endswith("/asset")]
        assert payloads==[source]
    metadata={**spec,"source_sha256":digest(source),"vpm_zip_sha256":entry["zipSHA256"]}
    (manual/"release-metadata.json").write_text(json.dumps(metadata,indent=2)+"\n")
    notes=(ROOT/"UNIFIED_RELEASE_NOTES.md").read_bytes()
    (manual/("RELEASE_NOTES_"+tag+".md")).write_bytes(notes)
    archive=manual/("Stories-OSC-Unity-Tool-"+tag+".zip")
    with zipfile.ZipFile(archive,"w",zipfile.ZIP_DEFLATED) as z:
        for name,data in [(ASSET,source),("release-metadata.json",(manual/"release-metadata.json").read_bytes()),("README.md",notes),("OSC_PROTOCOL_v21.md",(ROOT/"OSC_PROTOCOL_v21.md").read_bytes())]:
            info=zipfile.ZipInfo(name,(2020,1,1,0,0,0));info.external_attr=0o100644<<16
            z.writestr(info,data,compress_type=zipfile.ZIP_DEFLATED,compresslevel=9)
    with zipfile.ZipFile(archive) as z: assert z.read(ASSET)==source
    with zipfile.ZipFile(vpm/zip_name) as z:
        assert z.read("Editor/"+SCRIPT)==source
        asm=json.loads(z.read("Editor/StoriesOfYggdrasil.OSC.Editor.asmdef"))
        assert asm["name"] == "StoriesOfYggdrasil.OSC.Editor"
        assert asm["includePlatforms"] == ["Editor"]
        assert asm["versionDefines"] == [{"name":"com.vrchat.avatars","expression":"3.10.3","define":"SOY_DIST_"+re.sub(r"[^A-Za-z0-9]","_",version).upper()}]
        assert not asm.get("defineConstraints")
    for p in (manual/SCRIPT,package,archive): write_checksum(p)
    (manual/"SHA256SUMS.txt").write_text("".join(f"{digest(p.read_bytes())}  {p.name}\n" for p in sorted(manual.iterdir())))
    print("Verified exact same source across standalone, UnityPackage, manual ZIP and VPM ZIP:",digest(source))
if __name__=="__main__": main()
