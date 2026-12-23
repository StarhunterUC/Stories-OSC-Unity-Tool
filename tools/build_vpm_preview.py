#!/usr/bin/env python3
"""Build a local VPM preview and an unpublished candidate listing from the canonical script."""
from pathlib import Path
import argparse
import hashlib
import json
import shutil
import tempfile
import zipfile
from urllib.parse import urlparse

PACKAGE = "com.storiesofyggdrasil.osc"
VERSION = "0.5.12-qol.12"
SCRIPT = "StoriesOfYggdrasilOSCContactSystem.cs"
ASSET = Path("Assets/Stories Of Yggdrasil/Editor") / SCRIPT
REPO = "https://github.com/StarhunterUC/Stories-OSC-Unity-Tool"
ZIP = f"{PACKAGE}-{VERSION}.zip"

def dump(p, value):
    p.write_text(json.dumps(value, indent=2) + "\n", encoding="utf-8")

def https(value):
    p = urlparse(value)
    if p.scheme != "https" or not p.netloc:
        raise ValueError("An HTTPS URL is required")
    return value

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--author-email", required=True)
    parser.add_argument("--package-version", default=VERSION)
    parser.add_argument("--download-url", default=f"https://starhunteruc.github.io/Stories-OSC-Unity-Tool/packages/{ZIP}")
    parser.add_argument("--listing-url", help="Only supply when preparing a candidate remote listing; no hosting is performed.")
    args = parser.parse_args()
    package_version = args.package_version
    import re
    if not re.fullmatch(r"0\.5\.12-qol\.[1-9][0-9]*", package_version):
        parser.error("Expected experimental QoL version")
    zip_name = f"{PACKAGE}-{package_version}.zip"
    if package_version != VERSION and (not args.listing_url or zip_name not in args.download_url):
        parser.error("Alternate package version requires matching explicit download and listing URLs")
    root = Path(__file__).resolve().parents[1]
    src = (root / SCRIPT).read_bytes()
    if src != (root / ASSET).read_bytes():
        raise SystemExit("Source copies differ")
    if (f'private const string DistributionVersion = "{package_version}";'.encode() not in src or b"CanUseStandaloneUpdater" not in src):
        raise SystemExit("Wrong source baseline")
    if "@" not in args.author_email:
        raise SystemExit("Supply the approved public package contact email")
    manifest = {
        "name": PACKAGE, "displayName": "Stories of Yggdrasil OSC Tool",
        "version": package_version, "unity": "2022.3",
        "description": "Avatar OSC authoring and repair tools. Experimental QoL preview.",
        "author": {"name": "Stories of Yggdrasil", "email": args.author_email, "url": REPO},
        "vpmDependencies": {"com.vrchat.avatars": ">=3.10.3 <4.0.0"},
        "url": https(args.download_url), "changelogUrl": REPO + "/releases"
    }
    # Do not declare legacyFolders or legacyFiles: user-created avatar assets
    # live beside the old script. Migration is explicit and backed up.
    asmdef = {
        "name": "StoriesOfYggdrasil.OSC.Editor",
        "rootNamespace": "StoriesOfYggdrasil.OSC",
        "references": ["VRC.SDK3A", "VRC.SDKBase"],
        "includePlatforms": ["Editor"], "autoReferenced": True,
        # The per-release compiler symbol changes the assembly compilation inputs.
        # No define constraint: this symbol never disables the editor assembly.
        "versionDefines": [{"name": "com.vrchat.avatars", "expression": "3.10.3",
                            "define": "SOY_DIST_" + re.sub(r"[^A-Za-z0-9]", "_", package_version).upper()}]
    }
    out = args.output.resolve()
    out.mkdir(parents=True, exist_ok=True)
    package = out / PACKAGE
    if package.exists() or (out / zip_name).exists() or (out / "index.candidate.json").exists():
        raise SystemExit("Output already contains a preview; choose an empty output directory")
    with tempfile.TemporaryDirectory() as temp:
        stage = Path(temp) / PACKAGE
        editor = stage / "Editor"
        editor.mkdir(parents=True)
        dump(stage / "package.json", manifest)
        dump(editor / "StoriesOfYggdrasil.OSC.Editor.asmdef", asmdef)
        (editor / SCRIPT).write_bytes(src)
        # Stable deterministic GUIDs for package-owned files. The script GUID
        # deliberately differs from legacy imports, which must be removed first.
        for rel, folder in [("Editor", True), ("Editor/" + SCRIPT, False), ("Editor/StoriesOfYggdrasil.OSC.Editor.asmdef", False)]:
            p = stage / rel
            guid = hashlib.sha256((PACKAGE + "/" + rel).encode()).hexdigest()[:32]
            if folder:
                body = "folderAsset: yes\nDefaultImporter:\n  externalObjects: {}\n"
            elif rel.endswith(".cs"):
                body = "MonoImporter:\n  externalObjects: {}\n  serializedVersion: 2\n  defaultReferences: []\n  executionOrder: 0\n  icon: {instanceID: 0}\n"
            else:
                body = "AssemblyDefinitionImporter:\n  externalObjects: {}\n"
            p.with_name(p.name + ".meta").write_text("fileFormatVersion: 2\nguid: " + guid + "\n" + body, encoding="utf-8")
        shutil.copy2(root / "NPC_MODE_DEV_TEST.md", stage / "README.md")
        with zipfile.ZipFile(out / zip_name, "w", zipfile.ZIP_DEFLATED) as z:
            for p in sorted(stage.rglob("*")):
                if p.is_file():
                    entry = zipfile.ZipInfo(p.relative_to(stage).as_posix(), (2020, 1, 1, 0, 0, 0))
                    entry.create_system = 3
                    entry.external_attr = 0o100644 << 16
                    z.writestr(entry, p.read_bytes(), compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)
        shutil.copytree(stage, package)
    digest = hashlib.sha256((out / zip_name).read_bytes()).hexdigest()
    (out / (zip_name + ".sha256")).write_text(f"{digest}  {zip_name}\n", encoding="ascii")
    if args.listing_url:
        listing = {"name": "Stories of Yggdrasil Packages", "id": PACKAGE + ".repo",
                   "url": https(args.listing_url), "author": "Stories of Yggdrasil",
                   "packages": {PACKAGE: {"versions": {package_version: dict(manifest, zipSHA256=digest)}}}}
        dump(out / "index.candidate.json", listing)
    with zipfile.ZipFile(out / zip_name) as z:
        assert z.read("Editor/" + SCRIPT) == src
        assert z.testzip() is None
        assert json.loads(z.read("package.json")) == manifest
        assert len([n for n in z.namelist() if n.endswith(".cs")]) == 1
        assert all(not n.startswith("Assets/") for n in z.namelist())
    print("Built local VCC user package:", package)
    print("Archive SHA256:", digest)
    print("No release or repository listing has been published.")

if __name__ == "__main__":
    main()
