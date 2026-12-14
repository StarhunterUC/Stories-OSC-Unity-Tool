#!/usr/bin/env python3
"""Capture the public Season II site branding without modifying the site."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin,urlsplit
from urllib.request import Request,urlopen
import argparse,base64,hashlib,io,json
from PIL import Image
URL="https://storiesofyggdrasil.com/"
class Parser(HTMLParser):
    def __init__(self): super().__init__(); self.items=[]
    def handle_starttag(self, tag, attrs):
        d=dict(attrs)
        if tag=="img" and d.get("src"):
            self.items.append((d["src"],d.get("alt",""),d.get("class",""),"img"))
        if tag=="link" and "icon" in d.get("rel","").lower() and d.get("href"):
            self.items.append((d["href"],"site icon",d.get("rel",""),"icon"))
def fetch(url,limit):
    with urlopen(Request(url,headers={"User-Agent":"Stories of Yggdrasil branding build"}),timeout=25) as f:
        data=f.read(limit+1)
        if len(data)>limit: raise ValueError("Source exceeds size limit")
        return data
def main():
    p=argparse.ArgumentParser(); p.add_argument("--output",type=Path,required=True); a=p.parse_args()
    a.output.mkdir(parents=True,exist_ok=True)
    parser=Parser(); parser.feed(fetch(URL,30*1024*1024).decode("utf-8"))
    records=[];seen=set()
    for src,alt,cls,kind in parser.items:
        label=" ".join((alt,cls,kind)).lower()
        if kind!="icon" and not any(x in label for x in ("logo","emblem","brand","yggdrasil","season")): continue
        if src.startswith("data:image/") and ";base64," in src:
            raw=base64.b64decode(src.split(",",1)[1],validate=True)
        else:
            u=urljoin(URL,src)
            if urlsplit(u).scheme!="https" or urlsplit(u).netloc not in ("storiesofyggdrasil.com","www.storiesofyggdrasil.com"): continue
            raw=fetch(u,8*1024*1024)
        if len(raw)>8*1024*1024: continue
        sha=hashlib.sha256(raw).hexdigest()
        if sha in seen: continue
        seen.add(sha)
        try:
            im=Image.open(io.BytesIO(raw)); im.load()
        except Exception: continue
        original=im.size
        im=im.convert("RGBA"); im.thumbnail((480,240),Image.Resampling.LANCZOS)
        buf=io.BytesIO(); im.save(buf,format="PNG",optimize=True)
        png=buf.getvalue(); name=f"brand-{len(records):02d}"
        (a.output/(name+".b64")).write_text(base64.b64encode(png).decode("ascii")+"\n")
        records.append({"name":name,"alt":alt,"class":cls,"kind":kind,"original_size":original,"size":im.size,"original_sha256":sha,"png_sha256":hashlib.sha256(png).hexdigest(),"png_bytes":len(png)})
    if not records: raise SystemExit("No identifiable raster branding found on homepage")
    (a.output/"manifest.json").write_text(json.dumps({"source":URL,"assets":records},indent=2)+"\n")
    print(json.dumps(records,indent=2))
if __name__=="__main__": main()
