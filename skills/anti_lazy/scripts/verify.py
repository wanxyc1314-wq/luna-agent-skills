#!/usr/bin/env python3
import sys,os,hashlib
for p in sys.argv[1:]:
 p=os.path.expanduser(p)
 if os.path.isdir(p):
  files=[os.path.join(r,f) for r,_,fs in os.walk(p) for f in fs]
  print("DIR",p,"files=",len(files))
 elif os.path.isfile(p):
  b=open(p,'rb').read()
  print("FILE",p,"bytes=",len(b),"lines=",b.count(b'\n'),"sha256=",hashlib.sha256(b).hexdigest()[:16])
 else:
  print("MISSING",p)
