# 특성 v2 초안: 원본 아이콘 찾기 → 검사(이름·id·그림 중복, 게임 기존 이름·아이콘과 겹침) → draft.json·미리보기.
# 픽셀 비교·제외 목록은 81칸 초안 도구(../../talent_rename/tools)를 그대로 쓴다.
# 실행: python3 output/preview/talent_v2/tools/run.py
import os, sys, json, re, hashlib, pickle
HERE = os.path.dirname(os.path.abspath(__file__))
OLD = os.path.abspath(os.path.join(HERE, '../../talent_rename/tools'))
sys.path.insert(0, OLD)
sys.path.insert(0, HERE)
from lib import exclusions, rows, PROJ
from resolve import feats, sim, dhash
from old import icon as old_icon
from spec import TABS, ITEMS, TIER_REQS, BONUS, SOFT, EXPECT
from PIL import Image, ImageDraw, ImageFont

OUT = os.path.abspath(os.path.join(HERE, '..')) + '/'
allv = pickle.load(open(OLD + '/allv.pkl', 'rb'))
ORDER = ['2003_KMS_v1.21', '2009_KMS_v2.84', '2010_KMS_v2.114', '2012_KMS_v2.160', '2026_KMS_v1.2.421']
TH_S, TH_H = 0.40, 12

def oldest(sid):
    # 쓰려는 이름(EXPECT)과 이름이 같은 가장 오래된 버전
    for v in ORDER:
        r = allv[v].get(sid)
        if r and r[3] and r[0] == EXPECT.get(sid, r[0]):
            return v, r
    return None, None

def sha(p):
    im = Image.open(p).convert('RGBA')
    return hashlib.sha1(im.tobytes() + str(im.size).encode()).hexdigest()

def fill(desc, per, mx):
    v = '%g' % round(per * mx, 4)
    d = desc.replace('{v}', v)
    return re.sub(r'\{c:[^=}]+=([^}]+)\}', r'\1', d)

old = {r['Id']: r for r in rows('TalentTable.csv')}
ids, names = exclusions()
items = []
for (tab, tier, col, fid, key, per, mx, desc, rule, sid, why) in ITEMS:
    v, r = oldest(sid)
    it = {'Tab': tab, 'Tier': tier, 'Col': col, 'fromId': fid, 'newName': r[0] if r else '', 'skillId': sid,
          'skillName': r[0] if r else '', 'version': v or '', 'iconPath': r[3] if r else '',
          'effectKey': key, 'perLv': per, 'maxLv': mx, 'descRaw': desc, 'desc': fill(desc, per, mx), 'rule': rule, 'why': why}
    if fid:
        o = old[fid]
        it['oldName'] = o['Name']; it['oldPerLv'] = float(o['PerLv']); it['oldMaxLv'] = int(o['MaxLv'])
        if o['EffectKey'] != key: it['keyMismatch'] = o['EffectKey']
    latest = allv['2026_KMS_v1.2.421'].get(sid, (None,))[0]
    it['nameLatest'] = latest if latest and latest != it['newName'] else ''
    it['conflict'] = SOFT.get(it['newName'], '')
    items.append(it)

