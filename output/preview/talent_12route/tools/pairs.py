# 검사에서 걸린 짝 + 구조 차가 가장 작은 짝을 나란히 그려 눈으로 확인
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from old import icon as old_icon
from PIL import Image, ImageDraw, ImageFont
T = os.path.dirname(os.path.abspath(__file__)) + '/'
r = json.load(open(T + 'resolved.json')); c = json.load(open(T + 'check.json'))
by = {o['Id']: o for o in r['items']}
font = ImageFont.truetype('/System/Library/Fonts/AppleSDGothicNeo.ttc', 13)
P = [(a, b, s, h) for a, b, s, h in c['similar']] + [tuple(x) for x in c['minShape']]
U = [(a, k, s, h) for a, k, s, h in c['usedSimilar']]
rows = len(P) + len(U)
img = Image.new('RGB', (560, 90 * rows), (245, 245, 245)); d = ImageDraw.Draw(img)
def put(p, x, y):
    ic = Image.open(p).convert('RGBA'); ic = ic.resize((ic.width * 2, ic.height * 2), Image.NEAREST)
    bg = Image.new('RGBA', (72, 72), (255, 255, 255, 255)); bg.alpha_composite(ic, ((72 - ic.width) // 2, (72 - ic.height) // 2))
    img.paste(bg.convert('RGB'), (x, y))
y = 0
for a, b, s, h in P:
    put(by[a]['iconPath'], 5, y + 4); put(by[b]['iconPath'], 85, y + 4)
    d.text((170, y + 30), '%s %s ↔ %s %s  구조차 %.3f  dHash %d' % (a, by[a]['name'], b, by[b]['name'], s, h), font=font, fill=(0, 0, 0)); y += 90
for a, k, s, h in U:
    put(by[a]['iconPath'], 5, y + 4); put(old_icon('2026_KMS_v1.2.421', k), 85, y + 4)
    d.text((170, y + 30), '%s %s ↔ 게임 기존 %s  구조차 %.3f  dHash %d' % (a, by[a]['name'], k, s, h), font=font, fill=(120, 0, 0)); y += 90
img.save(T + '../hash_flagged_pairs.png'); print(rows)
