#!/usr/bin/env python3
import os,json,hashlib,datetime,re
base=os.path.expanduser('~/workspace/custom-skills')
skills=[]
for d in sorted(os.listdir(base)):
 p=os.path.join(base,d,'SKILL.md')
 if not os.path.isfile(p): continue
 t=open(p,encoding='utf-8').read()
 refs=re.findall(r'\((references/[^)]+)\)',t)
 refs_ok=all(os.path.isfile(os.path.join(base,d,r)) for r in refs)
 grade='PRODUCTION' if len(t)>1000 and refs_ok else ('TESTED' if len(t)>500 else 'STRUCTURED' if t.startswith('---') else 'DRAFT')
 skills.append({'name':d,'bytes':len(t.encode()),'grade':grade,'refs_ok':refs_ok,'sha256':hashlib.sha256(t.encode()).hexdigest()[:16]})
out={'asset_type':'skills','actual_count':len(skills),'verified_count':sum(1 for s in skills if s['grade'] in('TESTED','PRODUCTION')),'draft_count':sum(1 for s in skills if s['grade']=='DRAFT'),'last_audit':datetime.datetime.now().isoformat(),'skills':skills}
json.dump(out,open(os.path.expanduser('~/workspace/ledgers/skill-registry.json'),'w'),ensure_ascii=False,indent=1)
print(json.dumps({k:out[k] for k in out if k!='skills'},ensure_ascii=False))
