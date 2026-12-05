# 평면 목록(JSON) + 키트 PNG → 화면 합성 미리보기. 키트 밖 RUID(아이콘·별 등)는 회색 자리표시.
import json, sys, os
from PIL import Image, ImageDraw, ImageFont

ROOT = "/Users/seogeon-u/orbis-tower-rpg"
M = json.load(open(os.path.join(ROOT, "output/ui/kit/manifest.json")))
FILES, BORDER = {}, {}
SSD = "/Volumes/P7/MapleStoryWorld/"
for k, a in M["assets"].items():
    if not a.get("ruid"): continue
    cands = []
    if a.get("file"): cands.append(os.path.join(ROOT, a["file"]))
    if a.get("ssd"): cands.append(os.path.join(SSD, a["ssd"]))
    if a.get("src") and "+" not in a["src"]: cands.append(os.path.join(M["origin_root"], a["src"]))
    for c in cands:
        if os.path.exists(c):
            FILES[a["ruid"]] = c
            break
    if a.get("ruid") in FILES:
        b = a.get("border")
        if b: BORDER[a["ruid"]] = (b["left"], b["bottom"], b["right"], b["top"])
for k, e in M["effects"].items():
    for i, r in enumerate(e["ruids"]):
        p = os.path.join(ROOT, "output/ui/kit/common/fx", k, "%02d.png" % i)
        if os.path.exists(p): FILES[r] = p
        if k == "fx_select_loop": BORDER[r] = (28, 28, 28, 28)
bb = M["buttons"]["border"]
for col, sizes in M["buttons"]["ruids"].items():
    for sz, st in sizes.items():
        for s, r in st.items():
            FILES.setdefault(r, os.path.join(ROOT, "output/ui/kit/common/button", "button_%s_%s_%s.png" % (col, sz, s)))
            BORDER[r] = (bb["left"], bb["bottom"], bb["right"], bb["top"])
# 3-B: 전투 HUD 1배 그림·하단 메뉴 아이콘도 실제 그림으로
for mf, key in (("output/ui/battle_hud_orig/manifest.json", "resources"), ("output/ui/main_bottom_nav/manifest.json", "assets")):
    try:
        mm = json.load(open(os.path.join(ROOT, mf)))
        for r in mm.get(key, []):
            f = r.get("file") or ""
            fp = f if os.path.isabs(f) else os.path.join(ROOT, f)
            if not os.path.exists(fp): fp = os.path.join(ROOT, os.path.dirname(mf), os.path.basename(f))
            if r.get("ruid") and os.path.exists(fp): FILES.setdefault(r["ruid"], fp)
            if r.get("border") and isinstance(r["border"], list) and len(r["border"]) == 4: BORDER.setdefault(r["ruid"], (r["border"][0], r["border"][1], r["border"][2], r["border"][3]))
    except Exception as ex:
        print("skip", mf, ex)
