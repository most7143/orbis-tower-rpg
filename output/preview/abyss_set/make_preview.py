import re
from PIL import Image, ImageDraw, ImageFont
B="/Volumes/P7/MapleStoryWorld/메이플데이터/2026_KMS_v1.2.421"
MOD="/Volumes/P7/MapleStoryWorld/수정한리소스/ui_kit_common/mark"
OUT="/Users/seogeon-u/orbis-tower-rpg/output/preview/abyss_set"
F=lambda s: ImageFont.truetype("/System/Library/Fonts/AppleSDGothicNeo.ttc",s)
xml={}
for f in ["Accessory.xml","Ring.xml"]:
    t=open(f"{B}/Character/Character/{f}",encoding="utf-8").read()
    for m in re.finditer(r'<img name="(\d+)\.img" itemName="([^"]*)"[^>]*>(.*?)</img>',t,re.S):
        iid,name,body=m.groups()
        o=re.search(r'<canvas name="icon".*?_outlink" value="([^"]+)"',body,re.S)
        xml[iid]=(name,o.group(1) if o else None)
def icon(iid,scale=2):
    name,ol=xml[iid]
    im=Image.open(f"{B}/_Resources/{ol}.png").convert("RGBA")
    return name,im.resize((im.width*scale,im.height*scale),Image.NEAREST)
