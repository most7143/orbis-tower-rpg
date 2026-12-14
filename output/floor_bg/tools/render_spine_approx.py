# 스파인 배경(ani=2) 맵의 근사 합성: 각 back 노드의 스파인 아틀라스에서 가장 큰 영역 그림을 back 좌표(x,y) 중심에 놓는다.
# 스켈레톤(뼈대) 변환은 적용하지 못한다(바이너리 .skel 해석 불가) → 원본 그림을 쓴 "근사" 배경.
import sys, json, os
import xml.etree.ElementTree as ET
from PIL import Image
from render_back import map_node, vals
XML='/Volumes/P7/MapleStoryWorld/메이플데이터/2026_KMS_v1.2.421/Map/Map/Back.xml'
RES='/Volumes/P7/MapleStoryWorld/메이플데이터/2026_KMS_v1.2.421/_Resources/'
_s=None; _cache={}
def spine_nodes(bs):
    global _s
    if bs in _cache: return _cache[bs]
    if _s is None: _s=open(XML,encoding='utf-8').read()
    i=_s.find('<img name="%s.img"'%bs); j=_s.find('\n  </img>',i)
    el=ET.fromstring(_s[i:j+9]); out={}
    for grp in el:
        nodes=[grp] if grp.get('name','').startswith('spine') and grp.find("value[@name='atlas']") is not None else [n for n in grp if n.tag=='node']
        for n in nodes:
            atlas=None; pages={}; names=[]
            for c in n:
                nm=c.get('name','')
                if nm=='spine': names.append(c.get('value')); names.append(c.get('value')+'.skel')
                if nm=='atlas' or nm.endswith('.atlas'): atlas=c.get('value')
                if c.tag=='raw' and nm.endswith('.skel'): names.append(nm); names.append(nm[:-5])
                if c.tag=='canvas':
                    l=c.find("value[@name='_outlink']")
                    if l is not None: pages[nm]=RES+l.get('value')+'.png'
            if not atlas or not pages: continue
            regions=[]; cur=None; page=None; expect_page=True
            for ln in atlas.split('\n'):
                ln=ln.strip()
                if not ln: expect_page=True; continue
                if expect_page and ':' not in ln: page=ln; expect_page=False; continue
                expect_page=False
                if ':' not in ln: cur={'name':ln,'page':page}; regions.append(cur); continue
                k,v=ln.split(':',1)
                if cur is not None and k=='bounds': cur['b']=[int(x) for x in v.split(',')]
                if cur is not None and k=='rotate': cur['rot']=v.strip()
            rec={'pages':pages,'regions':regions}
            out[n.get('name')]=rec
            for nm in names: out[nm]=rec
    _cache[bs]=out; return out
def find_png(p):
    for c in (p, p.replace('.png.png','.png')):
        if c and os.path.exists(c): return c
    d=os.path.dirname(p)
    return None
def region_img(sn):
    rs=[r for r in sn['regions'] if 'b' in r]
    if not rs: return None
    r=max(rs,key=lambda r:r['b'][2]*r['b'][3])
    p=find_png(sn['pages'].get(r['page']) or list(sn['pages'].values())[0])
    if p is None: return None
    page=Image.open(p).convert('RGBA')
    x,y,w,h=r['b']
    if r.get('rot') in ('90','true'):
        im=page.crop((x,y,x+h,y+w)).rotate(90,expand=True)
    else:
        im=page.crop((x,y,x+w,y+h))
    return im
def render(mid,W=1600,H=900,out=None):
    root=map_node(mid); b=[n for n in root if n.get('name')=='back'][0]
    canvas=Image.new('RGBA',(W,H),(20,20,30,255)); used=0
    for n in sorted(b,key=lambda n:int(n.get('name'))):
        v=vals(n)
        if v.get('front')=='1' or v.get('ani')!='2': continue
        sn=spine_nodes(v['bS']).get(v.get('no'))
        if not sn: continue
        im=region_img(sn)
        if im is None: continue
        if v.get('f')=='1': im=im.transpose(Image.FLIP_LEFT_RIGHT)
        x=int(v.get('x',0)); y=int(v.get('y',0)); t=int(v.get('type',0))
        if used==0:
            # 첫 층(하늘)은 화면을 덮도록 늘린다
            sc=max(W/im.width,H/im.height); im=im.resize((int(im.width*sc)+1,int(im.height*sc)+1)); canvas.alpha_composite(im,(0,0)); used+=1; continue
        px=W//2+x-im.width//2; py=H//2+y-im.height//2
        # 뼈대 위치를 모르므로 가로로 이어 붙여 띠를 만든다 (작은 조각은 한 번만)
        xs=[px]
        if im.width>=500:
            cx=im.width-2
            start=px-((px+im.width)//cx+1)*cx; xs=list(range(start,W+cx,cx))
        for X in xs:
            tmp=Image.new('RGBA',(W,H),(0,0,0,0)); tmp.paste(im,(X,py),im); canvas.alpha_composite(tmp)
        used+=1
    if out: canvas.convert('RGB').save(out)
    return used
if __name__=='__main__':
    for mid in sys.argv[1:]: print(mid, render(mid,out='sp_%s.png'%mid))