# 키트 밖이지만 원본을 그대로 쓰는 그림(툴팁 틀은 키트 등록 — 여기서는 툴팁 스킬 아이콘 바탕만 자리표시)
WHITE = "2860136c06ab075439721c027de365af"
MID = {e["ruids"][0]: e["ruids"][len(e["ruids"])//2] for e in M["effects"].values()}
USE_MID = False
FONT_D = "/System/Library/Fonts/AppleSDGothicNeo.ttc"

def font(size, maple):
    try:
        return ImageFont.truetype(FONT_D, max(8, int(size)), index=6 if maple else 2)
    except Exception:
        return ImageFont.truetype(FONT_D, max(8, int(size)))

def col(c, default=(1, 1, 1, 1)):
    if not c: c = {"r": default[0], "g": default[1], "b": default[2], "a": default[3]}
    return tuple(int(round(255 * float(c.get(k, 1)))) for k in ("r", "g", "b", "a"))

def nine(img, w, h, border):
    l, b, r, t = border
    W, H = img.size
    w, h = max(1, int(w)), max(1, int(h))
    if l + r > w: s = w / float(l + r); l, r = int(l * s), w - int(l * s)
    if t + b > h: s = h / float(t + b); t, b = int(t * s), h - int(t * s)
    out = Image.new("RGBA", (w, h))
    xs = [(0, l, 0, l), (l, W - r, l, w - r), (W - r, W, w - r, w)]
    ys = [(0, t, 0, t), (t, H - b, t, h - b), (H - b, H, h - b, h)]
    for sx0, sx1, dx0, dx1 in xs:
        for sy0, sy1, dy0, dy1 in ys:
            if sx1 <= sx0 or sy1 <= sy0 or dx1 <= dx0 or dy1 <= dy0: continue
            out.paste(img.crop((sx0, sy0, sx1, sy1)).resize((dx1 - dx0, dy1 - dy0), Image.NEAREST), (dx0, dy0))
    return out

def tint(img, c):
    r, g, b, a = [x / 255.0 for x in c]
    if (r, g, b, a) == (1, 1, 1, 1): return img
    ch = img.split()
    rr = ch[0].point(lambda v: int(v * r)); gg = ch[1].point(lambda v: int(v * g)); bb2 = ch[2].point(lambda v: int(v * b)); aa = ch[3].point(lambda v: int(v * a))
    return Image.merge("RGBA", (rr, gg, bb2, aa))

def render(items, out, bg=(58, 64, 72), crop=None, title=None):
    S = 1.0
    canvas = Image.new("RGBA", (1920, 1080), bg + (255,))
    # 배경 무늬(전투 화면 대신)
    d0 = ImageDraw.Draw(canvas)
    for x in range(0, 1920, 96): d0.line([(x, 0), (x, 1080)], fill=bg + (255,) if False else (64, 70, 78, 255))
    for it in items:
        x0, y0, x1, y1 = it["rect"]
        sc = it.get("scale")
        X0, Y0 = int(round(x0 + 960)), int(round(540 - y1))
        w, h = int(round(x1 - x0)), int(round(y1 - y0))
        if w <= 0 or h <= 0: continue
        sp = it.get("sprite")
        if sp:
            c = col(sp.get("color"))
            ruid = sp.get("ruid") or ""
            if USE_MID and ruid in MID: ruid = MID[ruid]
            if c[3] > 0:
                if ruid == WHITE or ruid == "":
                    layer = Image.new("RGBA", (w, h), c)
                elif ruid in FILES and os.path.exists(FILES[ruid]):
                    src = Image.open(FILES[ruid]).convert("RGBA")
                    if sp.get("type") == 1 and ruid in BORDER: layer = nine(src, w, h, BORDER[ruid])
                    else: layer = src.resize((w, h), Image.NEAREST)
                    layer = tint(layer, c)
                    if sp.get("fill") is not None:
                        fw = max(1, int(w * float(sp["fill"])))
                        layer = layer.crop((0, 0, fw, h))
                else:
                    layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
                    dl = ImageDraw.Draw(layer)
                    if w > 8 and h > 8: dl.rounded_rectangle([2, 2, w - 3, h - 3], radius=min(10, w // 4, h // 4), fill=(150, 160, 172, 120), outline=(90, 100, 112, 200), width=2)
                    else: dl.rectangle([0, 0, w - 1, h - 1], fill=(150, 160, 172, 120))
                canvas.alpha_composite(layer, (X0, Y0))
        tx = it.get("text")
        if tx and tx.get("s"):
            c = col(tx.get("color"))
            if c[3] > 0:
                f = font(tx.get("size") or 24, tx.get("font") == "Maple")
                d = ImageDraw.Draw(canvas)
                s = tx["s"]
                bbox = d.multiline_textbbox((0, 0), s, font=f, spacing=4)
                tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
                hz = tx.get("h") or 2
                vt = tx.get("v") or 512
                tx0 = X0 if hz == 1 else (X0 + w - tw if hz == 4 else X0 + (w - tw) // 2)
                ty0 = Y0 if vt == 256 else (Y0 + h - th if vt == 1024 else Y0 + (h - th) // 2)
                d.multiline_text((tx0 - bbox[0], ty0 - bbox[1]), s, font=f, fill=c, spacing=4, align="center" if hz == 2 else ("left" if hz == 1 else "right"))
    img = canvas.convert("RGB")
    if crop: img = img.crop(crop)
    if title:
        d = ImageDraw.Draw(img)
        d.text((12, 8), title, font=font(26, True), fill=(255, 255, 255))
    img.save(out)

if __name__ == "__main__":
    items = json.load(open(sys.argv[1]))
    USE_MID = len(sys.argv) > 4 and "fx" in sys.argv[4]
    crop = tuple(int(v) for v in sys.argv[3].split(",")) if len(sys.argv) > 3 and sys.argv[3] else None
    render(items, sys.argv[2], crop=crop, title=sys.argv[4] if len(sys.argv) > 4 else None)
