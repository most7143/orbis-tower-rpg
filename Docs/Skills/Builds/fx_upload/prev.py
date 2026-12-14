import json
from PIL import Image, ImageDraw, ImageFont, ImageSequence
RES='/Volumes/P7/MapleStoryWorld/메이플데이터/2026_KMS_v1.2.421/_Resources/'
F=ImageFont.truetype('/System/Library/Fonts/AppleSDGothicNeo.ttc',15)
d=json.load(open('orig.json'))
def node(sid,path):
    t=d[sid]['tree']
    for p in path.split('/'): t=t[p]
    return t
def strip(sid,path,picks=5,maxh=220):
    t=node(sid,path); ks=sorted([k for k in t if k.isdigit()],key=int)
    fr=[]
    for k in ks:
        c=t[k]; ol=c.get('_outlink')
        if not ol: continue
        fr.append((Image.open(RES+ol+'.png').convert('RGBA'),c['origin']['x'],c['origin']['y']))
    sel=[fr[int(i*(len(fr)-1)/max(1,picks-1))] for i in range(min(picks,len(fr)))]
    L=max(f[1] for f in sel);T=max(f[2] for f in sel);R=max(f[0].width-f[1] for f in sel);B=max(f[0].height-f[2] for f in sel)
    W,H=max(1,L+R),max(1,T+B); sc=min(1.0,maxh/H)
    out=Image.new('RGBA',(int(W*sc)*len(sel),int(H*sc)),(0,0,0,0))
    for i,(im,ox,oy) in enumerate(sel):
        c=Image.new('RGBA',(W,H),(0,0,0,0)); c.alpha_composite(im,(L-ox,T-oy))
        out.alpha_composite(c.resize((int(W*sc),int(H*sc))),(i*int(W*sc),0))
    return out
def gif(r):
    try:
        g=Image.open(f'th/{r}.gif'); fs=[f.convert('RGBA') for f in ImageSequence.Iterator(g)]
        sel=[fs[int(i*(len(fs)-1)/2)] for i in range(3)]
        out=Image.new('RGBA',(320*3//2*1,240//2*1))
        out=Image.new('RGBA',(160*3,120),(0,0,0,0))
        for i,f in enumerate(sel): out.alpha_composite(f.resize((160,120)),(i*160,0))
        return out
    except Exception: return None
def page(rows,outp):
    blocks=[]
    for title,sid,path,right,rlabel in rows:
        a=strip(sid,path); b=gif(right) if right else None
        w=a.width+40+(b.width if b else 300); h=max(a.height,b.height if b else 40)+30
        blk=Image.new('RGBA',(max(w,700),h),(50,52,64,255)); dr=ImageDraw.Draw(blk)
        dr.text((8,4),f'{title}  원본 {sid}/{path}',font=F,fill=(255,255,255,255))
        blk.alpha_composite(a,(8,26))
        x=a.width+40
        dr.text((x,4),rlabel,font=F,fill=(255,220,120,255))
        if b: blk.alpha_composite(b,(x,26))
        blocks.append(blk)
    W=max(b.width for b in blocks); H=sum(b.height+6 for b in blocks)
    S=Image.new('RGBA',(W,H),(30,30,36,255)); y=0
    for b in blocks: S.alpha_composite(b,(0,y)); y+=b.height+6
    S.convert('RGB').save(outp); print(outp,S.size)
O='/Users/seogeon-u/orbis-tower-rpg/output/preview/build_fx/'
Q='업로드 대기(FX-Upload-Queue) — 지금 MSW 임시:'
page([('가호 시전 GuardShow','2311012','effect0','5a36b1838a164f97881d35bb38b13d24',Q+' 옛 팩'),
      ('가호 유지 GuardRepeat','2311012','repeat0','cb29c0f4bd1644699e63a106d10faf1d',Q+' 옛 팩'),
      ('신성 낙인 MarkFx','2311001','affected','3c2e93329b594da9ab8fd560388be170',Q+' 옛 팩'),
      ('벤전스 Vengeance','2321054','effect','ab4ecd844f0d4c618e255f22c9b31730',Q+' 작은 날개')],O+'bishop.png')
page([('에너지 오브 구체','400051003','shootobj/layerList/b1',None,'업로드 대기 — 지금은 구체 없음'),
      ('에너지 오브 타격','400051003','hit/0',None,'업로드 대기 — 지금 훅 봄버 타격 그림'),
      ('로디드 다이스 눈 2','400051000','affected/2',None,'업로드 대기 — 지금 럭키 다이스 눈 그림'),
      ('로디드 다이스 눈 5','400051000','affected/5',None,'업로드 대기')],O+'viper.png')
page([('프리져 등장','3211005','summon/summoned',None,'업로드 대기 — 지금 그림 없음'),
      ('프리져 대기','3211005','summon/stand',None,'업로드 대기'),
      ('프리져 타격','3211005','hit/0','d2717e98e3604e84bd036e05e5657942',Q+' A10 hit'),
      ('애로우 레인 영역','400030002','tile/0',None,'업로드 대기 — 지금 400031002 repeat'),
      ('애로우 레인 타격','400030002','hit/0','d2717e98e3604e84bd036e05e5657942',Q+' A10 hit')],O+'bowmaster.png')
page([('약점 노출 표시','4121015','mob',None,'업로드 대기 — 붙일 자리 코드 준비됨'),],O+'nightlord_expose.png')

# 나이트로드: 이미 올라가 있는 클립(원본 프레임 그대로) 썸네일
d.update(json.load(open('nl.json')))
blocks=[]
for title,sid,path,th,lab in [('분신 기운 ShadowAura','4111002','special/aura','th/aura.png','MSW FxO_4111002_special_aura d100562a (기존 업로드, 이번에 코드 연결)'),
                              ('독안개 VenomMist','4121054','mob','th/venom.png','MSW FxO_4121054_mob 4125c504 (repeat와 같은 그림, 기존 업로드, 이번에 코드 연결)')]:
    a=strip(sid,path); b=Image.open(th).convert('RGBA').resize((128,128))
    blk=Image.new('RGBA',(max(a.width+40+128,1250),max(a.height,128)+30),(50,52,64,255)); dr=ImageDraw.Draw(blk)
    dr.text((8,4),f'{title}  원본 {sid}/{path}',font=F,fill=(255,255,255,255)); blk.alpha_composite(a,(8,26))
    dr.text((a.width+40,4),lab,font=F,fill=(140,255,160,255)); blk.alpha_composite(b,(a.width+40,26)); blocks.append(blk)
W=max(b.width for b in blocks); H=sum(b.height+6 for b in blocks); S=Image.new('RGBA',(W,H),(30,30,36,255)); y=0
for b in blocks: S.alpha_composite(b,(0,y)); y+=b.height+6
S.convert('RGB').save(O+'nightlord_uploaded.png'); print('nl ok')
