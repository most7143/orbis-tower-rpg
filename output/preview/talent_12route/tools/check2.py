# 2차 초안 검사: python3 check2.py → resolved2.json, check2.json (요약 출력)
import os, sys, json, pickle, hashlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from resolve import feats, sim, dhash, allv
from grade import skill_grade
from lib import exclusions
from old import icon as old_icon
from PIL import Image
T = os.path.dirname(os.path.abspath(__file__)) + '/'
items = pickle.load(open(T + 'items.pkl', 'rb'))
O = ['2003_KMS_v1.21', '2009_KMS_v2.84', '2010_KMS_v2.114', '2012_KMS_v2.160', '2026_KMS_v1.2.421']
def sha(p):
    im = Image.open(p).convert('RGBA'); return hashlib.sha1(im.tobytes() + str(im.size).encode()).hexdigest()
ids, names = exclusions()
mp = json.load(open(T + 'map2.json'))
for o in mp:
    k, i = o['ref'][0], o['ref'][1:]
    if k == 'S':
        for v in O:
            r = allv[v].get(i)
            if r and r[3]:
                o.update(version=v, iconPath=r[3], iconSource=r[0], iconKind='skill', skillId=i); break
        g, why = skill_grade(i); o['grade'] = g; o['gradeWhy'] = why
        o['banned'] = (i in ids) or (int(i) // 10000 == 412)
    else:
        x = items[i]
        o.update(version=x[0], iconPath=x[3], iconSource=x[1], iconKind='item', skillId='', itemId=i)
        g, why = o['itemGrade'].split('|'); o['grade'] = int(g); o['gradeWhy'] = '아이템 그림: ' + why
        o['banned'] = False
used = {k: v for k, v in ((i, old_icon('2026_KMS_v1.2.421', i)) for i in ids) if v}
F = {o['Id']: feats(o['iconPath']) for o in mp}; S = {o['Id']: sha(o['iconPath']) for o in mp}
UF = {k: feats(p) for k, p in used.items()}; US = {k: sha(p) for k, p in used.items()}
by = {o['Id']: o for o in mp}
res = {'n': len(mp), 'nameDup': len(mp) - len({o['newName'] for o in mp}), 'refDup': len(mp) - len({o['ref'] for o in mp}),
       'noIcon': [o['Id'] for o in mp if not os.path.exists(o.get('iconPath', ''))],
       'nameExcluded': [(o['Id'], o['newName'], sorted(names[o['newName']])) for o in mp if o['newName'] in names],
       'banned': [o['Id'] for o in mp if o['banned']],
       'gradeOff': [(o['Id'], o['Tier'], o['grade'], o['iconSource']) for o in mp if o['grade'] != o['Tier']],
       'exactDup': [], 'similar': [], 'usedExact': [], 'usedSimilar': [], 'usedCount': len(used)}
ks = list(F); allp = []
for a_i in range(len(ks)):
    a = ks[a_i]
    for b in ks[a_i + 1:]:
        if S[a] == S[b]: res['exactDup'].append((a, b))
        s = sim(F[a], F[b])[1]; h = int((dhash(by[a]['iconPath']) != dhash(by[b]['iconPath'])).sum())
        allp.append((a, b, round(s, 3), h))
        if s < 0.40 or h <= 12: res['similar'].append((a, b, round(s, 3), h))
    for k in used:
        if S[a] == US[k]: res['usedExact'].append((a, k))
        s = sim(F[a], UF[k])[1]; h = int((dhash(by[a]['iconPath']) != dhash(used[k])).sum())
        if s < 0.40 or h <= 12: res['usedSimilar'].append((a, k, round(s, 3), h))
res['minShape'] = sorted(allp, key=lambda x: x[2])[:20]
json.dump(mp, open(T + 'resolved2.json', 'w'), ensure_ascii=False, indent=1)
json.dump(res, open(T + 'check2.json', 'w'), ensure_ascii=False, indent=1)
for k in ['n', 'nameDup', 'refDup', 'noIcon', 'nameExcluded', 'banned', 'gradeOff', 'exactDup', 'usedExact', 'similar', 'usedSimilar']:
    print(k, res[k])
print('minShape', res['minShape'][:5])
