# 후보 훑어보기: python3 browse.py out.png job:110,111 item:물약,주문서 name:파워
# 스킬은 가장 옛 판 아이콘, 게임 금지 id·412 제외. 그림 아래 [격] 이름 판
import sys, os, pickle
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from grade import skill_grade
from lib import exclusions
from PIL import Image, ImageDraw, ImageFont
T = os.path.dirname(os.path.abspath(__file__)) + '/'
allv = pickle.load(open(T + 'allv.pkl', 'rb')); items = pickle.load(open(T + 'items.pkl', 'rb'))
ids, names = exclusions()
O = ['2003_KMS_v1.21', '2009_KMS_v2.84', '2010_KMS_v2.114', '2012_KMS_v2.160']
first = {}
for v in O:
    for i, r in allv[v].items():
        if i not in first and r[3]: first[i] = (v, r)
out = []
for arg in sys.argv[2:]:
    k, val = arg.split(':', 1)
    if k == 'job':
        js = set(int(x) for x in val.split(','))
        for i, (v, r) in sorted(first.items()):
            if int(i) // 10000 in js and i not in ids and int(i) // 10000 != 412 and r[0] not in names:
                out.append(('S' + i, r[0], v[:4], skill_grade(i)[0], r[3]))
    elif k == 'name':
        for w in val.split(','):
            for i, (v, r) in sorted(first.items()):
                if w in r[0] and i not in ids and int(i) // 10000 != 412: out.append(('S' + i, r[0], v[:4], skill_grade(i)[0], r[3]))
    elif k == 'item':
        for w in val.split(','):
            for i, x in sorted(items.items(), key=lambda t: int(t[0])):
                if w in x[1] and x[1] not in names: out.append(('I' + i, x[1], x[0][:4], 0, x[3]))
    elif k == 'iid':
        for i in val.split(','):
            x = items[i]; out.append(('I' + i, x[1], x[0][:4], 0, x[3]))
seen = set(); o2 = []
for o in out:
    if o[0] not in seen: seen.add(o[0]); o2.append(o)
out = o2[:int(os.environ.get('MAX', 120))]
C = 10; W = 150
font = ImageFont.truetype('/System/Library/Fonts/AppleSDGothicNeo.ttc', 12)
img = Image.new('RGB', (C * W, ((len(out) + C - 1) // C) * 110 + 5), (245, 245, 245)); d = ImageDraw.Draw(img)
for n, (k, nm, v, g, p) in enumerate(out):
    x, y = (n % C) * W, (n // C) * 110
    ic = Image.open(p).convert('RGBA'); ic = ic.resize((ic.width * 2, ic.height * 2), Image.NEAREST)
    bg = Image.new('RGBA', (72, 72), (255, 255, 255, 255)); bg.alpha_composite(ic, ((72 - ic.width) // 2, (72 - ic.height) // 2))
    img.paste(bg.convert('RGB'), (x + 39, y + 2))
    d.text((x + 3, y + 76), ('[%d] ' % g if g else '') + nm[:11], font=font, fill=(0, 0, 0))
    d.text((x + 3, y + 91), '%s %s' % (k, v), font=font, fill=(110, 110, 110))
img.save(sys.argv[1]); print(len(out))
