import re
from render_ground import img_seg, child, RES
def atlas_node(v):
    n=img_seg('Obj',v['oS'])
    for k in ('l0','l1'):
        n=child(n,v[k]) if n is not None else None
    return n
def regions(n):
    if n is None: return None,[]
    a=n.find("value[@name='atlas']")
    if a is None: return None,[]
    page=None
    for c in n:
        if c.tag=='canvas':
            l=c.find("value[@name='_outlink']")
            if l is not None: page=RES+l.get('value')+'.png'
    txt=a.get('value')
    regs=[(r[0],int(r[1]),int(r[2]),int(r[3]),int(r[4]),bool(r[5])) for r in re.findall(r'\n([^\n]+)\nbounds:(\d+),(\d+),(\d+),(\d+)(\nrotate:90)?',txt)]
    return page,regs
