#!/usr/bin/env python3
"""Assemble a static VPM repository; verify every archive and keep published versions immutable."""
from pathlib import Path
import argparse
import hashlib
import html
import json
import re
import urllib.error
import urllib.request
import zipfile
from io import BytesIO
from urllib.parse import quote, urlparse
from build_vpm_preview import PACKAGE, VERSION, ZIP

BASE = "https://starhunteruc.github.io/Stories-OSC-Unity-Tool/"
REPO_ID = PACKAGE + ".repo"
INDEX = BASE + "index.json"
REPO = "https://github.com/StarhunterUC/Stories-OSC-Unity-Tool"
MAX_ZIP = 20 * 1024 * 1024
SEMVER = re.compile(r"(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)(?:-[0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*)?\Z")

def digest(data):
    return hashlib.sha256(data).hexdigest()

def archive_url(version):
    if not SEMVER.fullmatch(version):
        raise ValueError("Invalid version: " + version)
    return BASE + "packages/" + PACKAGE + "-" + version + ".zip"

def write_json(path, value):
    path.write_text(json.dumps(value, indent=2) + "\n", encoding="utf-8")

def checked_archive(version, manifest, data):
    if manifest["name"] != PACKAGE or manifest["version"] != version or manifest["url"] != archive_url(version):
        raise ValueError("Package identity or archive URL mismatch: " + version)
    if manifest["zipSHA256"] != digest(data):
        raise ValueError("Archive checksum mismatch: " + version)
    with zipfile.ZipFile(BytesIO(data)) as z:
        names = z.namelist()
        if len(names) != len(set(names)) or any(n.startswith("/") or ".." in Path(n).parts or "\\" in n for n in names):
            raise ValueError("Unsafe archive paths")
        if sum(i.file_size for i in z.infolist()) > MAX_ZIP:
            raise ValueError("Expanded package too large")
        if z.testzip() is not None:
            raise ValueError("Archive CRC failed")
        embedded = json.loads(z.read("package.json"))
        if embedded != {k: v for k, v in manifest.items() if k != "zipSHA256"}:
            raise ValueError("Listing and embedded manifest differ")
        if len([n for n in names if n.endswith(".cs")]) != 1 or any(n.startswith("Assets/") for n in names):
            raise ValueError("Unexpected package contents")
        if any(k in embedded for k in ("legacyFolders", "legacyFiles", "legacyPackages")):
            raise ValueError("Automatic legacy deletion is not permitted")
    return data

def get_remote(url, limit):
    if not url.startswith(BASE):
        raise ValueError("Unexpected repository origin")
    request = urllib.request.Request(url, headers={"User-Agent": "SoY-VPM-publisher", "Cache-Control": "no-cache"})
    with urllib.request.urlopen(request, timeout=30) as response:
        if response.geturl() != url:
            raise ValueError("Unexpected redirect")
        data = response.read(limit + 1)
        if len(data) > limit:
            raise ValueError("Remote payload too large")
        return data

def validated_listing(listing):
    if listing["id"] != REPO_ID or listing["url"] != INDEX or set(listing["packages"]) != {PACKAGE}:
        raise ValueError("Unexpected existing repository identity")
    versions = listing["packages"][PACKAGE]["versions"]
    if not versions:
        raise ValueError("Empty existing listing")
    return versions

def write_package(out, version, manifest, data):
    checked_archive(version, manifest, data)
    name = PACKAGE + "-" + version + ".zip"
    (out / "packages" / name).write_bytes(data)
    (out / "packages" / (name + ".sha256")).write_text(digest(data) + "  " + name + "\n", encoding="ascii")

def load_previous(args):
    if args.previous_site:
        old = args.previous_site.resolve()
        listing = json.loads((old / "index.json").read_text(encoding="utf-8"))
        return validated_listing(listing), lambda version: (old / "packages" / (PACKAGE + "-" + version + ".zip")).read_bytes()
    if args.retain_published:
        try:
            listing = json.loads(get_remote(INDEX, 2 * 1024 * 1024))
        except urllib.error.HTTPError as error:
            if error.code == 404 and args.allow_bootstrap:
                return {}, None
            raise
        return validated_listing(listing), lambda version: get_remote(archive_url(version), MAX_ZIP)
    return {}, None

def render_page(out, versions):
    rows = []
    # Stable vs prerelease are explicit labels; never promote a preview automatically.
    for version, entry in sorted(versions.items(), key=lambda pair: pair[0], reverse=True):
        channel = "Experimental" if "-" in version else "Stable"
        url = html.escape(entry["url"], quote=True)
        rows.append(f'<tr><td>{html.escape(version)}</td><td>{channel}</td><td><a href="{url}">ZIP</a> · <a href="{url}.sha256">SHA-256</a></td></tr>')
    template = (Path(__file__).resolve().parents[1] / "vcc" / "index.template.html").read_text(encoding="utf-8")
    page = template.replace("@@INDEX@@", html.escape(INDEX, quote=True)).replace("@@VCC@@", "vcc://vpm/addRepo?url=" + quote(INDEX, safe="")).replace("@@ROWS@@", "\n".join(rows))
    if "@@" in page:
        raise ValueError("Unresolved page template token")
    (out / "index.html").write_text(page, encoding="utf-8")
    (out / ".nojekyll").touch()

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--preview", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    g = p.add_mutually_exclusive_group()
    g.add_argument("--previous-site", type=Path)
    g.add_argument("--retain-published", action="store_true")
    p.add_argument("--allow-bootstrap", action="store_true")
    args = p.parse_args()
    if args.allow_bootstrap and not args.retain_published:
        p.error("Bootstrap is only for first remote publication")
    out = args.output.resolve()
    if out.exists():
        raise SystemExit("Use a new output directory")
    candidate = json.loads((args.preview / "index.candidate.json").read_text(encoding="utf-8"))
    current = validated_listing(candidate)
    if set(current) != {VERSION} or "-" not in VERSION:
        raise SystemExit("This pipeline only publishes experimental versions")
    old_versions, load = load_previous(args)
    new_data = (args.preview / ZIP).read_bytes()
    checked_archive(VERSION, current[VERSION], new_data)
    if VERSION in old_versions and old_versions[VERSION] != current[VERSION]:
        raise SystemExit("Published version is immutable. Increment the package version.")
    out.mkdir(parents=True)
    (out / "packages").mkdir()
    for version, manifest in old_versions.items():
        write_package(out, version, manifest, load(version))
    write_package(out, VERSION, current[VERSION], new_data)
    versions = dict(old_versions)
    versions.update(current)
    candidate["packages"][PACKAGE]["versions"] = versions
    write_json(out / "index.json", candidate)
    render_page(out, versions)
    print("Verified", len(versions), "version(s); site ready at", out)
    print("Expected listing URL (only live after deployment):", INDEX)

if __name__ == "__main__":
    main()
