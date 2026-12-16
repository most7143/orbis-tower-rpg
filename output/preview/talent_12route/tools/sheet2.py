# 2차 초안 96칸 아이콘 표 + 가장 닮은 20짝 + 검사에 걸린 짝 그림
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from old import icon as old_icon
from PIL import Image, ImageDraw, ImageFont
T = os.path.dirname(os.path.abspath(__file__)) + '/'
r = json.load(open(T + 'resolved2.json')); c = json.load(open(T + 'check2.json')); sp = json.load(open(T + 'spec.json'))
by = {o['Id']: o for o in r}
f = ImageFont.truetype('/System/Library/Fonts/AppleSDGothicNeo.ttc', 12); fb = ImageFont.truetype('/System/Library/Fonts/AppleSDGothicNeo.ttc', 15)
def tile(p):
    ic = Image.open(p).convert('RGBA'); ic = ic.resize((ic.width * 2, ic.height * 2), Image.NEAREST)
    bg = Image.new('RGBA', (72, 72), (255, 255, 255, 255)); bg.alpha_composite(ic, ((72 - ic.width) // 2, (72 - ic.height) // 2)); return bg.convert('RGB')
W = 150; img = Image.new('RGB', (110 + W * 8, 130 * 12), (245, 245, 245)); d = ImageDraw.Draw(img)
for ri, ro in enumerate(sp['routes']):
    y = ri * 130
    d.text((6, y + 40), ro[5][0] + ('(새)' if ro[3] else ''), font=fb, fill=(0, 0, 160) if ro[3] else (0, 0, 0))
    for k, o in enumerate([o for o in r if o['Route'] == ro[0]]):
        x = 110 + k * W; img.paste(tile(o['iconPath']), (x + 35, y + 6))
        d.text((x + 4, y + 82), '%d단 %s' % (o['Tier'], o['newName']), font=f, fill=(0, 0, 0))
        d.text((x + 4, y + 97), '%s %s' % (o['version'][:4], o['iconSource'][:9]), font=f, fill=(90, 90, 90))
        d.text((x + 4, y + 112), '격%d %s' % (o['grade'], o['iconKind']), font=f, fill=(0, 120, 0) if o['grade'] == o['Tier'] else (200, 0, 0))
img.save(T + '../icons_96.png')
def pairs(lst, path, used=False):
    img = Image.new('RGB', (4 * 330, ((len(lst) + 3) // 4) * 90 + 5), (245, 245, 245)); d = ImageDraw.Draw(img)
    for n, x_ in enumerate(lst):
        a, b, s, h = x_[:4]; x, y = (n % 4) * 330, (n // 4) * 90
        img.paste(tile(by[a]['iconPath']), (x + 4, y + 4)); img.paste(tile(old_icon('2026_KMS_v1.2.421', b) if used else by[b]['iconPath']), (x + 80, y + 4))
        d.text((x + 158, y + 20), by[a]['newName'][:10], font=f, fill=(0, 0, 0)); d.text((x + 158, y + 36), ('기존 ' + b) if used else by[b]['newName'][:10], font=f, fill=(0, 0, 0))
        d.text((x + 158, y + 52), '구조차 %.3f dHash %d' % (s, h), font=f, fill=(150, 0, 0))
    img.save(path)
pairs(c['minShape'], T + '../closest_pairs.png')
pairs(c['similar'], T + '../hash_flagged_pairs.png')
pairs(c['usedSimilar'], T + '../hash_flagged_used.png', True)
