# 사용: python3 getres2.py <명령에 들어 있는 파일 이름 조각> <저장 json>
# 이 대화(하위 담당) 기록 jsonl 에서 maker_run_command 결과 "[Success] i -> RUID: x" 를 꺼내 [{"i":..,"RUID":..}] 로 저장
import sys, json, glob, os, re
key, out = sys.argv[1], sys.argv[2]
fs = sorted(glob.glob(os.path.expanduser('~/.claude/projects/-Users-seogeon-u-orbis-tower-rpg/**/*.jsonl'), recursive=True), key=os.path.getmtime, reverse=True)[:6]
for f in fs:
    best = None
    for line in open(f, encoding='utf-8'):
        if key not in line or 'RUID:' not in line:
            continue
        for m in re.finditer(r'\{\\*"command\\*":\\*"(upload_[a-z]+) [^}]*?' + re.escape(key) + r'.*?\\*"status\\*":\\*"ok\\*"\}', line):
            best = m.group(0)
    if best:
        best = best.replace('\\\\n', '\n').replace('\\n', '\n')
        pairs = re.findall(r'\[Success\] (\S+) -> RUID: ([0-9a-f]{32})', best)
        rows = [{'i': k, 'stem': a, 'RUID': b} for k, (a, b) in enumerate(pairs)]
        # 출력 숫자는 파일 이름이라 순서로 번호를 매기고, 스프라이트 목록 파일 이름과 맞는지 확인
        if len(sys.argv) > 3:
            src = json.load(open(sys.argv[3]))
            bad = [k for k, r in enumerate(rows) if k >= len(src) or os.path.splitext(os.path.basename(src[k]['path']))[0] != r['stem']]
            print('순서 불일치', len(bad), bad[:5], '목록', len(src))
        fails = re.findall(r'\[(?:Fail|Failed|Error)[^\n]*', best)
        json.dump(rows, open(out, 'w'), indent=0)
        print(out, len(rows), 'fail', len(fails), fails[:3], f)
        sys.exit()
print('못 찾음')
