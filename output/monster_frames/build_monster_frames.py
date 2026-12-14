import re,csv,pickle,struct,os,json
import xml.etree.ElementTree as ET
P='/Users/seogeon-u/orbis-tower-rpg/RootDesk/MyDesk/Data/'
ROOT='/Volumes/P7/MapleStoryWorld/메이플데이터/2026_KMS_v1.2.421/Packs/Mob/Mob/_root.xml'
RES='/Volumes/P7/MapleStoryWorld/메이플데이터/2026_KMS_v1.2.421/_Resources/'
s=open(ROOT,encoding='utf-8').read()
idx=pickle.load(open('idx.pkl','rb'))
_cache={}
def block(mid):
    if mid in _cache: return _cache[mid]
    i=idx.get(mid)
    if i is None: _cache[mid]=None; return None
    j=s.find('\n  </img>',i)
    el=ET.fromstring(s[i:j+9]); _cache[mid]=el; return el
def info(el):
    d={}
    n=el.find("node[@name='info']")
    if n is not None:
        for v in n:
            if v.tag=='value': d[v.get('name')]=v.get('value')
    return d
def pngsize(p):
    try:
        with open(p,'rb') as f: h=f.read(24)
        return struct.unpack('>II',h[16:24])
    except Exception: return None
def vec(c,n):
    v=c.find("vector[@name='%s']"%n)
    return (int(v.get('x')),int(v.get('y'))) if v is not None else None
def actions(mid,depth=0):
    """return dict action -> list of frames, plus resolved source id"""
    el=block(mid)
    if el is None: return None,None
    acts={}
    for n in el:
        nm=n.get('name')
        if n.tag!='node' or nm=='info': continue
        cs=[c for c in n if c.tag=='canvas' and c.get('name').isdigit()]
        if not cs: continue
        fr=[]
        for c in sorted(cs,key=lambda c:int(c.get('name'))):
            cc=c
            il=c.find("value[@name='_inlink']")
            if il is not None:
                a,b=il.get('value').rsplit('/',1)
                t=el.find("node[@name='%s']/canvas[@name='%s']"%(a,b))
                if t is not None: cc=t
            def g(k):
                return vec(c,k) or vec(cc,k)
            d=c.find("value[@name='delay']")
            ol=cc.find("value[@name='_outlink']")
            wh=pngsize(RES+ol.get('value')+'.png') if ol is not None else None
            fr.append(dict(f=int(c.get('name')),delay=int(d.get('value')) if d is not None else None,
              o=g('origin'),lt=g('lt'),rb=g('rb'),head=g('head'),wh=wh))
        acts[nm]=fr
    inf=info(el)
    if inf.get('link') and depth<3:
        lk=inf['link'].zfill(7)
        la,src=actions(lk,depth+1)
        if la:
            if not acts: return la,src
            for k,v in la.items(): acts.setdefault(k,v)
            return acts,mid+'+'+src
    return acts,mid
# names
names={}
for m in re.finditer(r'<entry id="(\d+)" path="[^"]*" name="([^"]*)"',open('/Volumes/P7/MapleStoryWorld/메이플데이터/2026_KMS_v1.2.421/_Strings/Mob.xml',encoding='utf-8').read()):
    names.setdefault(m.group(2).strip(),[]).append(m.group(1).zfill(7))
mons=list(csv.DictReader(open(P+'MonsterTable.csv',encoding='utf-8-sig')))
boss=list(csv.DictReader(open(P+'BossTable.csv',encoding='utf-8-sig')))
bossmob={b['MonsterId']:b['MobId'].zfill(7) for b in boss}
floor=list(csv.DictReader(open(P+'FloorTable.csv',encoding='utf-8-sig')))
used=set()
for f in floor:
    for k in ('MonsterId',):
        if f.get(k): used.add(f[k])
    for x in (f.get('MonsterIds') or '').split('|'):
        if x: used.add(x)
    if f.get('FieldBossId'): used.add(f['FieldBossId'])
used|=set(bossmob)
fieldboss={f['FieldBossId'] for f in floor if f.get('FieldBossId')}
def norm(n): return re.sub(r'\s+','',n)
nn={}
for k,v in names.items(): nn.setdefault(norm(k),[]).extend(v)
match={}
for m in mons:
    mid=m['id']; pk=m['PackRUID'] or ''
    if mid in bossmob: match[mid]=(bossmob[mid],'BossTable.MobId'); continue
    r=re.match(r'mob/(\d+)\.img$',pk)
    if r: match[mid]=(r.group(1).zfill(7),'PackRUID 팩 이름'); continue
    r=re.match(r'orig/(\d+)$',pk)
    if r: match[mid]=(r.group(1).zfill(7),'monsters_manifest.json'); continue
    cand=names.get(m['Name'].strip()) or nn.get(norm(m['Name']))
    if not cand: match[mid]=(None,'Mob.xml에 같은 이름 없음'); continue
    lv=int(m['Level'] or 0); best=None
    for c in dict.fromkeys(cand):
        a,_=actions(c)
        if not a: continue
        clv=int(info(block(c)).get('level') or 0)
        sc=(abs(clv-lv),c)
        if best is None or sc<best[0]: best=(sc,c,clv)
    if best: match[mid]=(best[1],'Mob.xml 이름 일치(후보 %d, 프레임 있음, 레벨 %d)'%(len(set(cand)),best[2]))
    else: match[mid]=(None,'이름은 있으나 프레임 그림 없음(후보 %s)'%'|'.join(sorted(set(cand))))
