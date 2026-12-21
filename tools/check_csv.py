"""RootDesk 데이터 CSV 검사·정리 (2026-12-22)

Maker는 데이터를 .userdataset 옆의 같은 이름 CSV에서 읽고, 다시 저장할 때 CSV를 새로 쓴다.
이때 다음 두 경우에 글이 망가진다.
  1) 줄의 칸 수가 머리줄보다 많음(따옴표 없이 쉼표를 쓴 설명 등) → 넘친 칸을 버림
  2) 쉼표·따옴표·줄바꿈이 없는데 따옴표로 감싼 칸 → 따옴표를 글자로 읽고 따옴표 세 겹으로 다시 씀

사용:
  python3 tools/check_csv.py          검사만 (문제 있으면 종료 코드 1)
  python3 tools/check_csv.py --fix    불필요한 따옴표 정리 (칸 수 문제는 직접 고쳐야 함)
"""
import csv, glob, io, sys

FIX = '--fix' in sys.argv
bad = 0
for f in sorted(glob.glob('RootDesk/**/*.csv', recursive=True)):
    raw = open(f, 'rb').read()
    bom = raw[:3] == b'\xef\xbb\xbf'
    text = raw.decode('utf-8-sig')
    nl = '\r\n' if '\r\n' in text else '\n'
    rows = list(csv.reader(io.StringIO(text, newline='')))
    if not rows:
        continue
    n = len(rows[0])
    for i, r in enumerate(rows):
        if len(r) != n and any(c.strip() for c in r):
            bad += 1
            print(f'{f}:{i + 1} 칸 수 {len(r)} (머리줄 {n}) — 쉼표가 든 칸은 따옴표로 감싸야 함: {r[0]}')
    out = io.StringIO()
    csv.writer(out, lineterminator=nl).writerows(rows)
    if out.getvalue() != text:
        if FIX:
            open(f, 'w', encoding='utf-8-sig' if bom else 'utf-8', newline='').write(out.getvalue())
            print(f'{f}: 불필요한 따옴표 정리함')
        else:
            bad += 1
            print(f'{f}: 쉼표 없는 칸에 따옴표가 있음 (--fix 로 정리)')
print('CSV 문제 없음' if bad == 0 else f'CSV 문제 {bad}건')
sys.exit(1 if bad else 0)
