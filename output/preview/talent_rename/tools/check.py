import os
import sys, json, hashlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from resolve import feats, sim, dhash, allv, find
from lib import exclusions
from old import icon as old_icon
from PIL import Image
import numpy as np

T = os.path.dirname(os.path.abspath(__file__)) + '/'

def sha(p):
    im = Image.open(p).convert('RGBA')
    return hashlib.sha1(im.tobytes() + str(im.size).encode()).hexdigest()

def metrics(p, q, fp=None, fq=None):
    fp = fp or feats(p); fq = fq or feats(q)
    c, s, m = sim(fp, fq)
    h = int((dhash(p) != dhash(q)).sum())
    return c, s, h

if sys.argv[1:2] == ['calib']:
    pairs = [('2009_KMS_v2.84', '1211004', '1211006'), ('2009_KMS_v2.84', '1211003', '1211005'),
             ('2009_KMS_v2.84', '3111005', '3211005'), ('2009_KMS_v2.84', '1001003', '2001003')]
    for v, a, b in pairs:
        print(allv[v][a][0], allv[v][b][0], metrics(allv[v][a][3], allv[v][b][3]))
    a = find('비홀더스 힐링')[2][3]; b = find('아크 엔젤릭 블레스')[2][3]; c = find('화이트 엔젤릭 블레스')[2][3]
    print('비홀더스 힐링-아크', metrics(a, b), '아크-화이트', metrics(b, c))
    a = find('크리티컬 샷')[2][3]; b = find('크리티컬 레이지')[2][3]; c = find('크리티컬 펀치')[2][3]
    print('크리티컬 샷-레이지', metrics(a, b), '샷-펀치', metrics(a, c))
    sys.exit()

r = json.load(open(T + 'resolved.json'))
items = [o for o in r['items']]
ids, names = exclusions()
used = {i: old_icon('2026_KMS_v1.2.421', i) for i in ids}
used = {k: v for k, v in used.items() if v}
F = {o['Id']: feats(o['iconPath']) for o in items}
UF = {k: feats(p) for k, p in used.items()}
S = {o['Id']: sha(o['iconPath']) for o in items}
US = {k: sha(p) for k, p in used.items()}
res = {'n': len(items), 'nameDup': len(items) - len({o['name'] for o in items}),
       'idDup': len(items) - len({o['skillId'] for o in items}),
       'noIcon': sum(1 for o in items if not o.get('iconPath')),
       'nameExcluded': [o['Id'] for o in items if o['nameExcluded']],
       'exactDup': [], 'similar': [], 'usedExact': [], 'usedSimilar': [], 'usedCount': len(used)}
TH_S, TH_H = 0.40, 12
byid = {o['Id']: o for o in items}
keys = list(F)
allp = []
for i in range(len(keys)):
    for j in range(i + 1, len(keys)):
        a, b = keys[i], keys[j]
        if S[a] == S[b]: res['exactDup'].append((a, b))
        c, s, h = metrics(byid[a]['iconPath'], byid[b]['iconPath'], F[a], F[b])
        allp.append((a, b, round(s, 3), h))
        if s < TH_S or h <= TH_H: res['similar'].append((a, b, round(s, 3), h))
    for k in used:
        a = keys[i]
        if S[a] == US[k]: res['usedExact'].append((a, k))
        c, s, h = metrics(byid[a]['iconPath'], used[k], F[a], UF[k])
        if s < TH_S or h <= TH_H: res['usedSimilar'].append((a, k, round(s, 3), h))
res['minShape'] = sorted(allp, key=lambda x: x[2])[:3]
res['minHash'] = sorted(allp, key=lambda x: x[3])[:3]
json.dump(res, open(T + 'check.json', 'w'), ensure_ascii=False, indent=1)
print(json.dumps(res, ensure_ascii=False))
