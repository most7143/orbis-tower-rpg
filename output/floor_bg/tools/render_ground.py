# 원본 맵의 주 지면(가장 긴 가로 발판 줄) 둘레를 원본 배치대로 합성해 탑 바닥 띠 그림을 만든다.
# - 그리는 대상: 타일 전부 + 발판(foothold) 분류 오브젝트 + 그림 윗변이 지면 근처보다 아래인 오브젝트(땅속 채움)
# - 스파인(.skel) 오브젝트는 뼈대 해석 불가 → 제외(별도 처리)
# - 결과: 폭 W, 높이 ABOVE+BELOW, 걷는 면 = 위에서 ABOVE px
import sys, os, json, re, collections
import xml.etree.ElementTree as ET
from PIL import Image, ImageOps
from render_back import map_node, vals, footholds
XMLD = '/Volumes/P7/MapleStoryWorld/메이플데이터/2026_KMS_v1.2.421/Map/Map/'
RES = '/Volumes/P7/MapleStoryWorld/메이플데이터/2026_KMS_v1.2.421/_Resources/'
_src = {}
_imgs = {}


def img_seg(kind, name):
    # Obj.xml / Tile.xml 의 <img name="name.img"> 블록을 요소로
    key = (kind, name)
    if key in _imgs: return _imgs[key]
    if kind not in _src: _src[kind] = open(XMLD + kind + '.xml', encoding='utf-8').read()
    s = _src[kind]
    i = s.find('<img name="%s.img"' % name)
    if i < 0: _imgs[key] = None; return None
    j = s.find('\n  </img>', i)
    el = ET.fromstring(s[i:j + 9]); _imgs[key] = el; return el


def child(el, name):
    for c in el:
        if c.get('name') == name: return c
    return None


def canvas_of(node):
    # 노드 아래 첫 프레임 canvas('0') → (png경로, origin)
    if node is None: return None
    cv = child(node, '0') if node.tag != 'canvas' else node
    if cv is None or cv.tag != 'canvas':
        # 애니 노드면 0번 아래
        return None
    link = cv.find("value[@name='_outlink']")
    if link is None:
        link = cv.find("value[@name='_inlink']")
        if link is None: return None
    o = cv.find("vector[@name='origin']")
    org = (int(o.get('x')), int(o.get('y'))) if o is not None else (0, 0)
    p = RES + link.get('value') + '.png'
    if not os.path.exists(p): return None
    return p, org


def obj_canvas(v):
    el = img_seg('Obj', v['oS'])
    if el is None: return None
    n = el
    for k in ('l0', 'l1', 'l2'):
        n = child(n, v[k]) if n is not None else None
    return canvas_of(n)


def tile_canvas(ts, u, no):
    el = img_seg('Tile', ts)
    if el is None: return None
    n = child(el, u)
    n = child(n, str(no)) if n is not None else None
    if n is None or n.tag != 'canvas': return None
    return canvas_of(n)


_png = {}
def load(p):
    if p not in _png: _png[p] = Image.open(p).convert('RGBA')
    return _png[p]


def ground_run(fhs):
    # 가로 발판 길이 합이 가장 큰 y와 그 y의 x 범위
    acc = collections.Counter()
    for f in fhs:
        if f['y1'] == f['y2'] and f['x1'] != f['x2']: acc[f['y1']] += abs(f['x2'] - f['x1'])
    gy = max(acc.items(), key=lambda kv: (kv[1], kv[0]))[0]
    # 그 y에서 가장 길게 이어진 구간 (끊긴 발판 사이 빈틈을 화면 가운데에 두지 않게)
    segs = sorted((min(f['x1'], f['x2']), max(f['x1'], f['x2'])) for f in fhs if f['y1'] == f['y2'] == gy and f['x1'] != f['x2'])
    runs = []
    for a, b in segs:
        if runs and a <= runs[-1][1] + 5: runs[-1][1] = max(runs[-1][1], b)
        else: runs.append([a, b])
    a, b = max(runs, key=lambda r: r[1] - r[0])
    return gy, a, b


def render(mid, W=2400, ABOVE=80, BELOW=240, gy=None, cx=None, include_all=False, drop_below=None):
    root = map_node(mid)
    fhs = footholds(root)
    g, x0, x1 = ground_run(fhs)
    if gy is None: gy = g
    if cx is None: cx = (x0 + x1) // 2
    left = cx - W // 2
    top = gy - ABOVE
    H = ABOVE + BELOW
    out = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    items = []
    for L in root:
        nm = L.get('name')
        if nm not in [str(i) for i in range(8)]: continue
        li = int(nm)
        ts = vals(child(L, 'info')).get('tS')
        for grp in L:
            if grp.get('name') == 'tile' and ts:
                for t in grp:
                    v = vals(t)
                    c = tile_canvas(ts, v['u'], v['no'])
                    if c: items.append((li, 0, int(v.get('zM', 0)), c, int(v['x']), int(v['y']), 0, 'tile'))
            if grp.get('name') == 'obj':
                for o in grp:
                    v = vals(o)
                    if str(v.get('l2', '')).endswith('.skel'): continue
                    c = obj_canvas(v)
                    if not c: continue
                    items.append((li, 1, int(v.get('z', 0)), c, int(v['x']), int(v['y']), int(v.get('f', 0)), 'fh' if 'foothold' in (v['l0'], v['l1']) else 'obj'))
    # 원본 그리기 순서: 레이어 → 오브젝트 먼저(z) → 타일
    items.sort(key=lambda it: (it[0], 0 if it[1] == 1 else 1, it[2]))
    used = 0
    for li, kind, z, (p, org), x, y, f, tag in items:
        im = load(p)
        w, h = im.size
        if f: im = ImageOps.mirror(im); px = x - (w - org[0])
        else: px = x - org[0]
        py = y - org[1]
        if not include_all and tag == 'obj' and py < gy - 30: continue  # 지면 위로 솟은 장식은 제외
        if py + h <= gy + 5: continue  # 지면 위에 올라선 것(기둥·문 등)은 제외
        if drop_below is not None and py > gy + drop_below: continue  # 지면 아래 따로 떨어진 장식 제외
        if px + w < left or px > left + W or py + h < top or py > top + H: continue
        out.alpha_composite(im, (px - left, py - top)) if (px - left) >= 0 and (py - top) >= 0 else paste_clip(out, im, px - left, py - top)
        used += 1
    return out, dict(map=mid, gy=gy, x0=x0, x1=x1, cx=cx, used=used, W=W, H=H, surface=ABOVE)


def paste_clip(out, im, dx, dy):
    sx = max(0, -dx); sy = max(0, -dy)
    if sx >= im.width or sy >= im.height: return
    out.alpha_composite(im.crop((sx, sy, im.width, im.height)), (max(0, dx), max(0, dy)))


if __name__ == '__main__':
    mid = sys.argv[1]; dst = sys.argv[2]
    im, meta = render(mid)
    im.save(dst); print(json.dumps(meta))