# ── 검사
res = {'n': len(items)}
res['noIcon'] = [i['newName'] or i['skillId'] for i in items if not i['iconPath'] or not os.path.exists(i['iconPath'])]
res['nameDup'] = len(items) - len({i['newName'] for i in items})
res['idDup'] = len(items) - len({i['skillId'] for i in items})
res['nameExcluded'] = [i['newName'] for i in items if i['newName'] in names]
res['idExcluded'] = [i['skillId'] for i in items if i['skillId'] in ids]
# 직업 스킬 이름과 부분 겹침(참고): 한쪽이 다른 쪽을 포함
job = {r['Name'] for r in rows('JobSkillTable.csv')}
res['jobNamePartial'] = sorted({(i['newName'], j) for i in items for j in job if j and len(j) >= 2 and (j in i['newName'] or i['newName'] in j)})
# 나이트로드(412xxxx)·히어로(110~112xxxx) 스킬 사용 여부
res['nightlordUsed'] = [i['newName'] for i in items if i['skillId'].startswith('412')]
res['heroLineUsed'] = [i['newName'] for i in items if i['skillId'][:3] in ('110', '111', '112') and len(i['skillId']) == 7]
used = {k: old_icon('2026_KMS_v1.2.421', k) for k in ids}
used = {k: p for k, p in used.items() if p}
F = {n: feats(i['iconPath']) for n, i in enumerate(items)}
S = {n: sha(i['iconPath']) for n, i in enumerate(items)}
UF = {k: feats(p) for k, p in used.items()}
US = {k: sha(p) for k, p in used.items()}
res['usedCount'] = len(used)
res['exactDup'] = []; res['similar'] = []; res['usedExact'] = []; res['usedSimilar'] = []
allp = []; allu = []
for a in range(len(items)):
    for b in range(a + 1, len(items)):
        if S[a] == S[b]: res['exactDup'].append((items[a]['newName'], items[b]['newName']))
        c, s, m = sim(F[a], F[b]); h = int((dhash(items[a]['iconPath']) != dhash(items[b]['iconPath'])).sum())
        allp.append((items[a]['newName'], items[b]['newName'], round(s, 3), h))
        if s < TH_S or h <= TH_H: res['similar'].append((items[a]['newName'], items[b]['newName'], round(s, 3), h))
    for k in used:
        if S[a] == US[k]: res['usedExact'].append((items[a]['newName'], k))
        c, s, m = sim(F[a], UF[k]); h = int((dhash(items[a]['iconPath']) != dhash(used[k])).sum())
        allu.append((items[a]['newName'], k, round(s, 3), h))
        if s < TH_S or h <= TH_H: res['usedSimilar'].append((items[a]['newName'], k, round(s, 3), h))
res['minShape'] = sorted(allp, key=lambda x: x[2])[:3]
res['minHash'] = sorted(allp, key=lambda x: x[3])[:3]
res['usedMinShape'] = sorted(allu, key=lambda x: x[2])[:3]
res['usedMinHash'] = sorted(allu, key=lambda x: x[3])[:3]
res['versions'] = {v[:4]: sum(1 for i in items if i['version'] == v) for v in ORDER}
# 포인트
per_tab = {t['Tab']: sum(i['maxLv'] for i in items if i['Tab'] == t['Tab'] and i['Col'] == 1) for t in TABS}
res['pointsPerTab'] = per_tab
res['pointsAll'] = sum(per_tab.values())
res['oldPointsAll'] = sum(int(o['MaxLv']) for o in old.values()) - sum(int(o['MaxLv']) for o in old.values() if int(o['Tier']) <= 4 and int(o['Col']) == 2)
json.dump(res, open(HERE + '/check.json', 'w'), ensure_ascii=False, indent=1)
print(json.dumps(res, ensure_ascii=False))

# ── draft.json
kept = {i['fromId'] for i in items}
dropped = [{'Id': o['Id'], 'name': o['Name'], 'desc': fill(o['Desc'], float(o['PerLv']), int(o['MaxLv']))} for o in old.values() if o['Id'] not in kept]
draft = {'tabs': [{'Tab': t['Tab'], 'routeNameCandidates': t['routeNameCandidates'], 'theme': t['theme']} for t in TABS],
         'items': [{k: i[k] for k in ('Tab', 'Tier', 'Col', 'fromId', 'newName', 'skillId', 'skillName', 'version', 'iconPath', 'effectKey', 'perLv', 'maxLv', 'desc', 'rule', 'why')} | {'conflict': i['conflict'], 'nameLatest': i['nameLatest']} for i in items],
         'tierReqs': TIER_REQS,
         'bonus': [{'Tab': b['Tab'], 'steps': [{'at': s[0], 'key': s[1], 'value': s[2], 'label': s[3].replace('{v}', str(s[2]))} for s in b['steps']]} for b in BONUS],
         'dropped': dropped}
