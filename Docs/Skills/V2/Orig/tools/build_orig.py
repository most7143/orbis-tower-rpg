# 대상 5직업 스킬의 원본 데이터를 skill_orig.json / SkillOrigTable.csv 로 만든다.
# 사용: python3 build_orig.py <all.pickle>
# all.pickle 은 dump_all.py 결과.
import sys, os, re, csv, json, math, pickle, struct

ROOT = '/Users/seogeon-u/orbis-tower-rpg'
RES = '/Volumes/P7/MapleStoryWorld/메이플데이터/2026_KMS_v1.2.421/_Resources/'
STR = '/Volumes/P7/MapleStoryWorld/메이플데이터/2026_KMS_v1.2.421/_Strings/Skill.xml'
OUT_JSON = ROOT + '/Docs/Skills/V2/Orig/skill_orig.json'
OUT_CSV = ROOT + '/RootDesk/MyDesk/Data/SkillOrigTable.csv'
JOBS = ('Hero', 'Bishop', 'NightLord', 'Bowmaster', 'Viper')

# OriginalId 가 비어 있는 스킬: (원본 ID, 매칭 종류, 근거)
MANUAL = {
    'H03': ('1111003', '근사', '패닉은 현재 데이터에 이름·노드 모두 없음(삭제). 예전 히어로 3차 디버프 공격 자리(1111003)는 지금 스카링 소드(적에게 디버프) — 같은 3차 디버프 계열이라 근사로 둠'),
    'H04': ('1111003', '근사', '코마(1111005)는 _Strings 에만 이름이 있고 스킬 XML 데이터가 없음. 같은 3차 디버프 계열 스카링 소드를 근사로 둠'),
    'H05': ('1120010', '이름일치', '_Strings 이름 일치(히어로 4차 패시브)'),
    'H11': ('1121053', '이름일치', '_Strings 이름 일치(히어로 하이퍼 버프)'),
    'B07': ('2321001', '이름일치', '_Strings 이름 일치(비숍 4차, 2121001/2221001 은 다른 마법사)'),
    'B09': ('2320004', '이름일치', '_Strings 이름 일치. 2321004 는 XML 없음, 2320004 가 비숍 인피니티(패시브형)'),
    'B11': ('2321005', '이름일치', '_Strings 이름 일치'),
    'N02': ('21101005', '근사', '드레인(4101005)은 _Strings 에만 있고 XML 데이터 없음. 같은 이름의 아란 드레인 21101005 를 근사로 둠(직업 다름)'),
    'N09': ('4001003', '이름일치', '_Strings 이름 일치(도적 1차)'),
    'N11': ('4121054', '이름일치', '_Strings 이름 일치(나이트로드 하이퍼)'),
    'N12': ('400041059', '이름일치', '래피드 스로우 400041059(키다운 본체). 400041060 은 이어지는 추가 공격'),
    'N13': ('400041008', '이름일치', '쉐도우 스피어 400041008(action 있는 본체). 400041019/400041094 는 창 공격 부속'),
    'A02': ('80004000', '이름일치', '애로우 봄은 800040.img 특수 스킬로만 남음(ball 있음). 예전 보우마스터 애로우 봄 자리 3101005 는 지금 바람의 시(A20)'),
    'A03': ('', '원본없음', '인플레임: _Strings·XML 모두 없음(삭제 스킬). 대체할 보우마스터 화염 스킬이 지금 데이터에 없음'),
    'A07': ('3221014', '이름일치', '애로우 일루전은 지금 신궁(322.img) 스킬로 남음(보우마스터 아님)'),
    'A09': ('3120007', '표기차이', '일루전 스탭(3120007, 보우마스터 4차) — 표기만 다름'),
    'A11': ('3110012', '표기차이', '컨센트레이션(3110012, 보우마스터 3차) — 표기만 다름'),
    'A13': ('400031000', '이름일치', '_Strings 이름 일치(5차)'),
    'V02': ('5111002', '근사', '백스핀 블로우(5101002)는 _Strings 에만 있고 XML 없음. 같은 발차기 근접 공격 터닝 킥 5111002 를 근사로 둠'),
    'V04': ('400051011', '이름일치', '에너지 버스트 400051011(바이퍼 5차)'),
    'V05': ('', '원본없음', '트랜스폼(5111005)·스트라이커 트랜스폼(15111002) 모두 _Strings 에만 있고 스킬 XML 데이터 없음'),
    'V06': ('', '원본없음', '드래곤 스트라이크(5121001/5121019)는 _Strings 에만 있고 XML 데이터 없음'),
    'V07': ('151120009', '근사', '데몰리션은 지금 아델 패시브 151120009 로만 남음(바이퍼 데몰리션 5121004 XML 없음)'),
    'V08': ('5121010', '이름일치', '_Strings 이름 일치'),
    'V09': ('5221054', '이름일치', '언위어링 넥타는 캡틴(522.img) 하이퍼 버프'),
    'V11': ('5120014', '표기차이', '가드 크러쉬(5120014, 바이퍼 4차 패시브)'),
}

