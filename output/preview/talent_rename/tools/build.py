import sys, json, re, os, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import rows, PROJ
from resolve import feats, sim
from old import icon as old_icon
from PIL import Image, ImageDraw, ImageFont

T = os.path.dirname(os.path.abspath(__file__)) + '/'
OUT = PROJ + '/output/preview/talent_rename/'
os.makedirs(OUT, exist_ok=True)
r = json.load(open(T + 'resolved.json'))
talent = {x['Id']: x for x in rows('TalentTable.csv')}
routes = rows('TalentRouteTable.csv')

def fill_desc(t):
    d = t['Desc']
    per = float(t['PerLv']); mx = int(t['MaxLv'])
    v = per * mx
    vs = ('%g' % round(v, 4))
    d = d.replace('{v}', vs)
    d = re.sub(r'\{c:[^=}]+=([^}]+)\}', r'\1', d)
    return d

ROUTE_CAND = {
    'Destroy': ['버서커', '분노'],
    'Affliction': ['불과 독', '아크메이지'],
    'Haste': ['부스터', '질풍'],
    'Tough': ['철벽', '나이트'],
    'Recover': ['클레릭', '프리스트'],
    'Counter': ['파티 퀘스트', '원정대'],
    'Wealth': ['메소', '시프 마스터'],
    'Break': ['럭키', '여신의 축복'],
    'Explore': ['모험', '보물 지도'],
}

import pickle
allv2026 = pickle.load(open(T + 'allv.pkl', 'rb'))['2026_KMS_v1.2.421']
SOFT = {
    '드레인 애로우': '이름에 "드레인"이 들어감(나이트로드 직업 스킬 드레인·축복 "흡혈"과 이름이 비슷). 그림은 다름',
    '쉐도우 메소': '메소 스킬 4종(쉐도우 메소·메소 업·메소 가드·그리드)이 모두 금화 그림. 픽셀 비교로는 서로 다른 그림',
    '메소 업': '메소 스킬 4종이 모두 금화 그림(서로 다른 그림)',
    '메소 가드': '메소 스킬 4종이 모두 금화 그림(서로 다른 그림)',
    '그리드': '메소 스킬 4종이 모두 금화 그림(서로 다른 그림)',
    '더블 럭키 다이스': '바이퍼 직업 스킬 "럭키 다이스"와 이름이 비슷(그림은 다름)',
    '엘리멘탈 리셋': '효과(속성 무속성화)가 "재사용 초기화"와 다름. 이름의 "리셋"만 맞음',
    '암살': '쓰지 않는 옛 표 SkillTable.csv의 #Note("암살 아이콘")와 같은 스킬 이름. 그 표는 코드에서 읽지 않음',
    '헤이스트': '쓰지 않는 옛 표 SkillTable.csv의 #Note("헤이스트 아이콘")와 같은 스킬 이름. 그 표는 코드에서 읽지 않음',
    '뱀파이어': '쓰지 않는 옛 표 SkillTable.csv의 #Note("뱀파이어 아이콘")와 같은 스킬 이름. 그 표는 코드에서 읽지 않음',
    '메소 익스플로전': '쓰지 않는 옛 표 SkillTable.csv의 #Note("메소 익스플로젼 아이콘")와 같은 스킬. 그 표는 코드에서 읽지 않음',
}
items = []
for o in r['items']:
    t = talent[o['Id']]
    v = o['version']
    note = ''
    if v.startswith('2026'):
        note = '옛날 버전(2003~2012)에 없는 스킬이라 최신판(2026) 아이콘을 씀'
    latest = allv2026.get(o['skillId'], (None,))[0]
    soft = SOFT.get(o['name'])
    if soft:
        note = (note + ' / ' if note else '') + soft
    items.append({
        'Id': o['Id'], 'Route': t['Route'], 'Tier': int(t['Tier']), 'Col': int(t['Col']),
        'curName': t['Name'], 'newName': o['name'], 'skillId': o['skillId'], 'skillName': o['name'],
        'version': v, 'iconPath': o['iconPath'],
        'nameLatest': (latest if latest and latest != o['name'] else ''),
        'desc': fill_desc(t), 'why': o['why'], 'conflict': note,
    })
