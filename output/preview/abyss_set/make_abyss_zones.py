# 심연 특별 구역 8개 미리보기: 구역마다 원본 맵 배경(배경 레이어 합성) + 몬스터 원본 대기 첫 프레임 | MSW 리소스 팩 대기 썸네일
# 실행: python3 make_abyss_zones.py <작업폴더>   (작업폴더 = final.json, mswth.json, msw_th/ 가 있는 곳)
import json, os, re, sys
from PIL import Image, ImageDraw, ImageFont

W = sys.argv[1]
ROOT = "/Volumes/P7/MapleStoryWorld/메이플데이터/2026_KMS_v1.2.421"
MAPX = ROOT + "/Map/Map/Map/Map%s.xml"
BACK = ROOT + "/_Resources/Map/Back/_Canvas/%s.img/back/%s.png"
MOB = ROOT + "/_Resources/Mob/_Canvas/%s.img"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), sys.argv[2] if len(sys.argv) > 2 else "abyss_zones.png")
LINK = {"8870006": "2500100", "8870001": "2500110", "8645045": "8880500"}  # 원본 그림이 다른 번호에 있는 몬스터
F = lambda s: ImageFont.truetype("/System/Library/Fonts/AppleSDGothicNeo.ttc", s)

Z = json.load(open(os.path.join(W, "final.json")))
TH = json.load(open(os.path.join(W, "mswth.json")))
NAMES = json.load(open(os.path.join(W, "ref.json")))["mobn"]


def map_backs(mid):
    buf, inside = [], False
    with open(MAPX % mid[0], encoding="utf-8", errors="ignore") as fh:
        for line in fh:
            if re.match(r'\s*<img name="%s\.img"' % mid, line):
                inside = True
            elif inside and re.match(r'\s*<img name="\d+\.img"', line):
                break
            if inside:
                buf.append(line)
    s = "".join(buf)
    i = s.find('<node name="back">')
    seg = s[i:]
    j = seg.find('<node name="life">')
    if j > 0:
        seg = seg[:j]
    res = []
    for k, body in re.findall(r'<node name="(\d+)">(.*?)</node>', seg, re.S):
        g = lambda n, d="0": (re.search(r'name="%s" value="([^"]*)"' % n, body) or [None, d])[1]
        if g("bS", None) is None:
            continue
        res.append(dict(i=int(k), bS=g("bS"), no=g("no"), ani=g("ani"), type=int(g("type")),
                        x=int(g("x")), y=int(g("y")), front=g("front")))
    res.sort(key=lambda r: r["i"])
    return res


def compose_bg(mid, w=1024, h=576):
    can = Image.new("RGBA", (w, h), (20, 20, 28, 255))
    cx, cy = w // 2, int(h * 0.62)
    for b in map_backs(mid):
        if b["ani"] != "0" or b["front"] == "1":
            continue
        p = BACK % (b["bS"], b["no"])
        if not os.path.exists(p):
            continue
        im = Image.open(p).convert("RGBA")
        iw, ih = im.size
        t = b["type"]
        x0, y0 = cx + b["x"] - iw // 2, cy + b["y"] - ih // 2
        xs = [x0] if t in (0, 2, 5) else list(range(x0 % iw - iw, w, iw))
        ys = [y0] if t in (0, 1, 4) else list(range(y0 % ih - ih, h, ih))
        if t == 3 or t == 6 or t == 7:
            xs = list(range(x0 % iw - iw, w, iw)); ys = list(range(y0 % ih - ih, h, ih))
        for xx in xs:
            for yy in ys:
                can.paste(im, (xx, yy), im)
    return can


def mob_first(mid):
    d = MOB % mid
    if not os.path.isdir(d) and mid in LINK:
        d = MOB % LINK[mid]
    for act in ("stand", "move", "fly", "regen"):
        p = os.path.join(d, act, "0.png")
        if os.path.exists(p):
            return Image.open(p).convert("RGBA")
    return None


def fit(im, bw, bh):
    im = im.copy()
    im.thumbnail((bw, bh), Image.LANCZOS)
    return im


def msw_first(mid):
    p = os.path.join(W, "msw_th", mid + ".gif")
    if not os.path.exists(p):
        return None
    g = Image.open(p)
    g.seek(0)
    return g.convert("RGBA")


ROW_H, BG_W, BG_H = 208, 300, 169
PAIR_W, CELL = 150, 72
COLS = 5
WIDTH = 24 + BG_W + 20 + COLS * (PAIR_W + 8) + 16
HEIGHT = 70 + len(Z) * (ROW_H + 10)
img = Image.new("RGB", (WIDTH, HEIGHT), (238, 238, 242))
dr = ImageDraw.Draw(img)
dr.text((24, 18), ("심연 추가 후보 구역" if len(sys.argv) > 2 else "심연 특별 구역 14곳(확정)") + " — 배경: 원본 맵 배경 합성 / 몬스터: 원본 첫 프레임(왼쪽) | MSW 팩 대기(오른쪽)", font=F(20), fill=(30, 30, 30))
TAG = {"n": ((90, 90, 90), "일반"), "e": ((40, 110, 200), "정예"), "b": ((200, 50, 50), "보스")}

for r, z in enumerate(Z):
    y = 60 + r * (ROW_H + 10)
    dr.rounded_rectangle((12, y, WIDTH - 12, y + ROW_H), 10, fill=(255, 255, 255), outline=(40, 40, 46), width=3)
    dr.text((28, y + 4), ("깊이 %s  %s" % (z["d"], z["name"])), font=F(20), fill=(20, 20, 20))
    dr.text((28 + 300, y + 12), "%s · 맵 %s / 보스 %s / 배경 %s" % (z["src"], z["map"], z["boss_map"], z.get("bg", z["map"])), font=F(14), fill=(110, 110, 110))
    bg = compose_bg(z.get("bg", z["map"])).resize((BG_W, BG_H), Image.LANCZOS)
    img.paste(bg.convert("RGB"), (24, y + 30))
    dr.rectangle((24, y + 30, 24 + BG_W, y + 30 + BG_H), outline=(40, 40, 46), width=2)
    mobs = [("n", m) for m in z["n"]] + [("e", z["e"]), ("b", z["b"])]
    x = 24 + BG_W + 20
    for kind, m in mobs:
        col, tag = TAG[kind]
        dr.rounded_rectangle((x, y + 34, x + PAIR_W, y + 34 + 150), 8, fill=(246, 246, 248), outline=col, width=3)
        for k, src in enumerate((mob_first(m), msw_first(m))):
            cx0 = x + 4 + k * (CELL + 2)
            if src is not None:
                t = fit(src, CELL, 96)
                img.paste(t, (cx0 + (CELL - t.width) // 2, y + 40 + (96 - t.height)), t)
            else:
                dr.text((cx0 + 20, y + 80), "없음", font=F(13), fill=(200, 60, 60))
        dr.line((x + PAIR_W // 2, y + 40, x + PAIR_W // 2, y + 136), fill=(210, 210, 214), width=1)
        dr.text((x + 6, y + 142), "%s %s" % (tag, m), font=F(13), fill=col)
        nm = NAMES.get(m, "?")
        dr.text((x + 6, y + 160), nm[:11], font=F(14), fill=(30, 30, 30))
        x += PAIR_W + 8

img.save(OUT)
print("저장:", OUT)