ANIM_SKIP = {'info', 'common', 'PVPcommon', 'action', 'req', 'level', 'psd', 'psdSkill'}


def pngsize(p):
    try:
        with open(p, 'rb') as f:
            h = f.read(24)
        return struct.unpack('>II', h[16:24])
    except Exception:
        return None


def evalf(v, x):
    """원본 공식(x=레벨) 계산. u()=올림, d()=내림."""
    if isinstance(v, (int, float)):
        return v
    if not isinstance(v, str):
        return None
    s = v.strip()
    if s == '':
        return None
    e = s.replace('u(', 'ceil(').replace('d(', 'floor(')
    e = re.sub(r'(?<![a-z])x', '(X)', e)
    if re.search(r'[^0-9X()+\-*/.\s,ceilflormaxnsqrtpwbg]', e):
        return s
    try:
        r = eval(e, {'__builtins__': {}}, {'X': x, 'ceil': math.ceil, 'floor': math.floor, 'max': max, 'min': min,
                                           'log': math.log, 'sqrt': math.sqrt, 'pow': pow, 'abs': abs})
        if isinstance(r, float) and r.is_integer():
            r = int(r)
        return r
    except Exception:
        return s


def resolve_uol(tree, path, target):
    parts = path.split('/')[:-1]
    for t in target.split('/'):
        if t == '..':
            parts = parts[:-1]
        elif t:
            parts.append(t)
    n = tree
    for p in parts:
        if not isinstance(n, dict) or p not in n:
            return None, '/'.join(parts)
        n = n[p]
    return n, '/'.join(parts)


def canvas_info(c, img, sid, path):
    link = c.get('_outlink')
    png = (RES + link + '.png') if link else None
    w, h = c.get('_w', 0), c.get('_h', 0)
    exists = bool(png and os.path.exists(png))
    if exists and (w <= 1 or h <= 1):
        sz = pngsize(png)
        if sz:
            w, h = sz
    o = c.get('origin') or {'x': 0, 'y': 0}
    d = {'w': w, 'h': h, 'ox': o['x'], 'oy': o['y']}
    for k, v in c.items():
        if k in ('_t', '_w', '_h', 'origin', '_outlink'):
            continue
        if isinstance(v, dict) and v.get('_t') == 'vec':
            d[k] = [v['x'], v['y']]
        elif isinstance(v, dict):
            d[k] = '(하위노드)'
        else:
            d[k] = v
    d['link'] = link or ''
    d['png_exists'] = exists
    return d


def is_frame_seq(n):
    return isinstance(n, dict) and any(k.isdigit() and isinstance(v, dict) and v.get('_t') in ('canvas', 'uol') for k, v in n.items())


