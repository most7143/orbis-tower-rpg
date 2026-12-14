# 원본 맵 back 조각을 가상 카메라 한 장으로 합성한다 (front=0 레이어만, 정지 화면)
import sys, os, json, re, collections
import xml.etree.ElementTree as ET
from PIL import Image
XML='/Volumes/P7/MapleStoryWorld/메이플데이터/2026_KMS_v1.2.421/Map/Map/'
RES='/Volumes/P7/MapleStoryWorld/메이플데이터/2026_KMS_v1.2.421/_Resources/Map/Back/_Canvas/'
_backxml=None
_origin_cache={}
def back_origins(bs):
    global _backxml
    if bs in _origin_cache: return _origin_cache[bs]
    if _backxml is None: _backxml=open(XML+'Back.xml',encoding='utf-8').read()
    i=_backxml.find('<img name="%s.img"'%bs)
    if i<0: _origin_cache[bs]=None; return None
    j=_backxml.find('\n  </img>',i)
    el=ET.fromstring(_backxml[i:j+9])
    d={}
    for grp in el:
        g=grp.get('name')
        if g=='back':
            for cv in grp:
                o=cv.find('vector'); d[('back',cv.get('name'),'0')]=(int(o.get('x')),int(o.get('y'))) if o is not None else (0,0)
        elif g=='ani':
            for a in grp:
                for cv in a:
                    if cv.tag!='canvas': continue
                    o=cv.find('vector'); d[('ani',a.get('name'),cv.get('name'))]=(int(o.get('x')),int(o.get('y'))) if o is not None else (0,0)
    _origin_cache[bs]=d; return d

def map_node(mid):
    fn=XML+'Map/Map%s.xml'%mid[0]
    s=open(fn,encoding='utf-8').read()
    i=s.find('<img name="%s.img"'%mid); j=s.find('\n  </img>',i)
    return ET.fromstring(s[i:j+9])

def vals(n): return {v.get('name'):v.get('value') for v in n if v.tag=='value'}

def footholds(root):
    out=[]
    fh=[n for n in root if n.get('name')=='foothold']
    if not fh: return out
    for layer in fh[0]:
        for grp in layer:
            for f in grp:
                v=vals(f)
                out.append(dict(layer=int(layer.get('name')),group=int(grp.get('name')),id=int(f.get('name')),x1=int(v['x1']),y1=int(v['y1']),x2=int(v['x2']),y2=int(v['y2']),prev=int(v.get('prev',0)),next=int(v.get('next',0))))
    return out

def render(mid, W=1600, H=900, groundFrac=0.78, camx=None, out=None):
    root=map_node(mid)
    info=vals([n for n in root if n.get('name')=='info'][0])
    backs=[n for n in root if n.get('name')=='back'][0]
    fhs=footholds(root)
    # 주 지면: 가로 발판 길이 합이 가장 큰 y
    acc=collections.Counter()
    for f in fhs:
        if f['y1']==f['y2'] and f['x1']!=f['x2']: acc[f['y1']]+=abs(f['x2']-f['x1'])
    groundY=max(acc.items(),key=lambda kv:(kv[1],kv[0]))[0] if acc else 0
    xs=[f['x1'] for f in fhs]+[f['x2'] for f in fhs]
    cx=camx if camx is not None else (min(xs)+max(xs))//2
    cy=groundY-int(H*(groundFrac-0.5))
    canvas=Image.new('RGBA',(W,H),(0,0,0,0))
    items=sorted(backs,key=lambda n:int(n.get('name')))
    used=0
    for n in items:
        v=vals(n)
        if v.get('front')=='1': continue
        bs=v.get('bS');
        if not bs: continue
        ani=int(v.get('ani','0'))
        if ani==2: continue
        no=v.get('no','0')
        kind='ani' if ani==1 else 'back'
        org=back_origins(bs)
        if org is None: continue
        key=(kind,no,'0')
        path=RES+'%s.img/%s/%s%s.png'%(bs,kind,no,'/0' if kind=='ani' else '')
        if not os.path.exists(path) or key not in org: continue
        im=Image.open(path).convert('RGBA')
        if v.get('f')=='1': im=im.transpose(Image.FLIP_LEFT_RIGHT)
        a=int(v.get('a','255'))
        if a<255:
            al=im.getchannel('A').point(lambda p:p*a//255); im.putalpha(al)
        ox,oy=org[key]
        if v.get('f')=='1': ox=im.width-ox
        x=int(v.get('x',0)); y=int(v.get('y',0)); rx=int(v.get('rx',0)); ry=int(v.get('ry',0))
        t=int(v.get('type',0))
        # 화면 좌표: 원점(카메라) 기준. rx=-100이면 화면 고정, 0이면 월드 고정
        sx=W/2 + x - cx + cx*(100+rx)/100.0
        sy=H/2 + y - cy + cy*(100+ry)/100.0
        # 원작 공식의 간단판: (x - cx) + cx*(100+rx)/100 = x + cx*rx/100
        px=int(sx-ox); py=int(sy-oy)
        cxs=int(v.get('cx',0)) or im.width; cys=int(v.get('cy',0)) or im.height
        htile=t in (1,3,4,6); vtile=t in (2,3,5,7)
        xs_=[px]; ys_=[py]
        if htile:
            start=px-((px+im.width)//cxs+1)*cxs
            xs_=list(range(start,W+cxs,cxs))
        if vtile:
            start=py-((py+im.height)//cys+1)*cys
            ys_=list(range(start,H+cys,cys))
        for X in xs_:
            for Y in ys_:
                if X>W or Y>H or X+im.width<0 or Y+im.height<0: continue
                canvas.alpha_composite(im,(X,Y)) if X>=0 and Y>=0 else canvas.paste(Image.alpha_composite(canvas.crop((X,Y,X+im.width,Y+im.height)),im),(X,Y))
        used+=1
    # 아래쪽이 비면(검은 띠) 내용 영역을 화면 높이에 맞게 키워 채운다
    bbox=canvas.getchannel('A').point(lambda p:255 if p>200 else 0).getbbox()
    filled=canvas
    if bbox and (bbox[3]-bbox[1])<H-4:
        top,bot=bbox[1],bbox[3]
        part=canvas.crop((0,top,W,bot))
        sc=H/float(bot-top)
        part=part.resize((int(W*sc),H),Image.LANCZOS)
        x0=(part.width-W)//2
        filled=part.crop((x0,0,x0+W,H))
    bgc=Image.new('RGBA',(W,H),(0,0,0,255)); bgc.alpha_composite(filled)
    if out: bgc.convert('RGB').save(out)
    return dict(mid=mid,used=used,groundY=groundY,cx=cx,cy=cy,fh=len(fhs),VR=(info.get('VRLeft'),info.get('VRRight'),info.get('VRTop'),info.get('VRBottom')))

if __name__=='__main__':
    for mid in sys.argv[1:]:
        print(render(mid,out='bg_%s.png'%mid))
