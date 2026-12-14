# 심연 전투 화면 위쪽 스테이지 표시 시안: 현재 vs 심연 A(권장)·B·C + 구역 이름 띠·보스 스테이지 경고
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
R = "/Volumes/P7/MapleStoryWorld/메이플데이터/2026_KMS_v1.2.421/_Resources/UI/_Canvas/"
SHOT = "/Users/seogeon-u/orbis-tower-rpg/output/preview/ui_review/80_top_after.png"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "abyss_stagebar_options.png")
F = lambda s: ImageFont.truetype("/System/Library/Fonts/AppleSDGothicNeo.ttc", s)
FB = lambda s: ImageFont.truetype("/System/Library/Fonts/AppleSDGothicNeo.ttc", s, index=6)
src = lambda p: Image.open(R + p).convert("RGBA")
ORB = src("UIWindow5.img/demianCorruption_Hard/slot.png")              # 보라 침식 결정(심연 표식)
SHIELD = src("EpicDungeonUI.img/stageUI/11/backgrnd.png").crop((0, 0, 92, 88))  # 보라 BOSS STAGE 방패
DANGER = src("UIWindow.img/MonsterKilling/Gauge/danger/0.png")         # DANGER
VIG = src("UIWindow2.img/LMscreenEffect/dark/0.png")                   # 화면 가장자리 보라 안개
BAND = src("BossBlackMageUI.img/Timer/backgrnd.png")                   # 검은 그라데이션 띠
WARN = src("BossBlackMageUI.img/Timer/warning.png")                    # 붉은 WARNING 띠
EPIC = src("EpicDungeonUI.img/stageUI/11/backgrnd.png")

shot = Image.open(SHOT).convert("RGBA")
TOP = shot.crop((0, 0, 1400, 130))
X0, Y0, X1, Y1 = 368, 10, 1032, 46


def fit(im, h):
    w = max(1, int(im.width * h / im.height))
    return im.resize((w, h), Image.LANCZOS)


def backdrop(abyss, vig=0.0):
    b = TOP.copy()
    if abyss:
        b = ImageEnhance.Brightness(b).enhance(0.7)
        tint = Image.new("RGBA", b.size, (40, 10, 60, 70))
        b.alpha_composite(tint)
        if vig > 0:
            v = VIG.resize((1400, 788)).crop((0, 0, 1400, 130))
            a = v.split()[3].point(lambda x: int(x * vig))
            v.putalpha(a)
            b.alpha_composite(v)
    return b


def glow_rect(img, box, col, r=8, w=2, blur=6):
    g = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(g).rounded_rectangle(box, r, outline=col, width=w + 4)
    g = g.filter(ImageFilter.GaussianBlur(blur))
    img.alpha_composite(g)
    ImageDraw.Draw(img).rounded_rectangle(box, r, outline=col, width=w)