def walk_anims(tree, img, sid):
    """그림 노드(프레임 묶음 또는 단일 canvas)를 모두 찾는다."""
    out = []

    def rec(n, path):
        if not isinstance(n, dict):
            return
        if is_frame_seq(n):
            frames = []
            for k in sorted([k for k in n if k.isdigit()], key=int):
                v = n[k]
                fpath = path + '/' + k
                if isinstance(v, dict) and v.get('_t') == 'uol':
                    tgt, tp = resolve_uol(tree, fpath, v['target'])
                    if isinstance(tgt, dict) and tgt.get('_t') == 'canvas':
                        fi = canvas_info(tgt, img, sid, tp)
                        fi['uol'] = tp
                        frames.append(fi)
                    else:
                        frames.append({'uol': tp, 'missing': True})
                elif isinstance(v, dict) and v.get('_t') == 'canvas':
                    frames.append(canvas_info(v, img, sid, fpath))
            props = {}
            for k, v in n.items():
                if k.isdigit():
                    continue
                if isinstance(v, dict) and v.get('_t') == 'vec':
                    props[k] = [v['x'], v['y']]
                elif isinstance(v, dict):
                    continue
                else:
                    props[k] = v
            out.append({'node': path, 'kind': 'frames', 'n': len(frames), 'props': props, 'frames': frames,
                        'totalMs': sum(abs(f.get('delay', 0) or 0) for f in frames if isinstance(f.get('delay', 0), (int, float)))})
            # 프레임 묶음 아래에 다른 하위 노드(예: hit/0 안의 묶음)가 있으면 계속
            for k, v in n.items():
                if not k.isdigit() and isinstance(v, dict) and v.get('_t') not in ('canvas', 'vec', 'uol'):
                    rec(v, path + '/' + k)
            return
        for k, v in n.items():
            p = (path + '/' + k) if path else k
            if isinstance(v, dict) and v.get('_t') == 'canvas':
                if path == '' and k.startswith('icon'):
                    out.append({'node': p, 'kind': 'icon', 'n': 1, 'frames': [canvas_info(v, img, sid, p)], 'props': {}, 'totalMs': 0})
                else:
                    out.append({'node': p, 'kind': 'single', 'n': 1, 'frames': [canvas_info(v, img, sid, p)], 'props': {}, 'totalMs': 0})
            elif isinstance(v, dict) and v.get('_t') not in ('vec', 'uol'):
                if path == '' and k in ANIM_SKIP:
                    continue
                rec(v, p)

    rec(tree, '')
    return out


def plain(n):
    """트리를 JSON 친화적으로(프레임 canvas 는 요약)."""
    if isinstance(n, dict):
        t = n.get('_t')
        if t == 'vec':
            return [n['x'], n['y']]
        if t == 'canvas':
            return '(canvas)'
        if t == 'uol':
            return '(uol ' + n['target'] + ')'
        return {k: plain(v) for k, v in n.items() if k != '_t'}
    return n


def strings():
    S = open(STR, encoding='utf-8').read()
    out = {}
    for m in re.finditer(r'<entry id="(\d+)"([^>]*)/>', S):
        attrs = dict(re.findall(r'(\w+)="([^"]*)"', m.group(2)))
        out[m.group(1)] = attrs
    return out


