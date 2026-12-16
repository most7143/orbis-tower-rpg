import os
import pickle, sys, json, csv, hashlib, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import exclusions, rows, PROJ
from old import icon as old_icon
from PIL import Image
import numpy as np

T = os.path.dirname(os.path.abspath(__file__)) + '/'
allv = pickle.load(open(T + 'allv.pkl', 'rb'))
ORDER = ['2003_KMS_v1.21', '2009_KMS_v2.84', '2010_KMS_v2.114', '2012_KMS_v2.160', '2026_KMS_v1.2.421']

def find(name):
    for v in ORDER:
        hits = sorted([i for i, r in allv[v].items() if r[0] == name], key=lambda x: (len(x), x))
        if hits:
            return v, hits[0], allv[v][hits[0]]
    return None

def load_img(p):
    im = Image.open(p).convert('RGBA')
    return im

def feats(p):
    im = load_img(p)
    raw = hashlib.sha1(im.tobytes() + str(im.size).encode()).hexdigest()
    # 내용 영역만 잘라 32x32로 맞춤
    bbox = im.getbbox() or (0, 0, im.size[0], im.size[1])
    im2 = im.crop(bbox).resize((32, 32), Image.BILINEAR)
    a = np.asarray(im2).astype(float)
    alpha = a[..., 3:4] / 255.0
    rgb = a[..., :3] * alpha + 128 * (1 - alpha)
    lum = rgb.mean(axis=2)
    lum_n = (lum - lum.mean()) / (lum.std() + 1e-6)
    return raw, rgb, lum_n, a[..., 3]

def sim(f1, f2):
    color = np.abs(f1[1] - f2[1]).mean()            # 0~255, 작을수록 같음
    shape = np.abs(f1[2] - f2[2]).mean()            # 밝기 구조(색 바꿈 무시), 0~2
    amask = np.abs(f1[3] - f2[3]).mean()
    return color, shape, amask

def main():
    ids, names = exclusions()
    talents = {r['Id']: r for r in rows('TalentTable.csv')}
    mp = [l.rstrip('\n').split('\t') for l in open(T + 'map.tsv', encoding='utf-8') if l.strip()]
    out = []
    for tid, nm, why in mp:
        f = find(nm)
        rec = {'Id': tid, 'name': nm, 'why': why}
        if not f:
            rec['err'] = '이름 없음'; out.append(rec); continue
        v, sid, r = f
        rec.update(version=v, skillId=sid, iconPath=r[3])
        rec['nameExcluded'] = nm in names
        rec['idExcluded'] = sid in ids
        out.append(rec)
    # 게임에서 쓰는 그림: 피할 원본 스킬 id의 2026 아이콘
    used = {}
    for i in ids:
        p = old_icon('2026_KMS_v1.2.421', i)
        if p: used['2026:' + i] = p
    F = {o['Id']: feats(o['iconPath']) for o in out if 'iconPath' in o}
    U = {k: feats(p) for k, p in used.items()}
    res = {'items': out, 'pairs': [], 'usedHits': [], 'usedCount': len(U)}
    keys = list(F)
    for a in range(len(keys)):
        for b in range(a + 1, len(keys)):
            c, s, m = sim(F[keys[a]], F[keys[b]])
            res['pairs'].append((keys[a], keys[b], round(c, 1), round(s, 3), round(m, 1), F[keys[a]][0] == F[keys[b]][0]))
        for k, uf in U.items():
            c, s, m = sim(F[keys[a]], uf)
            res['usedHits'].append((keys[a], k, round(c, 1), round(s, 3), round(m, 1), F[keys[a]][0] == uf[0]))
    json.dump(res, open(T + 'resolved.json', 'w'), ensure_ascii=False)

if __name__ == '__main__':
    main()

def dhash(p, n=8):
    im = Image.open(p).convert('RGBA')
    bg = Image.new('RGBA', im.size, (128, 128, 128, 255)); bg.alpha_composite(im)
    g = bg.convert('L').resize((n + 1, n), Image.BILINEAR)
    a = np.asarray(g).astype(int)
    return (a[:, 1:] > a[:, :-1]).ravel()

def hsig(p):
    # 색 분포(색조 히스토그램)
    im = Image.open(p).convert('RGBA')
    hsv = np.asarray(im.convert('RGB').convert('HSV')).reshape(-1, 3)
    al = np.asarray(im)[..., 3].ravel() > 128
    h = np.histogram(hsv[al, 0], bins=12, range=(0, 256))[0].astype(float)
    return h / (h.sum() + 1e-6)
