# 대화 기록(jsonl)에서 메이커 명령 결과(JSON 배열)를 찾아 RUID 목록으로 저장
import json, sys, re
LOG='/Users/seogeon-u/.claude/projects/-Users-seogeon-u-orbis-tower-rpg/77a25ded-ea2f-4460-abd0-a710532973f7/subagents/agent-aa3c09008f30b2485.jsonl'
key=sys.argv[1]; out=sys.argv[2]
found=None
for line in open(LOG,encoding='utf-8'):
    if key not in line: continue
    try: rec=json.loads(line)
    except: continue
    def walk(o):
        global found
        if isinstance(o,str):
            if key in o and '"output":"[' in o: 
                try:
                    d=json.loads(o); found=d
                except Exception: pass
        elif isinstance(o,dict):
            for v in o.values(): walk(v)
        elif isinstance(o,list):
            for v in o: walk(v)
    walk(rec)
arr=json.loads(found['output'])
json.dump(arr,open(out,'w'),ensure_ascii=False)
print(len(arr), all(a.get('Code')==0 for a in arr))
