# draft_v1.json(구조·효과) + resolved2.json(이름·아이콘) → ../draft.json, 문서용 표(../tools/tables2.md)
import json, os
T = os.path.dirname(os.path.abspath(__file__)) + '/'
d = json.load(open(T + '../draft_v1.json')); r = {o['Id']: o for o in json.load(open(T + 'resolved2.json'))}
for i in d['items']:
    o = r[i['Id']]
    i['prevName'] = i['newName']
    i.update(newName=o['newName'], iconPath=o['iconPath'], iconSource=o['iconSource'], iconKind=o['iconKind'],
             grade=o['grade'], gradeWhy=o['gradeWhy'], version=o['version'], skillId=o.get('skillId', ''), itemId=o.get('itemId', ''))
    i['skillName'] = o['iconSource'] if o['iconKind'] == 'skill' else ''
for m in d['moved']:
    m['name'] = r[m['toId']]['newName']
d['iconRule'] = '1단=격1(초보자·1차·단순한 아이템) … 4단=격4(4차·화려한 아이템). 스킬 격 = 전직 차수(tools/grade.py), 아이템 격 = 그림 판단(gradeWhy)'
json.dump(d, open(T + '../draft.json', 'w'), ensure_ascii=False, indent=1)
nm = {x['Route']: x['nameCandidates'][0] for x in d['routes']}
L = []
for ro in d['routes']:
    L.append('\n#### %s %s (%s)%s\n' % ({'Atk': '공격', 'Def': '방어', 'Util': '특수'}[ro['Tab']], nm[ro['Route']], ro['Route'], ' — 새 길' if ro['isNew'] else ''))
    L.append('길 보너스: ' + ' / '.join('%d점 %s' % (b['at'], b['label']) for b in ro['bonus']) + '\n')
    L.append('| 칸 | 이름 | 아이콘 원본 (종류·판·번호) | 격 (근거) | 효과 | 수치 | 규칙 | 출처 칸 |')
    L.append('|---|---|---|---|---|---|---|---|')
    for i in [x for x in d['items'] if x['Route'] == ro['Route']]:
        src = ('%s %s' % (i['fromId'], i['oldName'])) if i['fromId'] else '새 칸'
        kind = '스킬' if i['iconKind'] == 'skill' else '아이템'
        L.append('| %d단 %d | **%s** | %s (%s·%s·%s) | %d (%s) | %s `%s` | %s×%s | %s | %s |' % (
            i['Tier'], i['Col'], i['newName'], i['iconSource'], kind, i['version'][:4], i['skillId'] or i['itemId'], i['grade'], i['gradeWhy'],
            i['desc'].replace('|', '/'), i['effectKey'], i['perLv'], i['maxLv'], '규칙' if i['rule'] else '', src + (' · **새 코드**' if i['needCode'] else '')))
open(T + 'tables2.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
from collections import Counter
print(Counter(i['version'][:4] for i in d['items']), Counter(i['iconKind'] for i in d['items']))