def bar(img, scheme, stage=3, total=10, boss_now=False):
    d = ImageDraw.Draw(img)
    if scheme == "now":
        return
    base = (24, 14, 34, 240)
    d.rounded_rectangle((X0, Y0, X1, Y1), 8, fill=base)
    if scheme in ("A", "B"):
        glow_rect(img, (X0, Y0, X1, Y1), (170, 80, 255, 255), blur=7)
    else:
        d.rounded_rectangle((X0, Y0, X1, Y1), 8, outline=(80, 70, 90), width=2)
    tx = X0 + 22
    if scheme == "A":
        o = fit(ORB, 30)
        img.alpha_composite(o, (X0 + 10, Y0 + 3))
        tx = X0 + 10 + o.width + 8
    if scheme == "B":
        sh = fit(SHIELD, 52)
        img.alpha_composite(sh, (X0 - 30, Y0 - 8))
        tx = X0 + 30
    d.text((tx, (Y0 + Y1) // 2), "7-%d  얼어붙은 감정의 심연" % stage, font=FB(18), fill=(235, 225, 255), anchor="lm")
    # 10칸
    cx0, cw, gap = 800, 15, 3
    for i in range(1, total + 1):
        x = cx0 + (i - 1) * (cw + gap)
        boss = i == total
        elite = i in (3, 6, 9)
        if boss and scheme in ("A", "B"):
            s = fit(SHIELD, 34)
            img.alpha_composite(s, (x - 4, Y0 + 1))
            continue
        if i < stage:
            c = (255, 80, 80) if elite else (165, 95, 255)
        elif i == stage:
            c = (255, 140, 140) if elite else (235, 210, 255)
        else:
            c = (150, 50, 60, 150) if elite else (120, 100, 140, 110)
        if boss:
            c = (230, 40, 40)
        d.rectangle((x, Y0 + 10, x + cw, Y1 - 10), fill=c)
        if i == stage:
            d.rectangle((x - 1, Y0 + 9, x + cw + 1, Y1 - 9), outline=(255, 255, 255), width=1)
    if boss_now:
        dg = fit(DANGER, 26)
        img.alpha_composite(dg, (X1 - dg.width - 8, Y1 + 6))


def panel(title, im, rec=False):
    W = 1400
    p = Image.new("RGB", (W, im.height + 40), (238, 238, 242))
    dd = ImageDraw.Draw(p)
    dd.text((16, 8), title, font=F(20), fill=(200, 40, 40) if rec else (30, 30, 30))
    p.paste(im.convert("RGB"), (0, 36))
    return p


rows = []
rows.append(panel("현재 (탑 판)", TOP.copy()))
for sch, name, vig, rec in (("A", "A (권장) 보라 발광 테두리 + 심연 결정 표식 + 10칸(정예 빨강) + 보스 칸 원본 보라 방패 + 화면 가장자리 보라 안개", 0.35, True),
                             ("B", "B 에픽 던전 보라 방패를 바 왼쪽에 크게 붙임 + 보라 발광", 0.0, False),
                             ("C", "C 최소안: 바 모양 그대로, 칸 색만 보라·빨강", 0.0, False)):
    b = backdrop(True, vig)
    bar(b, sch)
    rows.append(panel(name, b, rec))
# 보스 스테이지(10/10) 상태 — A
b = backdrop(True, 0.35)
bar(b, "A", stage=10, boss_now=True)
w = fit(WARN, 30)
rows.append(panel("A · 보스 스테이지: 마지막 칸 방패가 지금 칸, 바 아래 원본 DANGER 깜빡임(+기존 WARNING 6프레임은 그대로)", b, True))
# 구역 이름 띠(진입 연출)
e = backdrop(True, 0.35).resize((1400, 130))
ent = Image.new("RGBA", (1400, 170), (0, 0, 0, 0))
ent.alpha_composite(ImageEnhance.Brightness(shot.crop((0, 200, 1400, 370))).enhance(0.5))
ent.alpha_composite(Image.new("RGBA", ent.size, (40, 10, 60, 90)))
band = BAND.resize((760, 64), Image.LANCZOS)
ent.alpha_composite(band, (320, 50))
ent.alpha_composite(band.transpose(Image.FLIP_LEFT_RIGHT), (320 + 760 - 1, 50)) if False else None
o = fit(ORB, 48)
ent.alpha_composite(o, (548 - o.width, 58))
dd = ImageDraw.Draw(ent)
dd.text((700, 82), "얼어붙은 감정의 심연", font=FB(30), fill=(240, 230, 255), anchor="mm", stroke_width=3, stroke_fill=(30, 0, 50))
dd.text((548 - o.width // 2, 83), "7", font=FB(20), fill=(255, 255, 255), anchor="mm", stroke_width=2, stroke_fill=(40, 0, 60))
rows.append(panel("진입 연출: 화면 가운데 구역 이름 띠(원본 검은 그라데이션 띠 + 결정 위 깊이 숫자) — 위로 올라오며 페이드 인 0.4초, 1.2초 유지, 위로 페이드 아웃 0.4초", ent, True))
H = sum(r.height for r in rows) + 10 * len(rows)
out = Image.new("RGB", (1400, H), (238, 238, 242))
y = 0
for r in rows:
    out.paste(r, (0, y)); y += r.height + 10
out.save(OUT)
print("저장:", OUT)
