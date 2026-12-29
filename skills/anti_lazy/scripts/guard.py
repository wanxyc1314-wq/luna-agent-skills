#!/usr/bin/env python3
"""守卫:防报完成太快/空壳/数量心算/假自信。用法: guard.py claim "文本" | skill <目录> | count <路径>"""
import sys,os,re,hashlib,datetime
LEDGER=os.path.expanduser('~/workspace/update-room/violation-ledger.md')
def claim(t):
 issues=[]
 if re.search(r'完成|装好|没漏|搞定',t) and not re.search(r'已验证|sha256|bytes|exit|输出|证据',t): issues.append('完成声明无证据')
 if re.search(r'\d+\s*(个|条|张)',t) and not re.search(r'ls|wc|grep|命令|输出',t): issues.append('数字无统计命令')
 if not re.search(r'已验证|推测|未知',t): issues.append('主张未分级')
 print('PASS' if not issues else 'FAIL: '+'; '.join(issues))
 return not issues
def skill(d):
 p=os.path.join(os.path.expanduser(d),'SKILL.md')
 if not os.path.isfile(p): print('FAIL: 无SKILL.md');return False
 t=open(p,encoding='utf-8').read()
 ok=all(k in t for k in ['触发']) and len(t)>300 and t.startswith('---')
 print('PASS' if ok else 'FAIL: 空壳嫌疑',len(t),'bytes');return ok
def count(p):
 p=os.path.expanduser(p)
 n=len([f for _,_,fs in os.walk(p) for f in fs]) if os.path.isdir(p) else -1
 print('count',p,n)
if __name__=='__main__':
 cmd=sys.argv[1] if len(sys.argv)>1 else ''
 if cmd=='claim': sys.exit(0 if claim(sys.argv[2]) else 1)
 elif cmd=='skill': sys.exit(0 if skill(sys.argv[2]) else 1)
 elif cmd=='count': count(sys.argv[2])
 else: print(__doc__)
