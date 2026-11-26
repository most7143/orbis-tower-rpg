# 스킬별 그림 노드 목록 + MSW RUID 대조 → resources.json / Resources.md
# 사용: python3 build_res.py   (skill_orig.json, tools/packs_cache.json, tools/uploaded.json, tools/cliprids_prev.txt 사용)
import os, re, csv, json, glob

ROOT = '/Users/seogeon-u/orbis-tower-rpg'
D = ROOT + '/Docs/Skills/V2/Orig'
items = json.load(open(D + '/skill_orig.json', encoding='utf-8'))
packs = json.load(open(D + '/tools/packs_cache.json', encoding='utf-8'))
uploaded = json.load(open(D + '/tools/uploaded.json', encoding='utf-8')) if os.path.exists(D + '/tools/uploaded.json') else {}

# 1) 예전 V2 작업에서 올린 원본 클립 (FxV2_<id>_<노드에서 / 뺀 것>)
prev = {}
for line in open(D + '/tools/cliprids_prev.txt', encoding='utf-8'):
    p = line.split()
    if len(p) == 2:
        prev[p[0]] = p[1]

# 2) 현재 표에서 쓰는 노드
fxsrc = {}
for r in csv.DictReader(open(ROOT + '/RootDesk/MyDesk/Data/SkillFxTable.csv', encoding='utf-8-sig')):
    m = re.match(r'^(\d+)/([\w/]+)', r['Src'] or '')
    if m and re.fullmatch(r'[0-9a-f]{32}', r['Clip'] or ''):
        fxsrc[(m.group(1), m.group(2))] = r['Clip']

# 3) 프로젝트 안에서 쓰는 RUID 전부 (표 + 코드)
used = {}
for f in glob.glob(ROOT + '/RootDesk/MyDesk/**/*.csv', recursive=True) + glob.glob(ROOT + '/RootDesk/MyDesk/**/*.mlua', recursive=True):
    if f.endswith('SkillOrigTable.csv'):
        continue
    for ru in set(re.findall(r'(?<![0-9a-f])[0-9a-f]{32}(?![0-9a-f])', open(f, encoding='utf-8', errors='ignore').read())):
        used.setdefault(ru, set()).add(os.path.basename(f))

icons = {}
for r in csv.DictReader(open(ROOT + '/RootDesk/MyDesk/Data/JobSkillTable.csv', encoding='utf-8-sig')):
    icons[r['SkillId']] = r['IconRUID']

res = []
seen = set()
for it in items:
    if not it.get('anims'):
        continue
    oid, img = it['OrigId'], it['img']
    pk = packs.get(f'{img}/{oid}') or {}
    groups = []
    numbers = [a for a in it['anims'] if a['node'].startswith(('number/', 'number2/'))]
    for a in it['anims']:
        if a['node'].startswith(('number/', 'number2/')):
            continue
        groups.append(a)
    for a in groups:
        node = a['node']
        key = (oid, node)
        dup = key in seen
        seen.add(key)
        real = [f for f in a['frames'] if f.get('png_exists')]
        if not real:
            continue  # 그림 없는(빈) 노드
        ent = {'SkillId': it['SkillId'], 'OrigId': oid, 'img': img, 'node': node, 'kind': a['kind'], 'frames': a['n'],
               'blankFrames': a['n'] - len(real), 'totalMs': a['totalMs'],
               'maxW': max(f['w'] for f in real), 'maxH': max(f['h'] for f in real),
               'origin0': [a['frames'][0].get('ox'), a['frames'][0].get('oy')] if a['frames'] else None,
               'z': a['frames'][0].get('z') if a['frames'] else None,
               'props': a['props'], 'dupOf': None, 'ruid': '', 'ruidType': '', 'source': '', 'status': '', 'used': ''}
        # 대조 순서: 이번에 올린 것 → 예전 V2 업로드 → 표 Src → 팩
        up = uploaded.get(f'{oid}:{node}')
        pv = prev.get(('FxV2_' + oid + '_' + node.replace('/', ''))[:50])
        pe = pk.get(node)
        if a['kind'] == 'icon':
            pe = pk.get(node)
            ir = icons.get(it['SkillId'], '')
            if node == 'icon' and ir:
                ent.update(ruid=ir, ruidType='sprite', source='JobSkillTable.IconRUID', status='있음')
            elif pe:
                ent.update(ruid=pe[0], ruidType=pe[1], source='MSW팩', status='있음')
            elif node == 'icon':
                ent.update(status='업로드 필요(아이콘)')
            else:
                ent.update(status='보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀)')
        elif up:
            ent.update(ruid=up, ruidType='animationclip' if a['kind'] == 'frames' else 'sprite', source='A단계 업로드(최신 원본)', status='있음')
        elif pv:
            ent.update(ruid=pv, ruidType='animationclip', source='V2 업로드(최신 원본)', status='있음')
        elif key in fxsrc:
            ent.update(ruid=fxsrc[key], ruidType='animationclip', source='SkillFxTable', status='있음')
        elif pe:
            same = (pe[2] == a['n']) or (a['kind'] == 'single')
            ent.update(ruid=pe[0], ruidType=pe[1], source='MSW팩' + ('' if same else f'(예전 판 {pe[2]}f)'),
                       status='있음' if same else '업로드 필요(팩 프레임 수 다름)')
        else:
            ent['status'] = '업로드 필요'
        if dup:
            ent['dupOf'] = '같은 원본 노드가 앞 스킬에 있음'
        if ent['ruid'] and ent['ruid'] in used:
            ent['used'] = ','.join(sorted(used[ent['ruid']]))
        res.append(ent)
    if numbers:
        nr = sum(1 for a in numbers for f in a['frames'] if f.get('png_exists'))
        res.append({'SkillId': it['SkillId'], 'OrigId': oid, 'img': img, 'node': 'number*/*', 'kind': 'number', 'frames': nr,
                    'blankFrames': 0, 'totalMs': 0, 'maxW': max(f['w'] for a in numbers for f in a['frames']),
                    'maxH': max(f['h'] for a in numbers for f in a['frames']), 'origin0': None, 'z': None, 'props': {},
                    'dupOf': None, 'ruid': '', 'ruidType': '', 'source': '',
                    'status': '보류(버프 아이콘 위 중첩 숫자 UI, 전투 연출 아님)', 'used': ''})

