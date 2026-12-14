# 빌드 돌파 원본 이펙트 업로드 준비 (2026-12-09).
#   python3 prepare.py  → sprites.json (메이커 upload_sprites 입력), plan.json (클립 구성·코드 속성 대응)
# 원본: orig_nodes.json (2026_KMS_v1.2.421 Skill/_root.xml 에서 뽑은 대상 스킬 노드), 그림: 2026_KMS_v1.2.421/_Resources
# 피벗 = (origin.x / 폭, 1 - origin.y / 높이). delay 0 은 100ms. 같은 그림·같은 피벗은 한 번만 올린다.
import json, os, struct
H = os.path.dirname(os.path.abspath(__file__))
RES = '/Volumes/P7/MapleStoryWorld/메이플데이터/2026_KMS_v1.2.421/_Resources/'
D = json.load(open(H + '/orig_nodes.json', encoding='utf-8'))

# (클립 이름, 원본 ID, 노드, 프레임 범위(None=전부), 코드 속성, 설명)
CLIPS = [
    ('FxO_2311012_effect0', '2311012', 'effect0', None, 'BishopCombat.GuardShowRUID', '디바인 프로텍션 시전(뒤층)'),
    ('FxO_2311012_repeat0', '2311012', 'repeat0', None, 'BishopCombat.GuardRepeatRUID', '디바인 프로텍션 유지 보호막(뒤층, 반복)'),
    ('FxO_2311001_affected', '2311001', 'affected', None, 'BishopCombat.MarkFxRUID', '디스펠 대상 표시 = 신성 낙인'),
    ('FxO_2321054_effect', '2321054', 'effect', None, 'BishopCombat.VengeanceRUID', '벤전스 오브 엔젤 시전(뒤층)'),
    ('FxO_400051003_ball_start', '400051003', 'shootobj/layerList/b1', (0, 8), 'JobCombat.EnergyOrbBallRUID', '에너지 오브 구체 생성(repeatIdx 8 앞)'),
    ('FxO_400051003_ball_loop', '400051003', 'shootobj/layerList/b1', (8, 16), 'JobCombat.EnergyOrbLoopRUID', '에너지 오브 구체 유지(repeatIdx 8부터 반복)'),
    ('FxO_400051003_hit_0', '400051003', 'hit/0', None, 'JobCombat.EnergyOrbHitRUID', '에너지 오브 타격'),
] + [
    (f'FxO_400051000_affected_{e}', '400051000', f'affected/{e}', None, f'JobCombat.LoadedDiceRUIDs[{e}]', f'로디드 다이스 고정 눈 {e}')
    for e in range(1, 7)
] + [
    ('FxO_3211005_summon_summoned', '3211005', 'summon/summoned', None, 'JobCombat.FreezerIntroRUID', '프리져 등장'),
    ('FxO_3211005_summon_stand', '3211005', 'summon/stand', None, 'JobCombat.FreezerLoopRUID', '프리져 대기(반복)'),
    ('FxO_3211005_summon_die', '3211005', 'summon/die', None, 'JobCombat.FreezerOutroRUID', '프리져 사라짐'),
    ('FxO_3211005_hit_0', '3211005', 'hit/0', None, 'JobCombat.FreezerHitRUID', '프리져 타격'),
    ('FxO_400030002_tile_0', '400030002', 'tile/0', None, 'JobCombat.RainTileRUID', '애로우 레인 영역(반복)'),
    ('FxO_400030002_hit_0', '400030002', 'hit/0', None, 'JobCombat.RainHitRUID', '애로우 레인 타격'),
    ('FxO_4121015_mob', '4121015', 'mob', None, 'JobCombat.ExposeMobRUID', '퍼지 에어리어 몬스터 표시 = 약점 노출 표시(반복)'),
]


def node(sid, path):
    t = D[sid]['tree']
    for p in path.split('/'):
        t = t[p]
    return t


def pngsize(p):
    with open(p, 'rb') as f:
        h = f.read(24)
    return struct.unpack('>II', h[16:24])


sprites, idx, plan = [], {}, []
for name, sid, path, rng, prop, desc in CLIPS:
    t = node(sid, path)
    keys = sorted([k for k in t if k.isdigit()], key=int)
    if rng:
        keys = keys[rng[0]:rng[1]]
    frames = []
    for k in keys:
        c = t[k]
        ol = c['_outlink']
        p = RES + ol + '.png'
        w, h = pngsize(p)
        o = c.get('origin', {'x': 0, 'y': 0})
        pv = {'x': round(o['x'] / w, 5), 'y': round(1 - o['y'] / h, 5)}
        d = abs(int(c.get('delay', 0) or 0)) or 100
        key = (p, pv['x'], pv['y'])
        if key not in idx:
            idx[key] = len(sprites)
            sprites.append({'path': p, 'subCategory': 'skill', 'filter': 0, 'wrapMode': 1,
                            'border': {'x': 0, 'y': 0, 'z': 0, 'w': 0}, 'pivot': pv})
        frames.append({'i': idx[key], 'delay': d, 'src': ol, 'w': w, 'h': h, 'ox': o['x'], 'oy': o['y']})
    plan.append({'name': name, 'key': f'{sid}:{path}', 'prop': prop, 'desc': desc, 'frames': frames,
                 'n': len(frames), 'total': sum(f['delay'] for f in frames)})
json.dump(sprites, open(H + '/sprites.json', 'w'), ensure_ascii=False, indent=1)
json.dump(plan, open(H + '/plan.json', 'w'), ensure_ascii=False, indent=1)
print('clips', len(plan), 'sprites', len(sprites))
for p in plan:
    print(' ', p['name'], p['n'], 'f', p['total'], 'ms ->', p['prop'])
