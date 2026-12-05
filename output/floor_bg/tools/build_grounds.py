# 98~120층 바닥 띠 그림 일괄 생성 → output/floor_ground/floorground_<층>_<맵>.png + grounds.json(걷는 면 줄)
import csv, json, os
from PIL import Image
from render_ground import render
from spine_util import atlas_node, regions
OUT='/Users/seogeon-u/orbis-tower-rpg/output/floor_ground/'
MINW=2400

def crop(img,l0,l1,name):
    page,regs=regions(atlas_node({'oS':img,'l0':l0,'l1':l1}))
    im=Image.open(page).convert('RGBA')
    for r in regs:
        if r[0]==name:
            x,y,w,h,rot=r[1:]
            c=im.crop((x,y,x+(h if rot else w),y+(w if rot else h)))
            return c.rotate(-90,expand=True) if rot else c
    raise KeyError(name)

def chain(parts, step=None, minw=MINW, trim=0):
    if trim: parts=[p.crop((trim,0,p.width-trim,p.height)) for p in parts]
    # 조각들을 가로로 이어 붙여 minw 이상이 될 때까지 반복 (step = 조각 간 간격, 없으면 조각 폭)
    H=max(p.height for p in parts); seq=[]; w=0; i=0
    while w<minw or i<len(parts):
        p=parts[i%len(parts)]; seq.append((p,w)); w+= (step or p.width); i+=1
    W=seq[-1][1]+seq[-1][0].width
    out=Image.new('RGBA',(W,H),(0,0,0,0))
    for p,x in seq: out.alpha_composite(p,(x,H-p.height if False else 0))
    return out

def surface_row(im):
    # 폭의 절반 이상이 불투명해지는 첫 줄
    px=im.load(); W,H=im.size
    for y in range(H):
        n=sum(1 for x in range(0,W,4) if px[x,y][3]>128)
        if n*4>=W*0.5: return y
    return 0

SPINE={
 112: lambda: chain([crop('tallahart','spine','0','B1'),crop('tallahart','spine','0','B2')],trim=4),
 113: lambda: chain([crop('tallahart','spine','25','Ground_01'),crop('tallahart','spine','25','Ground_02')]),
 116: lambda: chain([crop('tallahart','spine','24','B')],trim=24),
 117: lambda: chain([crop('geardrak','foothold','B2_aerial','GBA_01/GBA_01_1')],step=370),
 118: lambda: chain([crop('geardrak','foothold','warehouse_basic',n) for n in ('GA/Ground_Left','GA/Ground_Center','GA/Ground_Right')]),
 120: lambda: chain([crop('geardrak','foothold','workroom_basic','G_01'),crop('geardrak','foothold','workroom_basic','G_02')], step=420),
}
SPINE[114]=SPINE[113]; SPINE[115]=SPINE[113]; SPINE[119]=SPINE[118]
ALLOBJ={107,108}

rows=[r for r in csv.reader(open('/Users/seogeon-u/orbis-tower-rpg/RootDesk/MyDesk/Data/FloorTable.csv',encoding='utf-8-sig'))]
ix=rows[0].index('#SourceMap')
meta={}
for r in rows[1:]:
    f=int(r[0])
    if f<98: continue
    mid=r[ix]
    if f in SPINE:
        im=SPINE[f](); surf=surface_row(im); kind='spine'
    else:
        im,m=render(mid, include_all=(f in ALLOBJ), drop_below=(30 if f==110 else None)); surf=m['surface']; kind='obj'
    fn='floorground_%d_%s.png'%(f,mid)
    im.save(OUT+fn)
    meta[f]=dict(map=mid,file=fn,size=list(im.size),surface=surf,pivot=[0.5,round(1-surf/im.height,4)],kind=kind)
    print(f,kind,im.size,surf)
json.dump(meta,open(OUT+'grounds.json','w'),ensure_ascii=False,indent=1)