json.dump(res, open(D + '/resources.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

from collections import Counter
c = Counter(r['status'] for r in res)
print(len(res), c)

# Resources.md
job_of = {it['SkillId']: it['JobId'] for it in items}
name_of = {it['SkillId']: it['Name'] for it in items}
L = ['# 원본 스킬 그림 노드 목록 (A단계)', '',
     '자동 생성: `tools/build_res.py`. 기계용 목록은 `resources.json`.', '',
     '- 상태: **있음** = 쓸 수 있는 MSW RUID 있음 / **업로드 필요** = MSW에 없음 / **업로드 필요(팩 프레임 수 다름)** = MSW 팩은 예전 판이라 프레임 수가 최신 원본과 다름 / **보류** = 전투 연출이 아닌 UI 숫자',
     '- 출처: `A단계 업로드` (이번 단계에서 최신 원본으로 올림), `V2 업로드` (스킬 V2 때 최신 원본으로 올림), `SkillFxTable` (지금 표에서 쓰는 클립), `MSW팩` (MSW 저장소의 `skill/<img>/skill/<id>` 팩), `JobSkillTable.IconRUID`',
     '- 사용처: 그 RUID가 프로젝트 csv·mlua 어디에 이미 들어 있는지', '',
     '## 합계', '']
for k, v in c.most_common():
    L.append(f'- {k}: {v}')
L.append('')
for job in ('Hero', 'Bishop', 'NightLord', 'Bowmaster', 'Viper'):
    L += [f'## {job}', '', '| 스킬 | 원본 | 노드 | 프레임 | 합계ms | 최대 크기 | 상태 | RUID | 출처 | 사용처 |', '|---|---|---|---|---|---|---|---|---|---|']
    for r in res:
        if job_of.get(r['SkillId']) != job:
            continue
        L.append(f"| {r['SkillId']} {name_of[r['SkillId']]} | {r['OrigId']} | `{r['node']}` | {r['frames']}{'(+빈 '+str(r['blankFrames'])+')' if r['blankFrames'] else ''} | {r['totalMs']} | {r['maxW']}×{r['maxH']} | {r['status']}{' · 중복' if r['dupOf'] else ''} | {r['ruid']} | {r['source']} | {r['used']} |")
    L.append('')
L += ['## 영상(video) 노드 — 업로드 불가', '', '원본 XML 에 `screen/video`(길이만)로 들어 있고 추출 데이터에 영상 파일이 없다. 그림 클립으로 대신해야 한다.', '']
for it in items:
    scr = (it.get('otherNodes') or {}).get('screen')
    if isinstance(scr, dict) and 'video' in scr:
        L.append(f"- {it['SkillId']} {it['Name']} ({it['OrigId']}): screen/video")
L += ['', '## 원본 데이터가 없어 그림도 없는 스킬', '']
for it in items:
    if not it.get('anims'):
        L.append(f"- {it['SkillId']} {it['Name']} — {it['MatchWhy']}")
open(D + '/Resources.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