data = {'items': items, 'routes': [{'Route': x['Route'], 'curName': x['Name'], 'candidates': ROUTE_CAND[x['Route']]} for x in routes]}
json.dump(data, open(OUT + 'draft.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

# 미리보기: 길마다 한 줄, 원본 아이콘 2배
font = ImageFont.truetype('/System/Library/Fonts/AppleSDGothicNeo.ttc', 15)
fsm = ImageFont.truetype('/System/Library/Fonts/AppleSDGothicNeo.ttc', 12)
fh = ImageFont.truetype('/System/Library/Fonts/AppleSDGothicNeo.ttc', 20)
order = [x['Route'] for x in routes]
CW, CH = 150, 130
W = 120 + CW * 9; H = 50 + CH * len(order)
img = Image.new('RGB', (W, H), (245, 245, 245)); d = ImageDraw.Draw(img)
d.text((10, 10), '특성 81칸 새 이름·옛날 버전 원본 아이콘(2배) — 위: 새 이름 / 아래: 지금 이름·버전', font=fh, fill=(20, 20, 20))
for ri, rt in enumerate(order):
    y = 50 + ri * CH
    rn = [x for x in routes if x['Route'] == rt][0]['Name']
    d.text((10, y + 40), rn, font=fh, fill=(30, 30, 30))
    row = sorted([it for it in items if it['Route'] == rt], key=lambda z: (z['Tier'], z['Col']))
    for ci, it in enumerate(row):
        x = 120 + ci * CW
        ic = Image.open(it['iconPath']).convert('RGBA')
        ic = ic.resize((ic.width * 2, ic.height * 2), Image.NEAREST)
        bg = Image.new('RGBA', (72, 72), (255, 255, 255, 255))
        bg.alpha_composite(ic, ((72 - ic.width) // 2, (72 - ic.height) // 2))
        img.paste(bg.convert('RGB'), (x + 39, y + 2))
        d.rectangle((x + 38, y + 1, x + 111, y + 74), outline=(60, 60, 60))
        d.text((x + 4, y + 78), it['newName'], font=font, fill=(0, 0, 0))
        d.text((x + 4, y + 98), '%s · %s' % (it['curName'], it['version'][:4]), font=fsm, fill=(110, 110, 110))
img.save(OUT + 'icons_81.png')

# 가장 비슷한 짝 5개와 게임 기존 아이콘과 가장 비슷한 5개
pairs = sorted(r['pairs'], key=lambda p: p[3])[:5]
used = sorted(r['usedHits'], key=lambda p: p[3])[:5]
byid = {it['Id']: it for it in items}
img2 = Image.new('RGB', (760, 60 + 90 * 10), (245, 245, 245)); d2 = ImageDraw.Draw(img2)
d2.text((10, 10), '가장 비슷한 짝(밝기 구조 차이, 0=같은 그림, 0.40 미만이면 비슷한 그림으로 판정)', font=font, fill=(0, 0, 0))
def put(p, x, y):
    ic = Image.open(p).convert('RGBA'); ic = ic.resize((ic.width * 2, ic.height * 2), Image.NEAREST)
    bg = Image.new('RGBA', (72, 72), (255, 255, 255, 255)); bg.alpha_composite(ic, ((72 - ic.width) // 2, (72 - ic.height) // 2))
    img2.paste(bg.convert('RGB'), (x, y))
yy = 40
for a, b, c, s, m, ex in pairs:
    put(byid[a]['iconPath'], 10, yy); put(byid[b]['iconPath'], 100, yy)
    d2.text((190, yy + 25), '%s %s  ↔  %s %s   구조차 %.3f  색차 %.1f' % (a, byid[a]['newName'], b, byid[b]['newName'], s, c), font=font, fill=(0, 0, 0))
    yy += 90
for a, k, c, s, m, ex in used:
    put(byid[a]['iconPath'], 10, yy); put(old_icon('2026_KMS_v1.2.421', k.split(':')[1]), 100, yy)
    d2.text((190, yy + 25), '%s %s  ↔  게임 사용 %s   구조차 %.3f  색차 %.1f' % (a, byid[a]['newName'], k, s, c), font=font, fill=(0, 0, 0))
    yy += 90
img2.save(OUT + 'closest_pairs.png')
print('ok', len(items))
