# 업로드 뒤 마무리 (메이커 결과 → 클립 JSON → 코드 속성 교체).
#   python3 finish.py sprites <결과>   : upload_sprites 출력 → sprite_res.json + clips.json
#   python3 finish.py clips <결과>     : upload_animationclips 출력 → clip_res.json + 코드 속성 값 교체 + uploaded.json 기록
# <결과> = 메이커 출력 텍스트를 저장한 파일(JSON 이든 "[Success] x -> RUID: y" 줄이든), 또는 "log:<명령 파일 이름 조각>"
#          (log: 이면 이 프로젝트 최근 대화 기록 jsonl 에서 maker_run_command 결과를 찾아 쓴다)
import sys, os, re, json, glob
H = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(H + '/../../../..')
CODE = {'BishopCombat': ROOT + '/RootDesk/MyDesk/Tower/BishopCombat.mlua', 'JobCombat': ROOT + '/RootDesk/MyDesk/Tower/JobCombat.mlua'}
UP = ROOT + '/Docs/Skills/V2/Orig/tools/uploaded.json'


def read_result(arg, key):
    if arg.startswith('log:'):
        frag = arg[4:]
        fs = sorted(glob.glob(os.path.expanduser('~/.claude/projects/-Users-seogeon-u-orbis-tower-rpg/**/*.jsonl'), recursive=True), key=os.path.getmtime, reverse=True)[:10]
        for f in fs:
            best = None
            for line in open(f, encoding='utf-8'):
                if frag in line and 'RUID' in line and key in line:
                    best = line
            if best:
                txt = best.replace('\\\\n', '\n').replace('\\n', '\n').replace('\\"', '"')
                break
        else:
            sys.exit('기록에서 결과를 못 찾음')
    else:
        txt = open(arg, encoding='utf-8').read()
    pairs = re.findall(r'\[Success\] (\S+) -> RUID: ([0-9a-f]{32})', txt)
    if not pairs:
        pairs = [(m[0], m[1]) for m in re.findall(r'"(?:FileName|Name|stem)"\s*:\s*"([^"]+)"[^{}]*?"RUID"\s*:\s*"([0-9a-f]{32})"', txt)]
    fails = re.findall(r'\[(?:Fail|Failed|Error)[^\n]*', txt)
    return pairs, fails


mode, arg = sys.argv[1], sys.argv[2]
plan = json.load(open(H + '/plan.json', encoding='utf-8'))
if mode == 'sprites':
    src = json.load(open(H + '/sprites.json'))
    pairs, fails = read_result(arg, 'sprites.json')
    if len(pairs) != len(src) or fails:
        sys.exit(f'결과 수 {len(pairs)} / 목록 {len(src)}, 실패 {fails[:3]} — 확인 필요')
    for k, (stem, _) in enumerate(pairs):
        if os.path.splitext(os.path.basename(src[k]['path']))[0] != stem:
            sys.exit(f'순서 불일치 {k}: {stem}')
    res = [r for _, r in pairs]
    json.dump(res, open(H + '/sprite_res.json', 'w'), indent=0)
    clips = [{'clipName': p['name'], 'clipDesc': f"{p['key']} 원본 {p['n']}프레임 (원본 delay·origin 피벗, 합계 {p['total']}ms) - {p['desc']}",
              'subCategory': 'skill',
              'sprites': [{'spriteRUID': res[f['i']], 'delay': f['delay'] / 1000, 'customOffset': {'x': 0, 'y': 0}} for f in p['frames']]} for p in plan]
    json.dump(clips, open(H + '/clips.json', 'w'), ensure_ascii=False, indent=1)
    print('clips.json', len(clips))
elif mode == 'clips':
    pairs, fails = read_result(arg, 'clips.json')
    by = dict(pairs)
    miss = [p['name'] for p in plan if p['name'] not in by]
    if miss:
        print('결과 없는 클립:', miss)
    json.dump(by, open(H + '/clip_res.json', 'w'), indent=1)
    # 코드 속성 값
    vals, dice = {}, {}
    for p in plan:
        r = by.get(p['name'])
        if not r:
            continue
        f, prop = p['prop'].split('.')
        m = re.match(r'(\w+)\[(\d+)\]', prop)
        if m:
            dice.setdefault((f, m.group(1)), {})[int(m.group(2))] = r
        else:
            vals[(f, prop)] = r
    for (f, prop), d in dice.items():
        if len(d) == 6:
            vals[(f, prop)] = '|'.join(d[e] for e in range(1, 7))
    for (f, prop), v in vals.items():
        path = CODE[f]
        s = open(path, encoding='utf-8').read()
        s2, n = re.subn(r'(property string ' + prop + r' = ")[^"]*(")', lambda mm: mm.group(1) + v + mm.group(2), s, count=1)
        if n != 1:
            print('속성 못 찾음', f, prop)
            continue
        open(path, 'w', encoding='utf-8').write(s2)
        print('교체', f, prop, '=', v)
    up = json.load(open(UP)) if os.path.exists(UP) else {}
    for p in plan:
        if by.get(p['name']):
            up[p['key'] if not p['name'].endswith(('_start', '_loop')) else p['key'] + ('#start' if p['name'].endswith('_start') else '#loop')] = by[p['name']]
    json.dump(up, open(UP, 'w'), ensure_ascii=False, indent=1)
    print('uploaded.json 기록', len(up))
