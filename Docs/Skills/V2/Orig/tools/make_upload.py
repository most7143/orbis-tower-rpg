# 업로드 준비/마무리.
#  python3 make_upload.py sprites <작업폴더> [배치당 최대 스프라이트=300]
#     resources.json 의 '업로드 필요' 노드 → <작업폴더>/b<N>_sprites.json, b<N>_plan.json
#  python3 make_upload.py clips <작업폴더> <N> <업로드결과.json>
#     → <작업폴더>/b<N>_clips.json (프레임 노드만), 단일 그림 노드는 바로 uploaded.json 에 기록
#  python3 make_upload.py record <작업폴더> <N> <클립결과.json>
#     → tools/uploaded.json 에 "<원본ID>:<노드>": RUID 기록
# 피벗: pivot_x = origin.x / w, pivot_y = 1 - origin.y / h (원본 origin 기준). 빈 프레임은 4×4 투명 그림.
import sys, os, json

ROOT = '/Users/seogeon-u/orbis-tower-rpg'
D = ROOT + '/Docs/Skills/V2/Orig'
UP = D + '/tools/uploaded.json'
BLANK = D + '/tools/blank4.png'


def frames_of(oid, node):
    items = json.load(open(D + '/skill_orig.json', encoding='utf-8'))
    for it in items:
        if it.get('OrigId') == oid:
            for a in it.get('anims', []):
                if a['node'] == node:
                    return a
    return None


def blank():
    if not os.path.exists(BLANK):
        from PIL import Image
        Image.new('RGBA', (4, 4), (0, 0, 0, 0)).save(BLANK)
    return BLANK


mode, work = sys.argv[1], sys.argv[2]
os.makedirs(work, exist_ok=True)
if mode == 'sprites':
    cap = int(sys.argv[3]) if len(sys.argv) > 3 else 300
    res = json.load(open(D + '/resources.json', encoding='utf-8'))
    done = json.load(open(UP)) if os.path.exists(UP) else {}
    need = [r for r in res if r['status'].startswith('업로드 필요') and not r['dupOf'] and f"{r['OrigId']}:{r['node']}" not in done]
    batches = [[]]
    cnt = 0
    for r in need:
        a = frames_of(r['OrigId'], r['node'])
        fr = []
        for f in a['frames']:
            if f.get('png_exists'):
                p = '/Volumes/P7/MapleStoryWorld/메이플데이터/2026_KMS_v1.2.421/_Resources/' + f['link'] + '.png'
                pv = {'x': round(f['ox'] / f['w'], 5) if f['w'] else 0.5, 'y': round(1 - f['oy'] / f['h'], 5) if f['h'] else 0.5}
            else:
                p = blank()
                pv = {'x': 0.5, 'y': 0.5}
            d = f.get('delay', 100)
            d = abs(d) if isinstance(d, (int, float)) and d != 0 else 100
            fr.append({'path': p, 'pivot': pv, 'delay': d})
        if cnt + len(fr) > cap and batches[-1]:
            batches.append([])
            cnt = 0
        batches[-1].append((r, a, fr))
        cnt += len(fr)
    for bi, b in enumerate(batches, 1):
        sprites, idx, plan = [], {}, []
        for r, a, fr in b:
            ids = []
            for f in fr:
                k = (f['path'], f['pivot']['x'], f['pivot']['y'])
                if k not in idx:
                    idx[k] = len(sprites)
                    sprites.append({'path': f['path'], 'subCategory': 'skill', 'filter': 0, 'wrapMode': 1,
                                    'border': {'x': 0, 'y': 0, 'z': 0, 'w': 0}, 'pivot': f['pivot']})
                ids.append({'i': idx[k], 'delay': f['delay']})
            plan.append({'key': f"{r['OrigId']}:{r['node']}", 'kind': r['kind'], 'name': ('FxO_' + r['OrigId'] + '_' + r['node'].replace('/', '_'))[:60],
                         'frames': ids, 'n': len(ids), 'total': sum(x['delay'] for x in ids)})
        json.dump(sprites, open(f'{work}/b{bi}_sprites.json', 'w'), ensure_ascii=False, indent=1)
        json.dump(plan, open(f'{work}/b{bi}_plan.json', 'w'), ensure_ascii=False, indent=1)
        print('batch', bi, 'nodes', len(plan), 'sprites', len(sprites))
elif mode == 'clips':
    n, rf = sys.argv[3], sys.argv[4]
    res = {r['i']: r for r in json.load(open(rf))}
    plan = json.load(open(f'{work}/b{n}_plan.json'))
    done = json.load(open(UP)) if os.path.exists(UP) else {}
    clips = []
    for p in plan:
        if p['kind'] in ('single', 'icon'):
            done[p['key']] = res[p['frames'][0]['i']]['RUID']
            continue
        clips.append({'clipName': p['name'], 'clipDesc': f"{p['key']} 원본 {p['n']}프레임 (원본 delay·origin 피벗, 합계 {p['total']}ms)", 'subCategory': 'skill',
                      'sprites': [{'spriteRUID': res[f['i']]['RUID'], 'delay': f['delay'] / 1000, 'customOffset': {'x': 0, 'y': 0}} for f in p['frames']]})
    json.dump(clips, open(f'{work}/b{n}_clips.json', 'w'), ensure_ascii=False, indent=1)
    json.dump(done, open(UP, 'w'), ensure_ascii=False, indent=1)
    print('clips', len(clips))
elif mode == 'record':
    n, rf = sys.argv[3], sys.argv[4]
    res = json.load(open(rf))
    plan = [p for p in json.load(open(f'{work}/b{n}_plan.json')) if p['kind'] not in ('single', 'icon')]
    done = json.load(open(UP)) if os.path.exists(UP) else {}
    byname = {}
    for r in res:
        nm = r.get('stem') or r.get('Name') or r.get('clipName')
        byname[nm] = r.get('RUID') or r.get('ruid')
    for i, p in enumerate(plan):
        ru = byname.get(p['name']) or (res[i].get('RUID') if i < len(res) else None)
        if ru:
            done[p['key']] = ru
    json.dump(done, open(UP, 'w'), ensure_ascii=False, indent=1)
    print('recorded', len(done))
