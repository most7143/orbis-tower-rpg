# 원본 스킬 XML(_root.xml, 126MB) 전체를 스트리밍으로 읽어 스킬(entry)마다 트리(dict)로 바꿔 pickle로 저장한다.
# 사용: python3 dump_all.py <출력.pickle>
import sys, pickle, xml.etree.ElementTree as ET

SRC = '/Volumes/P7/MapleStoryWorld/메이플데이터/2026_KMS_v1.2.421/Packs/Skill/Skill/_root.xml'


def num(v):
    try:
        if v is None:
            return v
        if v.lstrip('-').isdigit():
            return int(v)
        return float(v) if v.replace('.', '', 1).lstrip('-').isdigit() else v
    except Exception:
        return v


def conv(el):
    """노드를 dict로. canvas는 '_t':'canvas', uol은 '_t':'uol'."""
    out = {}
    if el.tag == 'canvas':
        out['_t'] = 'canvas'
        out['_w'] = int(el.get('width', 0))
        out['_h'] = int(el.get('height', 0))
    elif el.tag == 'video':
        out['_t'] = 'video'
    for c in el:
        n = c.get('name') or c.get('id')
        if c.tag == 'value':
            out[n] = num(c.get('value'))
        elif c.tag == 'vector':
            out[n] = {'_t': 'vec', 'x': int(c.get('x')), 'y': int(c.get('y'))}
        elif c.tag == 'uol':
            out[n] = {'_t': 'uol', 'target': c.get('target')}
        elif c.tag in ('node', 'canvas', 'video', 'entry'):
            out[n] = conv(c)
        else:
            out[n] = {'_t': c.tag, **dict(c.attrib)}
    return out


def main(dst):
    data = {}
    img = None
    depth = 0
    path = []
    for ev, el in ET.iterparse(SRC, events=('start', 'end')):
        if ev == 'start':
            path.append(el.tag)
            if el.tag == 'img':
                img = el.get('name')
            continue
        # end
        if el.tag == 'entry' and len(path) >= 2 and path[-2] == 'node':
            sid = el.get('id')
            data[sid] = {'img': img, 'name': el.get('name'), 'desc': el.get('desc'),
                         'attrs': {k: v for k, v in el.attrib.items() if k not in ('id', 'name', 'desc')},
                         'tree': conv(el)}
            el.clear()
        elif el.tag == 'img':
            el.clear()
        path.pop()
    pickle.dump(data, open(dst, 'wb'))
    print('entries', len(data))


if __name__ == '__main__':
    main(sys.argv[1])
