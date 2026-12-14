# 원본 몬스터 동작별 프레임(기준점·delay·그림 경로)과 info 추출
import re, sys, json, os
import xml.etree.ElementTree as ET
ROOT='/Volumes/P7/MapleStoryWorld/메이플데이터/2026_KMS_v1.2.421/Packs/Mob/Mob/_root.xml'
RES='/Volumes/P7/MapleStoryWorld/메이플데이터/2026_KMS_v1.2.421/_Resources/'
_s=None
def block(mid):
    global _s
    if _s is None: _s=open(ROOT,encoding='utf-8').read()
    i=_s.find('<img name="%s.img"'%mid)
    if i<0: return None
    j=_s.find('\n  </img>',i)
    return ET.fromstring(_s[i:j+9])
def meta(mid):
    el=block(mid)
    info={}; acts={}
    for n in el:
        nm=n.get('name')
        if nm=='info':
            for v in n:
                if v.tag in('value','string','int'): info[v.get('name')]=v.get('value')
            continue
        frames=[]
        for c in n:
            if c.tag!='canvas': continue
            o=c.find("vector[@name='origin']")
            d=c.find("value[@name='delay']")
            if d is None: d=c.find("int[@name='delay']")
            link=c.find("value[@name='_outlink']")
            if link is None: link=c.find("string[@name='_outlink']")
            p=None
            if link is not None:
                p=RES+link.get('value')+'.png'
            frames.append(dict(idx=int(c.get('name')) if c.get('name').isdigit() else 0,ox=int(o.get('x')) if o is not None else 0,oy=int(o.get('y')) if o is not None else 0,delay=int(d.get('value')) if d is not None else 100,path=p))
        if frames: acts[nm]=sorted(frames,key=lambda f:f['idx'])
    return info,acts
if __name__=='__main__':
    for mid in sys.argv[1:]:
        info,acts=meta(mid)
        print(mid,info.get('level'),info.get('maxHP'),info.get('PADamage'),{k:(len(v),sum(f['delay'] for f in v),all(f['path'] and os.path.exists(f['path']) for f in v)) for k,v in acts.items()})
