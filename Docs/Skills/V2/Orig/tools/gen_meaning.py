# Field-Meaning.md 의 자동 생성 부분(스킬별 수치 뜻 + 사거리 요약)을 다시 만든다.
# 사용: python3 gen_meaning.py   (Field-Meaning.md 의 '<!-- 자동 생성 -->' 아래를 교체)
import re, json

D = '/Users/seogeon-u/orbis-tower-rpg/Docs/Skills/V2/Orig'
items = json.load(open(D + '/skill_orig.json', encoding='utf-8'))


def fmt(v):
    if isinstance(v, list):
        return f'({v[0]},{v[1]})'
    if isinstance(v, float):
        return f'{v:g}'
    return str(v)


L = ['<!-- 자동 생성 -->', '', '## 부록 A. 스킬별 수치 뜻 (설명 문장 #키 근거, 만렙 값)', '',
     '`_Strings/Skill.xml` 의 `h`(레벨 설명) 문장에 `#키`로 들어간 자리를 그대로 잘라 붙였다. 같은 x·y·u·v… 라도 스킬마다 뜻이 다르므로 이 표로 확인한다. 문장에 안 나오는 키는 "설명 없음".', '']
for it in items:
    if not it.get('commonMax'):
        continue
    h = ' / '.join(v for k, v in sorted((it.get('h') or {}).items()) if isinstance(v, str))
    h = h.replace('\\n', ' ').replace('&#xD;&#xA;', ' ')
    c = it['commonMax']
    rows = []
    used = set()
    for m in re.finditer(r'#(\w+)', h):
        k = m.group(1)
        if k in used or k == 'c':
            continue
        used.add(k)
        s = max(0, m.start() - 22)
        ctx = h[s:m.end() + 14].replace('|', '/').replace('#c', '').strip()
        rows.append(f'`{k}`={fmt(c.get(k, "?"))} «{ctx}»')
    extra = [k for k in c if k not in used and k not in ('maxLevel',) and not isinstance(c[k], dict)]
    L.append(f"- **{it['SkillId']} {it['Name']}** ({it['OrigId']} {it.get('OrigName')}): " + ('; '.join(rows) if rows else '설명 문장에 #키 없음'))
    if extra:
        L.append('  - 설명 없음: ' + ', '.join(f'`{k}`={fmt(c[k])}' for k in extra))
L += ['', '## 부록 B. 사거리 요약 (B단계 1·2·3칸 변환용)', '',
      '원본 그림·좌표는 **캐릭터가 왼쪽을 볼 때** 기준이다. `lt.x` 가 음수일수록 앞(공격 방향)으로 멀다. 앞 거리 = `-lt.x`, 뒤 거리 = `rb.x`, 위 = `-lt.y`, 아래 = `rb.y` (px, 100px = 1 월드 단위).', '',
      '| 스킬 | 원본 | lt | rb | 앞(px) | 뒤(px) | 위/아래(px) | range | mobCount | attackCount | ball |', '|---|---|---|---|---|---|---|---|---|---|---|']
for it in items:
    c = it.get('commonMax') or {}
    lt, rb = c.get('lt'), c.get('rb')
    has_ball = any(a['node'].startswith('ball') for a in it.get('anims', []))
    front = -lt[0] if isinstance(lt, list) else ''
    back = rb[0] if isinstance(rb, list) else ''
    ud = f'{-lt[1]}/{rb[1]}' if isinstance(lt, list) and isinstance(rb, list) else ''
    L.append(f"| {it['SkillId']} {it['Name']} | {it['OrigId']} | {fmt(lt) if lt else ''} | {fmt(rb) if rb else ''} | {front} | {back} | {ud} | {c.get('range', '')} | {c.get('mobCount', '')} | {c.get('attackCount', '')} | {'있음' if has_ball else ''} |")
p = D + '/Field-Meaning.md'
s = open(p, encoding='utf-8').read()
s = s.split('<!-- 자동 생성 -->')[0].rstrip() + '\n\n' + '\n'.join(L) + '\n'
open(p, 'w', encoding='utf-8').write(s)
print('ok')