def main(pk):
    data = pickle.load(open(pk, 'rb'))
    strs = strings()
    rows = list(csv.DictReader(open(ROOT + '/RootDesk/MyDesk/Data/JobSkillTable.csv', encoding='utf-8-sig')))
    targets = [r for r in rows if r['JobId'] in JOBS]
    items = []
    for r in targets:
        sid = r['SkillId']
        oid = (r['OriginalId'] or '').strip()
        match, why = '', ''
        if sid in MANUAL and not oid:
            oid, match, why = MANUAL[sid]
        elif oid:
            e = data.get(oid)
            if e is None:
                match, why = 'XML없음', 'OriginalId 가 스킬 XML 에 없음'
            else:
                on = (e['name'] or strs.get(oid, {}).get('name', '')).replace(' ', '')
                rn = r['Name'].replace(' ', '').replace('VI', '')
                if on == r['Name'].replace(' ', '') or rn in on or on in rn:
                    match, why = '일치', 'JobSkillTable OriginalId'
                else:
                    match, why = '이름다름', f'JobSkillTable OriginalId (원본 이름 {e["name"]})'
        e = data.get(oid) if oid else None
        it = {'SkillId': sid, 'JobId': r['JobId'], 'Name': r['Name'], 'Kind': r['Kind'], 'OrigId': oid,
              'Match': match, 'MatchWhy': why}
        if e:
            tree = e['tree']
            st = strs.get(oid, {})
            common = tree.get('common') or {}
            maxlv = common.get('maxLevel')
            if not isinstance(maxlv, int):
                lv = tree.get('level') or {}
                maxlv = max([int(k) for k in lv if k.isdigit()] or [0]) or None
            calc = {}
            raw = {}
            for k, v in common.items():
                if isinstance(v, dict) and v.get('_t') == 'vec':
                    calc[k] = [v['x'], v['y']]
                    raw[k] = [v['x'], v['y']]
                elif isinstance(v, dict):
                    calc[k] = plain(v)
                    raw[k] = plain(v)
                else:
                    raw[k] = v
                    calc[k] = evalf(v, maxlv or 1)
            if not common and isinstance(tree.get('level'), dict) and maxlv:
                lvn = tree['level'].get(str(maxlv)) or {}
                for k, v in lvn.items():
                    if isinstance(v, dict) and v.get('_t') == 'vec':
                        calc[k] = [v['x'], v['y']]
                    elif not isinstance(v, dict):
                        calc[k] = v
                raw['_from'] = f'level/{maxlv}'
            anims = walk_anims(tree, e['img'], oid)
            it.update({
                'OrigName': e['name'], 'img': e['img'], 'desc': e['desc'] or st.get('desc', ''),
                'h': {k: v for k, v in st.items() if k.startswith('h') or k in ('pdesc', 'ph')},
                'maxLevel': maxlv, 'info': plain(tree.get('info') or {}), 'action': plain(tree.get('action') or {}),
                'commonRaw': raw, 'commonMax': calc, 'PVPcommon': plain(tree.get('PVPcommon') or {}),
                'otherNodes': {k: plain(v) for k, v in tree.items() if k not in ('info', 'common', 'PVPcommon', 'action', 'level')
                               and not (isinstance(v, dict) and v.get('_t') == 'canvas')
                               and not any(a['node'] == k or a['node'].startswith(k + '/') for a in anims)},
                'anims': anims,
            })
        items.append(it)
    os.makedirs(os.path.dirname(OUT_JSON), exist_ok=True)
    json.dump(items, open(OUT_JSON, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    write_csv(items)
    print('skills', len(items), 'with data', sum(1 for i in items if 'anims' in i))


def g(c, k):
    v = c.get(k)
    if v is None:
        return ''
    if isinstance(v, list):
        return f'{v[0]};{v[1]}'
    if isinstance(v, dict):
        return json.dumps(v, ensure_ascii=False).replace(',', ';')
    return str(v)


COLS = ['SkillId', 'JobId', 'Name', 'OrigId', 'Match', 'OrigName', 'MaxLevel', 'Action', 'InfoType',
        'HasBall', 'BallFrames', 'BallDelayMs', 'BallOriginX', 'BallOriginY', 'BallW', 'BallH',
        'EffectNodes', 'HitNodes', 'AffectedNodes', 'OtherAnimNodes',
        'RangeLt', 'RangeRb', 'Range2Lt', 'Range2Rb', 'MobCount', 'AttackCount', 'BulletCount', 'Damage', 'FixDamage',
        'Time', 'Cooltime', 'Mp', 'Hp', 'BulletSpeed', 'BulletConsume', 'Prop', 'SubProp', 'SubTime', 'DotDamage', 'DotTime', 'DotInterval',
        'Force', 'X', 'Y', 'Z', 'W', 'U', 'V', 'S', 'Q',
        'Range', 'Speed', 'BulletSpeed2', 'AttackDelay', 'BallDelay', 'BallProps', 'ShootObj', 'HitProps',
        'Tremble', 'MultiAttackMs', 'EffectFlash', 'ScreenVideo', 'InfoFlags', 'CommonOther']
MAIN_KEYS = {'maxLevel', 'lt', 'rb', 'lt2', 'rb2', 'mobCount', 'attackCount', 'bulletCount', 'damage', 'fixdamage', 'time', 'cooltime',
             'mpCon', 'hpCon', 'bulletSpeed', 'bulletConsume', 'prop', 'subProp', 'subTime', 'dot', 'dotTime', 'dotInterval',
             'forceCon', 'x', 'y', 'z', 'w', 'u', 'v', 's', 'q', 'range', 'speed', 'attackDelay', 'ballDelay'}


def kv(d):
    return ';'.join(f'{k}={v[0]}:{v[1]}' if isinstance(v, list) else f'{k}={v}' for k, v in d.items())


def shoot(it):
    o = it.get('otherNodes', {}).get('shootobj')
    if not o:
        for a in it.get('anims', []):
            if a['node'].startswith('shootobj'):
                return 'layer:' + a['node'].split('/')[-1]
        return ''
    return json.dumps(o, ensure_ascii=False).replace(',', ';')[:300]


def hitp(an):
    return ' | '.join(f"{a['node']}:{kv(a['props'])}" for a in an if a['node'].startswith('hit') and a['props'])


def tremble(it):
    o = it.get('otherNodes', {})
    t = []
    if isinstance(o.get('trembleEffect'), dict):
        t.append(o['trembleEffect'])
    if isinstance(o.get('trembleEffectList'), dict):
        t += [v for k, v in sorted(o['trembleEffectList'].items()) if isinstance(v, dict)]
    return '|'.join(f"force{x.get('force')}:time{x.get('time')}:delay{x.get('delay', 0)}:red{x.get('reduction')}" for x in t)


def multi(it):
    m = it.get('otherNodes', {}).get('multiAttackInfo')
    if not isinstance(m, dict):
        return ''
    return '|'.join(str(v.get('attackTime')) for k, v in sorted(m.items(), key=lambda kv: int(kv[0]) if kv[0].isdigit() else 999) if isinstance(v, dict))


def write_csv(items):
    with open(OUT_CSV, 'w', encoding='utf-8-sig', newline='') as f:
        wr = csv.writer(f, lineterminator='\n')
        wr.writerow(COLS)
        for it in items:
            c = it.get('commonMax', {})
            an = it.get('anims', [])
            ball = next((a for a in an if a['node'] in ('ball', 'ball/0') or a['node'].startswith('ball')), None)
            bf = ball['frames'][0] if ball and ball['frames'] else {}

            def nodes(pred):
                return '|'.join(f"{a['node']}:{a['n']}" for a in an if pred(a['node']) and a['kind'] != 'icon')
            eff = nodes(lambda n: re.match(r'^effect\d*(/|$)', n))
            hit = nodes(lambda n: n.startswith('hit'))
            aff = nodes(lambda n: n.startswith('affected'))
            oth = nodes(lambda n: not (re.match(r'^effect\d*(/|$)', n) or n.startswith('hit') or n.startswith('affected') or n.startswith('ball')))
            act = it.get('action', {})
            acts = '|'.join(str(v) for k, v in sorted(act.items(), key=lambda kv: (len(kv[0]), kv[0])) if not isinstance(v, dict)) if isinstance(act, dict) else ''
            other = ';'.join(f'{k}={g(c, k)}' for k in c if k not in MAIN_KEYS)
            wr.writerow([it['SkillId'], it['JobId'], it['Name'], it['OrigId'], it['Match'], it.get('OrigName', ''), it.get('maxLevel') or '',
                         acts, (it.get('info') or {}).get('type', '') if isinstance(it.get('info'), dict) else '',
                         1 if ball else 0, ball['n'] if ball else '', bf.get('delay', '') if ball else '',
                         bf.get('ox', '') if ball else '', bf.get('oy', '') if ball else '', bf.get('w', '') if ball else '', bf.get('h', '') if ball else '',
                         eff, hit, aff, oth,
                         g(c, 'lt'), g(c, 'rb'), g(c, 'lt2'), g(c, 'rb2'), g(c, 'mobCount'), g(c, 'attackCount'), g(c, 'bulletCount'), g(c, 'damage'), g(c, 'fixdamage'),
                         g(c, 'time'), g(c, 'cooltime'), g(c, 'mpCon'), g(c, 'hpCon'), g(c, 'bulletSpeed'), g(c, 'bulletConsume'), g(c, 'prop'), g(c, 'subProp'), g(c, 'subTime'),
                         g(c, 'dot'), g(c, 'dotTime'), g(c, 'dotInterval'), g(c, 'forceCon'),
                         g(c, 'x'), g(c, 'y'), g(c, 'z'), g(c, 'w'), g(c, 'u'), g(c, 'v'), g(c, 's'), g(c, 'q'),
                         g(c, 'range'), g(c, 'speed'), g(c, 'bulletSpeed'), g(c, 'attackDelay'),
                         '|'.join(f'{k}={g(c, k)}' for k in sorted(c) if k.startswith('ballDelay')),
                         kv(ball['props']) if ball else '', shoot(it), hitp(an), tremble(it), multi(it),
                         1 if 'effectFlash' in it.get('otherNodes', {}) else '', 1 if 'screen' in it.get('otherNodes', {}) and 'video' in json.dumps(it['otherNodes'].get('screen')) else '',
                         ';'.join(f'{k}={v}' for k, v in (it.get('info') or {}).items() if k != 'type' and not isinstance(v, dict)) if isinstance(it.get('info'), dict) else '',
                         other])


if __name__ == '__main__':
    main(sys.argv[1])
