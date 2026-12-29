#!/usr/bin/env python3
"""Luna backup guard: memory size check, secret scan, checksum backup. Stdlib only, no network."""
import hashlib, json, re, sys, zipfile
from pathlib import Path
HOME=Path.home()
FILES=["MEMORY.md","AGENTS.md","SOUL.md","IDENTITY.md","USER.md"]
DIRS=["memory","workspace/custom-skills","workspace/custom-connectors"]
SECRET=re.compile(r"(sk-[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY-----)")
def collect():
    out=[]
    for f in FILES:
        p=HOME/f
        if p.exists(): out.append(p)
    for d in DIRS:
        base=HOME/d
        if base.exists():
            for p in base.rglob("*"):
                if p.is_file() and "__pycache__" not in p.parts and p.suffix not in {".pyc",".zip"}:
                    out.append(p)
    return sorted(set(out))
def check():
    mem=HOME/"MEMORY.md"; size=mem.stat().st_size if mem.exists() else 0
    print(f"MEMORY.md {size} bytes (redline 8192) {'OK' if size<=8192 else 'OVER: split to topic files'}")
    bad=[]
    for p in collect():
        try: t=p.read_text(errors="ignore")
        except: continue
        if SECRET.search(t): bad.append(str(p.relative_to(HOME)))
    print("secret-scan:", "clean" if not bad else f"FOUND in {bad}")
    return size<=8192 and not bad
def backup(dest):
    files=collect(); manifest={}
    with zipfile.ZipFile(dest,"w",zipfile.ZIP_DEFLATED) as z:
        for p in files:
            arc=str(p.relative_to(HOME)); data=p.read_bytes()
            manifest[arc]=hashlib.sha256(data).hexdigest(); z.writestr(arc,data)
        z.writestr("MANIFEST.json",json.dumps(manifest,indent=1))
    print(f"backup {dest} files={len(files)}")
def verify(path):
    with zipfile.ZipFile(path) as z:
        manifest=json.loads(z.read("MANIFEST.json")); ok=0
        for arc,h in manifest.items():
            if hashlib.sha256(z.read(arc)).hexdigest()==h: ok+=1
        print(f"verify {ok}/{len(manifest)} ok")
if __name__=="__main__":
    cmd=sys.argv[1] if len(sys.argv)>1 else "check"
    if cmd=="check": sys.exit(0 if check() else 1)
    elif cmd=="backup": backup(sys.argv[2])
    elif cmd=="verify": verify(sys.argv[2])