STAR=Image.open(f"{B}/_Resources/UI/_Canvas/UIWindow.img/ToolTip/Equip/Star/Star.png").convert("RGBA")
STAR=STAR.resize((26,26),Image.NEAREST)
GR=["일반","레어","에픽","유니크","레전더리"]
KEY=[None,"rare","epic","unique","legendary"]
COL=[(158,158,158),(58,156,221),(154,92,208),(224,170,30),(108,192,74)]
def cell(iid,g,stars,size=120):
    c=Image.new("RGBA",(size,size),(0,0,0,0))
    if KEY[g]:
        bg=Image.open(f"{MOD}/gradebg_{KEY[g]}.png").convert("RGBA").resize((size,size),Image.NEAREST)
        c.alpha_composite(bg)
    else:
        d=ImageDraw.Draw(c); d.rounded_rectangle([0,0,size-1,size-1],8,fill=(214,214,214,255),outline=(150,150,150,255),width=4)
    _,ic=icon(iid)
    c.alpha_composite(ic,((size-ic.width)//2,(size-ic.height)//2+6))
    if KEY[g]:
        # 굵은 등급 테두리(9-slice 근사: 원본 비율 유지 위해 모서리 32px 기준)
        bd=Image.open(f"{MOD}/gradethick_{KEY[g]}.png").convert("RGBA")
        s=32; full=Image.new("RGBA",(size,size))
        for (sx,sy,sw,sh,dx,dy,dw,dh) in [
            (0,0,s,s,0,0,s,s),(80-s,0,s,s,size-s,0,s,s),(0,80-s,s,s,0,size-s,s,s),(80-s,80-s,s,s,size-s,size-s,s,s),
            (s,0,80-2*s,s,s,0,size-2*s,s),(s,80-s,80-2*s,s,s,size-s,size-2*s,s),
            (0,s,s,80-2*s,0,s,s,size-2*s),(80-s,s,s,80-2*s,size-s,s,s,size-2*s)]:
            full.alpha_composite(bd.crop((sx,sy,sx+sw,sy+sh)).resize((dw,dh),Image.NEAREST),(dx,dy))
        c.alpha_composite(full)
    for k in range(stars):
        c.alpha_composite(STAR,(8+k*20,6))
    return c
W=1500
# 1) 별 표시 시안
rows=[("01112306",0),("01112428",1),("01113067",2),("01112597",3),("01113070",4)]
im=Image.new("RGB",(W,80+len(rows)*150),(246,246,246)); d=ImageDraw.Draw(im)
d.text((30,20),"별(합성) 표시 시안 — 칸 왼쪽 위 = 원본 Star.png(UIWindow.img/ToolTip/Equip/Star) 2배, 별 수만큼",fill=(30,30,30),font=F(24))
for r,(iid,g) in enumerate(rows):
    y=80+r*150
    d.rounded_rectangle([30,y+40,150,y+76],8,fill=COL[g]); d.text((44,y+44),GR[g],fill="white",font=F(22))
    d.text((30,y+86),xml[iid][0][:10],fill=(60,60,60),font=F(16))
    for j,st in enumerate([0,1,2,3,4,5]):
        x=220+j*200
        im.paste(cell(iid,g,st),(x,y))
        d.text((x+30,y+124),f"{st}성",fill=(80,80,80),font=F(18))
im.save(f"{OUT}/star_cells.png")
# 2) 광휘 귀고리 후보
cands=[("01113341","광휘 반지(확정)"),("01122447","광휘 펜던트(확정)"),
       ("01012911","후보1 오만의 원죄\n(광휘 세트 얼굴장식)"),("01022397","후보2 굶주리는 핏빛 원혼\n(광휘 세트 눈장식)"),
       ("01032183","후보3 샤먼 이어링"),("01032217","후보4 인버스 쥬얼 이어링"),("01032232","후보5 오션 글로우 이어링")]
im=Image.new("RGB",(W,330),(246,246,246)); d=ImageDraw.Draw(im)
d.text((30,20),"광휘 세트 귀고리 후보 (원본 광휘 세트에는 귀고리가 없음, 모두 레전더리 칸으로 표시)",fill=(30,30,30),font=F(24))
for j,(iid,lab) in enumerate(cands):
    x=30+j*205
    im.paste(cell(iid,4,0,150),(x,80))
    for k,line in enumerate(lab.split("\n")): d.text((x,240+k*24),line,fill=(40,40,40),font=F(17))
im.save(f"{OUT}/gwanghwi_earring_candidates.png")
# 3) 캐릭터 장신구 칸 + 세트 표시 시안
im=Image.new("RGB",(W,560),(246,246,246)); d=ImageDraw.Draw(im)
d.text((30,20),"캐릭터 장신구 3칸 + 세트 표시 시안 (글자 없음: 세트 대표 아이콘 + 점 3개, 설명은 툴팁)",fill=(30,30,30),font=F(24))
DOT=Image.open("/Users/seogeon-u/orbis-tower-rpg/output/ui/acc_grade_dot/"+sorted(__import__('os').listdir("/Users/seogeon-u/orbis-tower-rpg/output/ui/acc_grade_dot"))[0]).convert("RGBA")
def tint(img,col,a=255):
    r=Image.new("RGBA",img.size,col+(0,)); px=img.load(); rp=r.load()
    for yy in range(img.height):
        for xx in range(img.width):
            p=px[xx,yy]; rp[xx,yy]=(p[0]*col[0]//255,p[1]*col[1]//255,p[2]*col[2]//255,p[3]*a//255)
    return r
dot=DOT.resize((22,22),Image.LANCZOS)
def skillicon(path): 
    i=Image.open(f"{B}/_Resources/Skill/_Canvas/{path}/icon.png").convert("RGBA"); return i.resize((64,64),Image.NEAREST)
cases=[("히어로 — 이피아 3세트",[("01113089",4,2),("01122274",4,1),("01032227",4,0)],3,skillicon("400.img/skill/4001003"),"다크 사이트(4001003)"),
       ("비숍 — 블레이징썬 2세트 + 유니크 단일",[("01112662",4,3),("01122149",4,3),("01032136",3,2)],2,skillicon("311.img/skill/3111005"),"피닉스(3111005), 3세트 때만 밝게"),
       ("바이퍼 — 템페스트 3세트(유니크)",[("01112748",3,5),("01122200",3,4),("01032148",3,4)],3,None,"유니크 세트 = 능력치만")]
for r,(title,items,n,sk,cap) in enumerate(cases):
    y=80+r*160
    d.text((30,y+50),title,fill=(30,30,30),font=F(20))
    for j,(iid,g,st) in enumerate(items):
        im.paste(cell(iid,g,st),(480+j*135,y))
    x=920
    if sk is not None:
        ic=sk.copy()
        if n<3: ic.putalpha(ic.getchannel("A").point(lambda v:v*45//100))
        im.paste(ic,(x,y+10),ic)
    else:
        _,ic=icon(items[1][0],2); im.paste(ic,(x,y+10),ic)
    col=COL[items[0][1]]
    for k in range(3):
        dd=tint(dot,col if k<n else (200,200,200))
        im.paste(dd,(x+2+k*24,y+84),dd)
    d.text((x+110,y+40),cap,fill=(90,90,90),font=F(17))
im.save(f"{OUT}/char_set_panel.png")
print("ok")