BASE=['stand','move','fly','attack1','hit1','die1']
rows=[];body=[];stats=dict(nohead=[],noltrb=[],unmatched=[],mismatch_name=[])
for m in mons:
    mid=m['id']; oid,why=match[mid]
    if oid is None:
        stats['unmatched'].append((mid,m['Name'],why,mid in used))
        body.append([mid,'','','','','','','','','','','','',why+(' · 층 사용' if mid in used else ' · 층 미사용'),'1' if mid in used else '0','','','','']); continue
    acts,src=actions(oid)
    if not acts:
        stats['unmatched'].append((mid,m['Name'],'원본 노드 없음 '+oid,mid in used)); body.append([mid,oid]+['']*11+['원본 노드 없음','1' if mid in used else '0','','','','']); continue
    on=block(oid).get('itemName','')
    if on and norm(on)!=norm(m['Name']): stats['mismatch_name'].append((mid,m['Name'],oid,on))
    isboss=mid in bossmob or mid in fieldboss
    bflag='1' if mid in bossmob else ('2' if mid in fieldboss else '0')
    keep=[a for a in acts if isboss or a in BASE]
    order=sorted(keep,key=lambda a:(BASE.index(a) if a in BASE else 99,a))
    uni={}
    hashead=False; hasltrb=False
    for a in order:
        for fr in acts[a]:
            o=fr['o'] or ('','');lt=fr['lt'] or ('','');rb=fr['rb'] or ('','');hd=fr['head'] or ('','');wh=fr['wh'] or ('','')
            if fr['head']: hashead=True
            if fr['lt'] and fr['rb']:
                hasltrb=True
                u=uni.setdefault(a,[9e9,9e9,-9e9,-9e9])
                u[0]=min(u[0],lt[0]);u[1]=min(u[1],lt[1]);u[2]=max(u[2],rb[0]);u[3]=max(u[3],rb[1])
            rows.append([mid,oid,a,fr['f'],fr['delay'] if fr['delay'] is not None else '',o[0],o[1],lt[0],lt[1],rb[0],rb[1],hd[0],hd[1],wh[0],wh[1]])
    if not hashead: stats['nohead'].append((mid,m['Name'],oid))
    if not hasltrb: stats['noltrb'].append((mid,m['Name'],oid))
    sa=acts.get('stand') or acts.get('fly') or acts.get('move') or []
    f0=sa[0] if sa else None
    def pr(v): return '%d|%d'%v if v else ''
    allu=None
    for v in uni.values():
        allu=v[:] if allu is None else [min(allu[0],v[0]),min(allu[1],v[1]),max(allu[2],v[2]),max(allu[3],v[3])]
    per=';'.join('%s:%d|%d|%d|%d'%(a,*uni[a]) for a in order if a in uni)
    hd0=None
    for fr in sa:
        if fr['head']: hd0=fr['head'];break
    def ib(fr):
        if not fr or not fr['o'] or not fr['wh']: return None
        ox,oy=fr['o'];w,h=fr['wh'];return (-ox,-oy,w-ox,h-oy)
    if f0 and f0['lt'] and f0['rb']: bl=(*f0['lt'],*f0['rb']);bsrc='원본'
    elif allu: bl=tuple(allu);bsrc='동작 합집합'
    elif ib(f0): bl=ib(f0);bsrc='그림 크기'
    else: bl=None;bsrc=''
    if hd0: bh=hd0;hsrc='원본'
    else:
        hh=None
        for a in order:
            for fr in acts[a]:
                if fr['head']: hh=fr['head'];break
            if hh: break
        if hh: bh=hh;hsrc='다른 동작'
        elif bl: bh=((bl[0]+bl[2])//2,bl[1]);hsrc='범위 위 가운데'
        else: bh=None;hsrc=''
    fb=['%d|%d'%bl[:2] if bl else '','%d|%d'%bl[2:] if bl else '','%d|%d'%bh if bh else '',(bsrc+'/'+hsrc) if bl else '']
    srcnote=('' if src==oid else ' · 그림 링크 '+src.split('+')[-1])
    body.append([mid,oid,(sa and ('stand' if acts.get('stand') else 'fly' if acts.get('fly') else 'move')) or '',
        pr(f0['lt']) if f0 else '',pr(f0['rb']) if f0 else '',pr(hd0),
        '%d|%d'%(allu[0],allu[1]) if allu else '','%d|%d'%(allu[2],allu[3]) if allu else '',
        per,len(order),'|'.join(order),on,bflag,why+srcnote,'1' if mid in used else '0']+fb)
def w(fn,hdr,rs):
    with open(P+fn,'w',encoding='utf-8-sig',newline='') as f:
        cw=csv.writer(f,lineterminator='\n'); cw.writerow(hdr); cw.writerows(rs)
w('MonsterFrameTable.csv',['MonsterId','OrigMobId','Action','Frame','DelayMs','OriginX','OriginY','LtX','LtY','RbX','RbY','HeadX','HeadY','W','H'],rows)
w('MonsterBodyTable.csv',['MonsterId','OrigMobId','StandAction','StandLt','StandRb','HeadStand','UnionLt','UnionRb','ActionLtRb','ActionCount','Actions','#OrigName','IsBoss','#MatchNote','#InFloor','BodyLt','BodyRb','BodyHead','#BodySource'],body)
json.dump(stats,open('stats.json','w'),ensure_ascii=False,indent=1)
print(len(mons),len(rows),{k:len(v) for k,v in stats.items()})
print('used',len(used),'unmatched used',[u for u in stats['unmatched'] if u[3]])