json.dump(draft, open(OUT + 'draft.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('dropped', len(dropped))

# ── 미리보기: 탭마다 4단 × 2칸 (원본 아이콘 2배)
fp = '/System/Library/Fonts/AppleSDGothicNeo.ttc'
f15 = ImageFont.truetype(fp, 15); f12 = ImageFont.truetype(fp, 12); f20 = ImageFont.truetype(fp, 20)
CW, CH = 300, 118
W = 40 + CW * 3; H = 70 + CH * 8 + 10
img = Image.new('RGB', (W, H), (245, 245, 245)); d = ImageDraw.Draw(img)
d.text((12, 10), '특성 v2 초안 — 탭마다 4단 × 2칸(단마다 하나 선택), 원본 옛 버전 아이콘 2배. 금색 테두리 = 규칙 칸', font=f20, fill=(20, 20, 20))
for ti, t in enumerate(TABS):
    x0 = 20 + ti * CW
    d.text((x0, 40), '%s (%s)' % (t['name'], ' / '.join(t['routeNameCandidates'])), font=f20, fill=(20, 60, 140))
    for it in [i for i in items if i['Tab'] == t['Tab']]:
        y = 70 + ((it['Tier'] - 1) * 2 + (it['Col'] - 1)) * CH
        ic = Image.open(it['iconPath']).convert('RGBA')
        ic = ic.resize((ic.width * 2, ic.height * 2), Image.NEAREST)
        bg = Image.new('RGBA', (72, 72), (255, 255, 255, 255)); bg.alpha_composite(ic, ((72 - ic.width) // 2, (72 - ic.height) // 2))
        img.paste(bg.convert('RGB'), (x0 + 2, y + 2))
        d.rectangle((x0 + 1, y + 1, x0 + 74, y + 74), outline=(214, 160, 30) if it['rule'] else (60, 60, 60), width=3 if it['rule'] else 1)
        d.text((x0 + 82, y + 2), '%d단-%d  %s' % (it['Tier'], it['Col'], it['newName']), font=f15, fill=(0, 0, 0))
        d.text((x0 + 82, y + 22), '%s · %s · 최대 %d' % (it['version'][:4], it.get('oldName', '새 효과'), it['maxLv']), font=f12, fill=(110, 110, 110))
        desc = it['desc']; lines = [desc[k:k + 17] for k in range(0, len(desc), 17)][:3]
        for li, s in enumerate(lines): d.text((x0 + 82, y + 40 + li * 16), s, font=f12, fill=(40, 40, 40))
img.save(OUT + 'icons_24.png')

# 가장 비슷한 짝(24칸끼리 3, 게임 기존 아이콘과 3)
byn = {i['newName']: i for i in items}
img2 = Image.new('RGB', (820, 60 + 90 * 6), (245, 245, 245)); d2 = ImageDraw.Draw(img2)
d2.text((10, 10), '가장 비슷한 짝 (밝기 구조 차이: 0 = 같은 그림, 0.40 미만이면 비슷한 그림으로 판정)', font=f15, fill=(0, 0, 0))
def put(p, x, y):
    ic = Image.open(p).convert('RGBA'); ic = ic.resize((ic.width * 2, ic.height * 2), Image.NEAREST)
    bg = Image.new('RGBA', (72, 72), (255, 255, 255, 255)); bg.alpha_composite(ic, ((72 - ic.width) // 2, (72 - ic.height) // 2))
    img2.paste(bg.convert('RGB'), (x, y))
yy = 40
for a, b, s, h in res['minShape']:
    put(byn[a]['iconPath'], 10, yy); put(byn[b]['iconPath'], 100, yy)
    d2.text((190, yy + 25), '%s ↔ %s   구조차 %.3f  해시거리 %d' % (a, b, s, h), font=f15, fill=(0, 0, 0)); yy += 90
for a, k, s, h in res['usedMinShape']:
    put(byn[a]['iconPath'], 10, yy); put(used[k], 100, yy)
    d2.text((190, yy + 25), '%s ↔ 게임 사용 원본 %s   구조차 %.3f  해시거리 %d' % (a, k, s, h), font=f15, fill=(0, 0, 0)); yy += 90
img2.save(OUT + 'closest_pairs.png')
print('ok')
