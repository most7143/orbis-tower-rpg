# 96칸 아이콘 표(길 12줄 × 칸 8개)와 구조 차가 작은 짝 20개 그림
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from resolve import feats, sim
from PIL import Image, ImageDraw, ImageFont
T = os.path.dirname(os.path.abspath(__file__)) + '/'
r = json.load(open(T + 'resolved.json')); sp = json.load(open(T + 'spec.json'))
by = {o['Id']: o for o in r['items']}
font = ImageFont.truetype('/System/Library/Fonts/AppleSDGothicNeo.ttc', 12)
bold = ImageFont.truetype('/System/Library/Fonts/AppleSDGothicNeo.ttc', 15)
def tile(p):
    ic = Image.open(p).convert('RGBA'); ic = ic.resize((ic.width * 2, ic.height * 2), Image.NEAREST)
    bg = Image.new('RGBA', (72, 72), (255, 255, 255, 255)); bg.alpha_composite(ic, ((72 - ic.width) // 2, (72 - ic.height) // 2)); return bg.convert('RGB')
W = 150
img = Image.new('RGB', (110 + W * 8, 120 * 12), (245, 245, 245)); d = ImageDraw.Draw(img)
for ri, ro in enumerate(sp['routes']):
    y = ri * 120
    d.text((6, y + 40), ro[5][0] + ('(새)' if ro[3] else ''), font=bold, fill=(0, 0, 160) if ro[3] else (0, 0, 0))
    its = sorted([i for i in sp['items'] if i['Route'] == ro[0]], key=lambda i: (i['Tier'], i['Col']))
    for k, it in enumerate(its):
        o = by['%s%d%d' % (it['Route'], it['Tier'], it['Col'])]
        x = 110 + k * W
        img.paste(tile(o['iconPath']), (x + 35, y + 6))
        d.text((x + 4, y + 82), '%d단 %s' % (it['Tier'], o['name'])[:13], font=font, fill=(160, 120, 0) if it['rule'] else (0, 0, 0))
        d.text((x + 4, y + 98), '%s %s' % (o['version'][:4], it['effectKey']), font=font, fill=(90, 90, 90))
img.save(T + '../icons_96.png')
F = {k: feats(o['iconPath']) for k, o in by.items()}
ks = list(F); P = []
for i in range(len(ks)):
    for j in range(i + 1, len(ks)):
        P.append((sim(F[ks[i]], F[ks[j]])[1], ks[i], ks[j]))
P.sort()
img = Image.new('RGB', (4 * 330, 5 * 90), (245, 245, 245)); d = ImageDraw.Draw(img)
for n, (s, a, b) in enumerate(P[:20]):
    x, y = (n % 4) * 330, (n // 4) * 90
    img.paste(tile(by[a]['iconPath']), (x + 4, y + 4)); img.paste(tile(by[b]['iconPath']), (x + 80, y + 4))
    d.text((x + 158, y + 20), by[a]['name'][:10], font=font, fill=(0, 0, 0)); d.text((x + 158, y + 36), by[b]['name'][:10], font=font, fill=(0, 0, 0))
    d.text((x + 158, y + 52), '구조차 %.3f' % s, font=font, fill=(150, 0, 0))
img.save(T + '../closest_pairs.png')
