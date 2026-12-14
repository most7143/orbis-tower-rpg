import json,sys
from PIL import Image,ImageDraw
RES='/Volumes/P7/MapleStoryWorld/메이플데이터/2026_KMS_v1.2.421/_Resources/'
d=json.load(open('orig.json'))
def node(sid,path):
    t=d[sid]['tree']
    for p in path.split('/'): t=t[p]
    return t
def frames(sid,path):
    t=node(sid,path); out=[]
    for k in sorted([k for k in t if k.isdigit()],key=int):
        c=t[k]; ol=c.get('_outlink'); o=c.get('origin',{'x':0,'y':0})
        img=Image.open(RES+ol+'.png').convert('RGBA') if ol else Image.new('RGBA',(1,1))
        out.append((img,o['x'],o['y'],int(c.get('delay',0) or 0)))
    return out
sid,path,outp=sys.argv[1],sys.argv[2],sys.argv[3]
fr=frames(sid,path)
L=max(f[1] for f in fr);T=max(f[2] for f in fr);R=max(f[0].width-f[1] for f in fr);B=max(f[0].height-f[2] for f in fr)
W,H=L+R,T+B; n=len(fr); cols=min(n,8); rows=(n+cols-1)//cols
sc=min(1,1600/(W*cols))
S=Image.new('RGBA',(int(W*cols*sc),int(H*rows*sc)),(50,52,64,255))
for i,(im,ox,oy,dl) in enumerate(fr):
    c=Image.new('RGBA',(W,H),(0,0,0,0)); c.alpha_composite(im,(L-ox,T-oy))
    dr=ImageDraw.Draw(c); dr.line([(L-5,T),(L+5,T)],fill=(255,0,0,255)); dr.line([(L,T-5),(L,T+5)],fill=(255,0,0,255))
    c=c.resize((max(1,int(W*sc)),max(1,int(H*sc))))
    S.alpha_composite(c,((i%cols)*int(W*sc),(i//cols)*int(H*sc)))
S.save(outp); print(outp,W,H,n)
