# 버전별 스킬 이름·아이콘 색인(allv.pkl) 만들기. 처음 한 번 실행.
import sys, pickle, os
D = os.path.dirname(os.path.abspath(__file__)) + '/'
sys.path.insert(0, D)
from old import VERS, load, icon
allv = {}
for v in VERS:
    sk = load(v)
    allv[v] = {i: (nm, d, h, icon(v, i)) for i, (nm, d, h) in sk.items() if icon(v, i)}
    print(v, len(allv[v]))
pickle.dump(allv, open(D + 'allv.pkl', 'wb'))
