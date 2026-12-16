# spec.json + resolved.json → ../draft.json (요청 형식)
import json, os
T = os.path.dirname(os.path.abspath(__file__)) + '/'
sp = json.load(open(T + 'spec.json')); r = json.load(open(T + 'resolved.json'))
by = {o['Id']: o for o in r['items']}
import csv
CSV = {x['Id']: x for x in csv.DictReader(open(T + '../../../../RootDesk/MyDesk/Data/TalentTable.csv', encoding='utf-8-sig'))}
def real(f):
    for k in (f, f + 'R'):
        if k in CSV: return k
    return ''
for it in sp['items']:
    if it['fromId']:
        k = real(it['fromId']); o = CSV[k]
        it['fromId'] = k; it['oldName'] = o['Name']; it['desc'] = o['Desc']
        if it['Tier'] < 4: it['rule'] = int(o['Rule'])
        if it['Tier'] == 4 and int(o['MaxLv']) > 1: it['why'] += ' (원본 %s×%s)' % (o['PerLv'], o['MaxLv'])
routes = [dict(Route=a, Tab=b, Order=c, isNew=d, curName=e, nameCandidates=f, theme=g,
               bonus=[dict(at=at, key=k, value=v, label=l) for at, (k, v, l) in zip((4, 7, 10), h)])
          for a, b, c, d, e, f, g, h in sp['routes']]
items = []
for it in sp['items']:
    o = by['%s%d%d' % (it['Route'], it['Tier'], it['Col'])]
    items.append(dict(Id='%s_%d_%d' % (it['Route'], it['Tier'], it['Col']), Route=it['Route'], Tier=it['Tier'], Col=it['Col'], fromId=it['fromId'], newName=it['newName'],
                      skillId=o['skillId'], skillName=it['newName'], version=o['version'], iconPath=o['iconPath'],
                      oldName=it.get('oldName', ''), effectKey=it['effectKey'], perLv=it['perLv'], maxLv=it['maxLv'], desc=it['desc'], rule=it['rule'],
                      needCode=it['needCode'], why=it['why']))
moved = [dict(fromId=i['fromId'], toId=i['Id'], oldName=i['oldName'], name=i['newName'], note=i['why']) for i in items
         if i['fromId'] and (i['fromId'].rstrip('R')[:-2] != i['Route'] or i['fromId'].rstrip('R')[-2:-1] != str(i['Tier']) or (i['Tier'] == 4))]
d = dict(routes=routes, items=items,
         tierReqs=[dict(tier=1, need=0), dict(tier=2, need=3), dict(tier=3, need=6), dict(tier=4, need=9)],
         bonusNeed=[4, 7, 10], routeMax=10, totalPoints=48,
         dropped=[dict(Id=a, name=b, desc=CSV[a]['Desc'], effect='%s %s×%s' % (CSV[a]['EffectKey'], CSV[a]['PerLv'], CSV[a]['MaxLv']), reason=c) for a, b, c in sp['dropped']], moved=moved)
json.dump(d, open(T + '../draft.json', 'w'), ensure_ascii=False, indent=1)
print(len(items), 'moved', len(moved), 'needCode', [i['Id'] for i in items if i['needCode']])
