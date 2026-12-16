# 소비·캐시 아이템 아이콘 색인 (옛 판 우선) → items.pkl {id: (판, 이름, 설명, 아이콘 경로)}
import os, re, html, pickle
M = '/Volumes/P7/MapleStoryWorld/메이플데이터/'
T = os.path.dirname(os.path.abspath(__file__)) + '/'
VERS = ['2003_KMS_v1.21', '2009_KMS_v2.84', '2010_KMS_v2.114', '2012_KMS_v2.160']
names = {}
for v in VERS[1:][::-1]:  # 이름은 옛 판이 덮어씀
    for f in ('Consume.xml', 'Cash.xml'):
        p = M + v + '/_Strings/' + f
        if not os.path.exists(p): continue
        for m in re.finditer(r'<entry id="(\d+)"([^>]*)/>', open(p, encoding='utf-8').read()):
            a = dict(re.findall(r'(\w+)="([^"]*)"', m.group(2)))
            if 'name' in a: names[m.group(1).lstrip('0')] = (html.unescape(a['name']), html.unescape(a.get('desc', '')), f[:-4])
idx = {}
for v in VERS:
    base = M + v + ('/_Resources/Data/Item/' if v.startswith('2003') else '/_Resources/Item/')
    for kind in ('Consume', 'Cash'):
        d = base + kind
        if not os.path.isdir(d): continue
        for img in os.listdir(d):
            if img.startswith('.'): continue
            for iid in os.listdir(d + '/' + img):
                if iid.startswith('.'): continue
                p = '%s/%s/%s/info/icon.png' % (d, img, iid)
                k = iid.lstrip('0')
                if k in idx or not os.path.exists(p): continue
                if k not in names: continue
                idx[k] = (v, names[k][0], names[k][1], p, names[k][2])
pickle.dump(idx, open(T + 'items.pkl', 'wb'))
from collections import Counter
print(len(idx), Counter(x[0][:4] for x in idx.values()))
