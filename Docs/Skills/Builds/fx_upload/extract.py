import sys, json, xml.etree.ElementTree as ET
SRC='/Volumes/P7/MapleStoryWorld/메이플데이터/2026_KMS_v1.2.421/Packs/Skill/Skill/_root.xml'
IDS=set(sys.argv[2:]); out={}
def conv(el):
    o={}
    if el.tag=='canvas': o['_t']='canvas'; o['_w']=int(el.get('width',0)); o['_h']=int(el.get('height',0))
    for c in el:
        n=c.get('name') if c.tag!='entry' else c.get('id')
        if c.tag=='value': o[n]=c.get('value')
        elif c.tag=='vector': o[n]={'_t':'vec','x':int(c.get('x')),'y':int(c.get('y'))}
        elif c.tag=='uol': o[n]={'_t':'uol','target':c.get('target')}
        elif c.tag in('node','canvas','entry','video'): o[n]=conv(c)
    return o
img=None
for ev,el in ET.iterparse(SRC,events=('start','end')):
    if ev=='start':
        if el.tag=='img': img=el.get('name')
        continue
    if el.tag=='entry' and el.get('id') in IDS:
        out[el.get('id')]={'img':img,'tree':conv(el)}; el.clear()
        if len(out)==len(IDS): break
    elif el.tag=='img': el.clear()
json.dump(out,open(sys.argv[1],'w'),ensure_ascii=False)
print(list(out))
